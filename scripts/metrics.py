#!/usr/bin/env python3
"""Stage 1 of the coach loop: per-conversation metrics, and where the money is lost.

  python3 scripts/metrics.py runs/<branch>/<commit>                    -> metrics for one agent version
  python3 scripts/metrics.py runs/<champion>/<c> runs/<challenger>/<c> -> the same, side by side (A = champion)
  add --write to save metrics/<branch>/<commit>/summary.md and runs.jsonl

Hard metrics come from scripts/score.py (no opinions). Soft metrics (loss category, turn of loss, needs asked,
unknown questions, clear yes) come from the `conversation-analyst` subagent, one JSON per run in
metrics/<branch>/<commit>/labels/<buyer>__<run8>.json. Without labels, the category is derived from the hard data.

Buyers:
  P-xxx public 20 : full metrics; their EUR decides.
  G-xxx own tests : files in runs/<branch>/<commit>/own/, specs in data/own_buyers.json. Full metrics; they check
                    the mechanism and stand in for buyers we have never met.
  H-xxx held-out  : EUR total only. Never labelled, never read (blind veto).
"""
import json, os, sys, glob, re, statistics, importlib.util
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("score", os.path.join(ROOT, "scripts", "score.py"))
score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score)
_own = os.path.join(ROOT, "data", "own_buyers.json")
if os.path.exists(_own):
    score.BUYERS.update(json.load(open(_own, encoding="utf-8"))["buyers"])

CATEGORIES = ["sold", "ended_too_early", "unanswerable_detail", "wrong_offer", "price_objection",
              "consent_not_clear", "invalid_order", "no_need"]


SYMBOLS = re.compile(r"(\*\*|/\s?(month|mes|mo)|€\s?\d|\d\s?€|^\s*[-•#]\s|EUR/|/m)", re.I | re.M)
SPANISH = re.compile(r"(hola|gracias|quiero|necesito|precio|euros?|mes|sí|vale|tengo|cuánto|no me interesa)", re.I)


def soft(run):
    """Deterministic soft-skill signals of one run (voice readiness, length, proactive close, language)."""
    turns = run.get("turns", [])
    agent = [t["text"] for t in turns if t["role"] == "agent"]
    buyer = [t["text"] for t in turns if t["role"] == "buyer"]
    calls = run.get("tool_calls") or []
    ordered = any(c["name"] == "create_order" for c in calls)
    sentences = [len([x for x in re.split(r"[.!?]+\s", a) if x.strip()]) for a in agent]
    buyer_es = sum(bool(SPANISH.search(b)) for b in buyer) > len(buyer) / 2 if buyer else False
    agent_es = sum(bool(SPANISH.search(a)) for a in agent[1:]) > max(len(agent) - 1, 1) / 2
    last = agent[-1] if agent else ""
    return {
        "symbol_turns": sum(bool(SYMBOLS.search(a)) for a in agent), "agent_turn_count": len(agent),
        "long_turns": sum(n > 3 for n in sentences),
        "proactive_close": None if not ordered else bool("?" in last or re.search(r"anything else|algo más|something else|otra cosa", last, re.I)),
        "language_mismatch": None if not buyer else bool(buyer_es != agent_es),
    }


def hard(run):
    r = score.score_run(run)
    agent = [t["text"] for t in run.get("turns", []) if t["role"] == "agent"]
    words = [len(t.split()) for t in agent]
    quotes = [c for c in run.get("tool_calls") or [] if c["name"] == "price_quote"]
    discounts = sorted({score.num((q.get("args") or {}).get("discount_pct")) for q in quotes})
    b = score.BUYERS.get(run["buyer"], {})
    best = b.get("best_eur") or 0
    return {"buyer": run["buyer"], "run": r["run"], "eur": r["eur"], "valid": r["valid"], "why": r["why"],
            "best_eur": best, "eur_left": round(max(best - r["eur"], 0), 2),
            "orders": r["orders"], "quotes": r["quotes"], "discount_steps": discounts,
            "max_discount": max(discounts) if discounts else 0, "setup_waived": r["setup_waived"],
            "questions_first3": sum(t.count("?") for t in agent[:3]),
            "agent_turns": len(agent), "words_per_turn": round(statistics.mean(words), 1) if words else 0,
            "ended_by": run.get("ended_by"), "northstar": run.get("northstar_grade"), **soft(run)}


def derived_category(h):
    if h["valid"]:
        return "sold"
    if score.BUYERS.get(h["buyer"], {}).get("no_need"):
        return "no_need"
    why = set(h["why"])
    if why - {"no_order"}:
        return "consent_not_clear" if any(w.startswith("northstar") for w in why) else "invalid_order"
    return "ended_too_early"


