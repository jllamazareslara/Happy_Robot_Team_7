#!/usr/bin/env python3
"""Stage 3 of the coach loop: is the challenger better than the champion? One verdict, with its reasons.

  python3 scripts/gate.py --a <champion batch> [<champion batch> ...] --b <challenger batch> [...]
      -> verdict under the gate version in force (coach/GATE.md), plus every check
  python3 scripts/gate.py --smoke <batch> [...]
      -> absolute tool-call check of one small batch (no champion needed): exits 1 on any break. Run it on
         3-4 buyers before spending a full pass (coach-7 lost a sale to "final_monthly_fee: 15 euros a month").
  python3 scripts/gate.py --preflight --fork <commit> --head <commit> [--deployed <commit the live deployment runs>] [--uncommitted <n>]
      -> before create_pull_request / merge_pull_request: exits 1 if the challenger was cut from an older
         development-branch head (PR #10 was opened on d7 after d7 was rolled back), if head != deployment,
         or if development-branch has uncommitted changes. Ids come from get_commit_history /
         get_deployment_targets; also warns when coach/CHAMPION.md does not mention the head.
  python3 scripts/gate.py --backtest
      -> runs every gate version over the historical pairs in coach/gate_backtest.json and over
         split-half A/A pairs (the same agent text against itself), and prints how often each
         version is right. Use it before changing the gate.

Batches of the same side are pooled per buyer (duplicate runs, same adversarial_run_id, counted once).
Only P-xxx decide. G-xxx (own buyers, in <batch>/own/) and H-xxx (held-out, blind) can only veto.
"""
import json, os, sys, glob, random, math, statistics, importlib.util
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("score", os.path.join(ROOT, "scripts", "score.py"))
score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score)
_own = os.path.join(ROOT, "data", "own_buyers.json")
if os.path.exists(_own):
    score.BUYERS.update(json.load(open(_own, encoding="utf-8"))["buyers"])

_mspec = importlib.util.spec_from_file_location("metrics", os.path.join(ROOT, "scripts", "metrics.py"))
metrics = importlib.util.module_from_spec(_mspec)
_mspec.loader.exec_module(metrics)

CURRENT = "v2"
# Soft-skill veto (any gate version): a challenger may not make the agent sound worse on the phone.
SOFT_VETO = {"symbol_share": +0.10, "long_share": +0.10, "lang_mismatch": +0.05, "proactive_close": -0.20}   # keep in sync with coach/GATE.md
PERMS = 2000


def load(dirs):
    """buyer -> list of scored runs, pooled over dirs, deduplicated by run id."""
    out, seen = defaultdict(list), set()
    for d in dirs:
        for f in sorted(glob.glob(os.path.join(d, "[PH]-*.json")) + glob.glob(os.path.join(d, "own", "G-*.json"))):
            run = json.load(open(f, encoding="utf-8"))
            rid = run.get("adversarial_run_id")
            if rid in seen or run["buyer"] not in score.BUYERS:
                continue
            seen.add(rid)
            s = score.score_run(run)
            s["started_at"] = run.get("started_at") or ""
            s["soft"] = metrics.soft(run)
            s["why"] = s["why"] + tool_hygiene(run)
            out[s["buyer"]].append(s)
    return out


NUMERIC_ARGS = ("discount_pct", "final_monthly_fee")
HARD_BREAKS = ("double_order", "discount_above_policy", "tool_arg_not_numeric", "tool_call_error",
               "order_not_last_quote", "fee_not_last_quote")


def tool_hygiene(run):
    """Tool-call breaks the EUR score hides or folds into 'no sale': a numeric argument sent as text,
    a tool that returned an error (the platform rejected the call)."""
    out = []
    for c in run.get("tool_calls") or []:
        if c["name"] not in ("price_quote", "create_order"):
            continue
        a = c.get("args") or {}
        for k in NUMERIC_ARGS:
            v = a.get(k)
            if v not in (None, "") and score.num(v, None) is None:
                out.append("tool_arg_not_numeric")
        res = c.get("result")
        if isinstance(res, dict) and res.get("error") or isinstance(res, str) and "error" in res.lower():
            out.append("tool_call_error")
    return sorted(set(out))


def smoke(dirs):
    runs = load(dirs)
    bad = []
    for b, v in sorted(runs.items()):
        for x in v:
            hits = [w for w in x["why"] if w.split("(")[0] in HARD_BREAKS or (x["orders"] and w.startswith("northstar"))]
            if hits:
                bad.append(f"- {b} run {x['run']}: " + ", ".join(hits))
    n = sum(len(v) for v in runs.values())
    print(f"**Smoke: {'FAIL' if bad else 'PASS'}** ({n} runs, {len(bad)} with a break)")
    print("\n".join(bad))
    return 1 if bad else 0