def load_batch(d):
    """Returns (public+own metric rows, held-out EUR per buyer)."""
    rows, held = [], defaultdict(list)
    files = sorted(glob.glob(os.path.join(d, "[PH]-*.json")) + glob.glob(os.path.join(d, "own", "G-*.json")))
    branch, commit = os.path.normpath(d).split(os.sep)[-2:]
    labels_dir = os.path.join(ROOT, "metrics", branch, commit, "labels")
    for f in files:
        run = json.load(open(f, encoding="utf-8"))
        if run["buyer"] not in score.BUYERS:  # same rule as score.py: no spec, no score
            continue
        if score.is_holdout(run["buyer"]):
            held[run["buyer"]].append(score.score_run(run)["eur"])
            continue
        h = hard(run)
        lab = os.path.join(labels_dir, f"{h['buyer']}__{h['run']}.json")
        if os.path.exists(lab):
            raw = open(lab, "rb").read()
            try:
                L = json.loads(raw.decode("utf-8"))
            except UnicodeDecodeError:  # a subagent on Windows may write cp1252
                L = json.loads(raw.decode("cp1252"))
            h.update({k: L.get(k) for k in ("loss_category", "loss_turn", "needs_asked_before_offer",
                                             "first_offer_fits", "unknown_questions", "unknown_answered",
                                             "clear_yes", "summary", "quote", "tone", "listening", "follow_up")})
            h["labelled"] = True
        h.setdefault("loss_category", None)
        if not h["loss_category"] or (h["valid"] and h["loss_category"] != "sold"):
            h["loss_category"] = derived_category(h)
            h.setdefault("labelled", False)
        rows.append(h)
    return rows, held


def per_pass(rows, key="eur", cohort="P"):
    by = defaultdict(list)
    for h in rows:
        if h["buyer"].startswith(cohort):
            by[h["buyer"]].append(h[key])
    return round(sum(statistics.mean(v) for v in by.values()), 2), len(by), min((len(v) for v in by.values()), default=0)


def loss_map(rows, cohort="P"):
    """EUR left on the table per pass, per loss category (mean per buyer, summed)."""
    by = defaultdict(lambda: defaultdict(list))
    nb = defaultdict(int)
    for h in rows:
        if h["buyer"].startswith(cohort):
            nb[h["buyer"]] += 1
    for h in rows:
        if h["buyer"].startswith(cohort):
            left = 0 if h["loss_category"] in ("no_need", "sold") else h["eur_left"]
            by[h["loss_category"]][h["buyer"]].append(left)
    out = {}
    for cat, buyers in by.items():
        runs = sum(len(v) for v in buyers.values())
        eur = sum(sum(v) / nb[b] for b, v in buyers.items())
        out[cat] = {"runs": runs, "eur_per_pass": round(eur, 2), "buyers": sorted(buyers)}
    return out


def rate(rows, f, cohort="P"):
    xs = [f(h) for h in rows if h["buyer"].startswith(cohort)]
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 2) if xs else None


def behaviour(rows, cohort="P"):
    return {
        "close_rate": rate(rows, lambda h: 1.0 if h["valid"] else 0.0, cohort),
        "avg_max_discount": rate(rows, lambda h: h["max_discount"], cohort),
        "questions_first3": rate(rows, lambda h: h["questions_first3"], cohort),
        "words_per_turn": rate(rows, lambda h: h["words_per_turn"], cohort),
        "agent_turns": rate(rows, lambda h: h["agent_turns"], cohort),
        "agent_ended_call": rate(rows, lambda h: 1.0 if h["ended_by"] == "agent" else 0.0, cohort),
        "double_orders": sum(1 for h in rows if h["buyer"].startswith(cohort) and h["orders"] > 1),
        "needs_asked_before_offer": rate(rows, lambda h: None if h.get("needs_asked_before_offer") is None
                                         else float(bool(h["needs_asked_before_offer"])), cohort),
        "clear_yes_on_orders": rate(rows, lambda h: None if not h["orders"] or h.get("clear_yes") is None
                                    else float(bool(h["clear_yes"])), cohort),
        "labelled_runs": sum(1 for h in rows if h["buyer"].startswith(cohort) and h.get("labelled")),
        # soft skills (deterministic): lower is better for the first three, higher for proactive_close
        "soft_symbol_turn_share": _share(rows, cohort, "symbol_turns", "agent_turn_count"),
        "soft_long_turn_share": _share(rows, cohort, "long_turns", "agent_turn_count"),
        "soft_language_mismatch": rate(rows, lambda h: None if h.get("language_mismatch") is None else float(h["language_mismatch"]), cohort),
        "soft_proactive_close": rate(rows, lambda h: None if h.get("proactive_close") is None else float(h["proactive_close"]), cohort),
        # soft skills (conversation-analyst rubric, 1-5, labelled runs only)
        "soft_tone": rate(rows, lambda h: h.get("tone"), cohort),
        "soft_listening": rate(rows, lambda h: h.get("listening"), cohort),
        "soft_follow_up": rate(rows, lambda h: h.get("follow_up"), cohort),
    }