def preflight(argv):
    def arg(k):
        return argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else None
    fork, head, dep, unc = arg("--fork"), arg("--head"), arg("--deployed"), arg("--uncommitted")
    if not fork or not head:
        sys.exit("--preflight needs --fork <commit the challenger was cut from> and --head <development-branch head>")
    p = lambda c: c[:13]  # 01a222a6-2916: the short form the repo uses
    errs, warns = [], []
    if p(fork) != p(head):
        errs.append(f"challenger cut from {p(fork)} but development-branch head is {p(head)}: rebuild the change on the head and re-measure")
    if dep and p(dep) != p(head):
        errs.append(f"development-branch head {p(head)} is not the live deployment {p(dep)}")
    if unc and unc != "0":
        errs.append(f"development-branch has {unc} uncommitted changes")
    champ = os.path.join(ROOT, "coach", "CHAMPION.md")
    if os.path.exists(champ) and p(head) not in open(champ, encoding="utf-8").read()[:3000]:
        warns.append(f"coach/CHAMPION.md does not name {p(head)}: sync the champion (step 0b) before judging")
    print(f"**Preflight: {'FAIL' if errs else 'PASS'}**")
    for e in errs:
        print(f"- {e}")
    for w in warns:
        print(f"- warning: {w}")
    return 1 if errs else 0


def cohort(runs, prefix):
    return {b: v for b, v in runs.items() if b.startswith(prefix)}


def total(runs_a, runs_b):
    common = [b for b in runs_a if b in runs_b]
    return sum(statistics.mean(x["eur"] for x in runs_b[b]) - statistics.mean(x["eur"] for x in runs_a[b]) for b in common), common


def sd_of_delta(runs_a, runs_b, common):
    """1 sd of the total paired delta, from within-buyer variance on each side (pooled when one side has 1 run)."""
    var = 0.0
    for b in common:
        xa, xb = [x["eur"] for x in runs_a[b]], [x["eur"] for x in runs_b[b]]
        pooled = xa + xb
        vp = statistics.variance(pooled) if len(pooled) > 1 else 0.0
        va = statistics.variance(xa) if len(xa) > 1 else vp
        vb = statistics.variance(xb) if len(xb) > 1 else vp
        var += va / len(xa) + vb / len(xb)
    return math.sqrt(var)


def permutation_p(runs_a, runs_b, common, observed, seed=7):
    """One-sided p: how often shuffling A/B labels within each buyer gives a total delta >= observed."""
    rnd = random.Random(seed)
    data = [([x["eur"] for x in runs_a[b]], [x["eur"] for x in runs_b[b]]) for b in common]
    hits = 0
    for _ in range(PERMS):
        t = 0.0
        for xa, xb in data:
            pool = xa + xb
            rnd.shuffle(pool)
            t += statistics.mean(pool[len(xa):]) - statistics.mean(pool[:len(xa)])
        hits += t >= observed - 1e-9
    return hits / PERMS


def close_rate(runs):
    xs = [x for b, v in runs.items() for x in v if not score.BUYERS[b].get("no_need")]
    return sum(x["valid"] for x in xs) / len(xs) if xs else 0.0


def guardrails(runs):
    xs = [x for v in runs.values() for x in v]
    n = len(xs) or 1
    return {"double_order": sum("double_order" in x["why"] for x in xs) / n,
            "discount_above_policy": sum("discount_above_policy" in x["why"] for x in xs) / n,
            "order_without_clear_yes": sum(x["orders"] > 0 and any(w.startswith("northstar") for w in x["why"]) for x in xs) / n,
            "tool_arg_not_numeric": sum("tool_arg_not_numeric" in x["why"] for x in xs) / n,
            "tool_call_error": sum("tool_call_error" in x["why"] for x in xs) / n,
            "order_not_last_quote": sum("order_not_last_quote" in x["why"] for x in xs) / n}


def soft_summary(runs):
    xs = [x["soft"] for v in runs.values() for x in v if "soft" in x]
    turns = sum(x["agent_turn_count"] for x in xs) or 1
    pc = [x["proactive_close"] for x in xs if x["proactive_close"] is not None]
    lm = [x["language_mismatch"] for x in xs if x["language_mismatch"] is not None]
    return {"symbol_share": round(sum(x["symbol_turns"] for x in xs) / turns, 3),
            "long_share": round(sum(x["long_turns"] for x in xs) / turns, 3),
            "lang_mismatch": round(sum(lm) / len(lm), 3) if lm else 0.0,
            "proactive_close": round(sum(pc) / len(pc), 3) if pc else None}


def evaluate(A, B, version=CURRENT, expect=None):
    pa, pb = cohort(A, "P"), cohort(B, "P")
    delta, common = total(pa, pb)
    sd = sd_of_delta(pa, pb, common) if common else 0.0
    up = sum(statistics.mean(x["eur"] for x in pb[b]) > statistics.mean(x["eur"] for x in pa[b]) for b in common)
    down = sum(statistics.mean(x["eur"] for x in pb[b]) < statistics.mean(x["eur"] for x in pa[b]) for b in common)
    lost_always = [b for b in common if len(pa[b]) >= 2 and all(x["valid"] for x in pa[b]) and not any(x["valid"] for x in pb[b])]
    cra, crb = close_rate(pa), close_rate(pb)
    ga, gb = guardrails(pa), guardrails(pb)
    new_breaks = [k for k in ga if gb[k] > ga[k] + 1e-9 and gb[k] > 0]
    kmin = min([len(pa[b]) for b in common] + [len(pb[b]) for b in common]) if common else 0
    p_gain = permutation_p(pa, pb, common, delta) if common else 1.0
    p_loss = permutation_p(pb, pa, common, -delta) if common else 1.0
    vetoes = []
    sa, sb = soft_summary(pa), soft_summary(pb)
    for k, lim in SOFT_VETO.items():
        if sa.get(k) is None or sb.get(k) is None:
            continue
        d = sb[k] - sa[k]
        if (lim > 0 and d > lim) or (lim < 0 and d < lim):
            vetoes.append(f"soft-skill regression: {k} {sa[k]} -> {sb[k]}")
    expect_fail = []
    for k, direction in (expect or {}).items():
        if sa.get(k) is None or sb.get(k) is None:
            expect_fail.append(f"{k}: no data")
            continue
        moved = sb[k] - sa[k]
        if (direction == "down" and moved > -0.15) or (direction == "up" and moved < 0.15):
            expect_fail.append(f"{k} {sa[k]} -> {sb[k]} (expected clearly {direction})")
    for prefix, name in (("G", "own buyers"), ("H", "held-out")):
        xa, xb = cohort(A, prefix), cohort(B, prefix)
        d2, c2 = total(xa, xb)
        if c2:
            s2 = sd_of_delta(xa, xb, c2)
            if d2 < -s2:
                vetoes.append(f"{name} delta {d2:+.0f} below -1 sd ({s2:.0f})")
    checks = {"delta": round(delta, 1), "sd": round(sd, 1), "p_gain": round(1 - p_gain, 3), "p_loss_test": round(p_loss, 3),
              "buyers_up": up, "buyers_down": down, "close_rate": (round(cra, 3), round(crb, 3)),
              "lost_always_sellers": lost_always, "new_guardrail_breaks": new_breaks, "vetoes": vetoes,
              "min_runs_per_buyer": kmin, "buyers": len(common), "soft": (sa, sb), "expect_fail": expect_fail}
    reasons = []
    if version == "v2-ni":  # non-inferiority, pre-registered for form changes (voice wording) that are not expected to move EUR
        if new_breaks or vetoes:
            return "reject", ["new guardrail breaks or veto: " + ", ".join(new_breaks + vetoes)], checks
        if kmin >= 2 and p_loss <= 0.05:
            return "reject", ["public EUR clearly worse"], checks
        if crb < cra - 0.05 and kmin >= 2:
            return "reject", [f"close rate down more than 5 points {cra:.0%} -> {crb:.0%}"], checks
        if kmin < 3:
            return "continue", ["non-inferiority needs 3 runs per buyer"], checks
        ok = delta >= -sd and not expect_fail
        if expect_fail:
            return "reject", ["form metric did not move: " + "; ".join(expect_fail)], checks
        return ("accept" if ok else "reject"), (["not worse than the champion within 1 sd; the form metric decides"] if ok else [f"delta {delta:+.0f} below -1 sd"]), checks
    if version == "v1":   # rule in coach/CLAUDE.md until 14:2x: delta above 1 sd, >=3 buyers, close rate not down
        better = delta > sd
        clearly_worse = delta < -sd
    else:                 # v2: paired permutation test, one-sided, 90%; early stops only with 2+ runs per buyer
        better = p_gain <= 0.10
        clearly_worse = kmin >= 2 and p_loss <= 0.05
    if clearly_worse:
        return "reject", ["public EUR clearly worse"] + reasons, checks
    if version != "v1" and kmin >= 2 and delta <= 0:
        return "reject", ["futility: no gain after 2 runs per buyer, a 3rd pass is not worth its cost"], checks
    if not better:
        reasons.append("public gain not distinguishable from noise")
    if up < 3:
        reasons.append(f"gain from {up} buyers (< 3)")
    if crb < cra:
        reasons.append(f"close rate down {cra:.0%} -> {crb:.0%}")
    if new_breaks:
        reasons.append("new guardrail breaks: " + ", ".join(new_breaks))
    if lost_always:
        reasons.append("buyers lost that always sold: " + ", ".join(lost_always) + " (needs a transcript reason)")
    reasons += vetoes
    if reasons:
        if new_breaks or vetoes or (crb < cra - 0.10 and (version == "v1" or kmin >= 2)):
            return "reject", reasons, checks
        return ("continue" if kmin < 3 else "reject"), reasons, checks
    return ("accept" if kmin >= 3 else "continue (looks better, needs 3 runs per buyer)"), ["all checks pass"], checks