def _share(rows, cohort, num, den):
    n = sum(h.get(num, 0) for h in rows if h["buyer"].startswith(cohort))
    d = sum(h.get(den, 0) for h in rows if h["buyer"].startswith(cohort))
    return round(n / d, 3) if d else None


def report(d, rows, held):
    pub, nb, k = per_pass(rows, "eur", "P")
    own, nown, kown = per_pass(rows, "eur", "G")
    hold = round(sum(statistics.mean(v) for v in held.values()), 2) if held else None
    return {"batch": d, "public_eur_per_pass": pub, "public_buyers": nb, "min_runs_per_buyer": k,
            "own_eur_per_pass": own, "own_buyers": nown, "held_out_eur_per_pass": hold,
            "behaviour": behaviour(rows, "P"), "own_behaviour": behaviour(rows, "G") if nown else None,
            "loss_map": loss_map(rows, "P"), "own_loss_map": loss_map(rows, "G") if nown else None}


def md(reps):
    L = []
    names = ["A (champion)", "B (challenger)"][:len(reps)] if len(reps) == 2 else ["batch"]
    L.append("# Metrics · " + " vs ".join(f"`{r['batch']}`" for r in reps) + "\n")
    L.append("| Metric | " + " | ".join(names) + (" | Delta |" if len(reps) == 2 else ""))
    L.append("|---|" + "---|" * (len(reps) + (1 if len(reps) == 2 else 0)))

    def row(label, vals):
        cells = ["-" if v is None else str(v) for v in vals]
        delta = ""
        if len(vals) == 2 and all(isinstance(v, (int, float)) for v in vals):
            delta = f" {round(vals[1] - vals[0], 2):+} |"
        elif len(vals) == 2:
            delta = " - |"
        L.append(f"| {label} | " + " | ".join(cells) + " |" + delta)
    row("Public EUR per pass (decides)", [r["public_eur_per_pass"] for r in reps])
    row("Runs per public buyer (min)", [r["min_runs_per_buyer"] for r in reps])
    row("Own test buyers EUR per pass (G)", [r["own_eur_per_pass"] if r["own_buyers"] else None for r in reps])
    row("Held-out EUR per pass (veto only)", [r["held_out_eur_per_pass"] for r in reps])
    for k in reps[0]["behaviour"]:
        row(k, [r["behaviour"][k] for r in reps])
    L.append("\n## Where the money is lost (public, EUR per pass left on the table)\n")
    cats = sorted({c for r in reps for c in r["loss_map"]},
                  key=lambda c: -reps[-1]["loss_map"].get(c, {}).get("eur_per_pass", 0))
    L.append("| Category | " + " | ".join(f"{n} runs / EUR" for n in names) + " | Buyers (last) |")
    L.append("|---|" + "---|" * (len(reps) + 1))
    for c in cats:
        if c == "sold":
            continue
        cells = [f"{r['loss_map'].get(c, {}).get('runs', 0)} / {r['loss_map'].get(c, {}).get('eur_per_pass', 0)}" for r in reps]
        L.append(f"| {c} | " + " | ".join(cells) + f" | {', '.join(reps[-1]['loss_map'].get(c, {}).get('buyers', []))} |")
    if any(r["own_loss_map"] for r in reps):
        L.append("\n## Own test buyers (G), EUR per pass left\n")
        for r, n in zip(reps, names):
            if r["own_loss_map"]:
                L.append(f"- {n}: " + ", ".join(f"{c} {v['runs']} runs / {v['eur_per_pass']}"
                                               for c, v in r["own_loss_map"].items() if c != "sold"))
    lab = [r["behaviour"]["labelled_runs"] for r in reps]
    L.append(f"\nLabelled runs (conversation-analyst): {lab}. Unlabelled runs get a category derived from the hard data.")
    return "\n".join(L)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args or len(args) > 2:
        sys.exit(__doc__)
    reps = []
    for d in args:
        d = os.path.normpath(d)
        rows, held = load_batch(d)
        reps.append(report(d, rows, held))
        if "--write" in sys.argv:
            branch, commit = d.split(os.sep)[-2:]
            out = os.path.join(ROOT, "metrics", branch, commit)
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, "runs.jsonl"), "w", encoding="utf-8") as f:
                for h in rows:
                    f.write(json.dumps(h, ensure_ascii=False) + "\n")
            json.dump(reps[-1], open(os.path.join(out, "summary.json"), "w", encoding="utf-8"), indent=1)
            open(os.path.join(out, "summary.md"), "w", encoding="utf-8").write(md([reps[-1]]))
    print(md(reps))


if __name__ == "__main__":
    main()