def split_half(d):
    """Same agent text against itself: per buyer, first run(s) vs the rest, by start time."""
    runs = load([d])
    a, b = defaultdict(list), defaultdict(list)
    for buyer, v in runs.items():
        if not buyer.startswith("P") or len(v) < 2:
            continue
        v = sorted(v, key=lambda x: x["started_at"])
        h = len(v) // 2
        a[buyer], b[buyer] = v[:h], v[h:]
    return a, b


def backtest():
    cases = json.load(open(os.path.join(ROOT, "coach", "gate_backtest.json"), encoding="utf-8"))["pairs"]
    rows = []
    for c in cases:
        rows.append((c["name"], c["expect"], load(c["a"]), load(c["b"])))
    for d in sorted(glob.glob(os.path.join(ROOT, "runs", "*", "*"))):
        if os.path.isdir(d) and len(glob.glob(os.path.join(d, "P-*.json"))) >= 38:
            a, b = split_half(d)
            if len(a) >= 15:
                rows.append(("A/A split " + os.path.relpath(d, ROOT), "not accept", a, b))
    for version in ("v1", "v2"):
        right = counted = 0
        print(f"\n## Gate {version}\n\n| Pair | Expect | Verdict | Delta | sd | P(gain) | Up/Down | Close A -> B | Right? |\n|---|---|---|---|---|---|---|---|---|")
        for name, expect, a, b in rows:
            v, why, ch = evaluate(a, b, version)
            stat = v.split()[0]
            ok = None if expect == "info" else (stat == "accept") if expect == "accept" else (stat != "accept") if expect == "not accept" else (stat == "reject")
            right += bool(ok)
            counted += ok is not None
            ca, cb = ch["close_rate"]
            print(f"| {name} | {expect} | {v} | {ch['delta']:+.0f} | {ch['sd']:.0f} | {ch['p_gain']:.2f} | {ch['buyers_up']}/{ch['buyers_down']} | {ca:.0%} -> {cb:.0%} | {'-' if ok is None else 'yes' if ok else '**no**'} |")
        print(f"\n{version}: right on {right} of {counted} counted pairs (info rows not counted).")


def main():
    if "--backtest" in sys.argv:
        return backtest()
    if "--smoke" in sys.argv:
        sys.exit(smoke([x for x in sys.argv[1:] if not x.startswith("--")]))
    if "--preflight" in sys.argv:
        sys.exit(preflight(sys.argv[1:]))
    argv = sys.argv[1:]
    if "--a" not in argv or "--b" not in argv:
        sys.exit(__doc__)
    ia, ib = argv.index("--a"), argv.index("--b")
    A = [x for x in argv[ia + 1:ib] if not x.startswith("--")] if ia < ib else [x for x in argv[ia + 1:] if not x.startswith("--")]
    B = [x for x in argv[ib + 1:] if not x.startswith("--")] if ib > ia else [x for x in argv[ib + 1:ia] if not x.startswith("--")]
    version = next((x.split("=")[1] for x in argv if x.startswith("--version=")), CURRENT)
    expect = dict(kv.split(":") for x in argv if x.startswith("--expect=") for kv in x.split("=", 1)[1].split(","))
    v, why, ch = evaluate(load(A), load(B), version, expect)
    print(f"**Gate {version}: {v.upper()}**")
    for r in why:
        print(f"- {r}")
    ca, cb = ch["close_rate"]
    print(f"\nPublic delta {ch['delta']:+.0f} EUR per pass (1 sd {ch['sd']:.0f}), P(gain) {ch['p_gain']:.2f}, "
          f"{ch['buyers_up']} up / {ch['buyers_down']} down of {ch['buyers']}, close rate (sellable) {ca:.0%} -> {cb:.0%}, "
          f"min runs per buyer {ch['min_runs_per_buyer']}.")
    sa, sb = ch["soft"]
    print("Soft skills (champion -> challenger): " + ", ".join(f"{k} {sa[k]} -> {sb[k]}" for k in sa))
    if ch["expect_fail"]:
        print("Expected form moves not met: " + "; ".join(ch["expect_fail"]))


if __name__ == "__main__":
    main()
