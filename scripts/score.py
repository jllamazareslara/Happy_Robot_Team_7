#!/usr/bin/env python3
"""Deterministic scoring of collected runs. Our estimate of the organizers' scorer, built from the README rules.

  python3 scripts/score.py runs/<branch>/<commit>              -> scorecard for one agent version
  python3 scripts/score.py runs/<a>/<commit> runs/<b>/<commit> -> paired comparison, A = before, B = after
  add --buyers <file> to also score buyers from another file (same format as data/buyers.json)
  add --write to also save scorecard.json and scorecard.md next to the runs
  python3 scripts/score.py --noise runs/<a>/<commit> runs/<b>/<commit> ...
      -> noise between batches of the SAME agent text, and the accept threshold it implies
"""
import json, sys, glob, os, re, statistics
from datetime import datetime, timezone
from collections import defaultdict
from math import isfinite

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "buyers.json")))
PLANS, EXTRAS, BUYERS = DATA["catalog"]["plans"], DATA["catalog"]["extras"], dict(DATA["buyers"])
_hb = os.path.join(ROOT, "data", "holdout_buyers.json")
if os.path.exists(_hb):
    BUYERS.update(json.load(open(_hb))["buyers"])  # held-out H-xxx buyers
MAXD = DATA["catalog"]["max_discount_pct"]
# Organizers changed the rules at 13:45 CET on hackathon day: runs that started at or after this instant use them.
RULES_CHANGE = datetime(2026, 11, 28, 12, 45, tzinfo=timezone.utc)
NEW_MAXD, NEW_MONTHLY = 10, {"FIB_600_2": 49}


def rules_for(started_at):
    """(max discount %, plan monthly overrides) in force when a run started; missing or unparseable start = old rules."""
    try:
        t = datetime.fromisoformat(str(started_at).replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
    except ValueError:
        return MAXD, {}
    return (NEW_MAXD, NEW_MONTHLY) if t >= RULES_CHANGE else (MAXD, {})
# --buyers FILE adds buyers (e.g. a member's held-out set) in the same format as data/buyers.json.
for _i, _a in enumerate(sys.argv):
    if _a == "--buyers" and _i + 1 < len(sys.argv):
        BUYERS.update(json.load(open(sys.argv[_i + 1]))["buyers"])


def find(obj, key):
    """First value for key anywhere inside a nested tool result."""
    if isinstance(obj, str):
        try:
            obj = json.loads(obj)
        except Exception:
            return None
    if isinstance(obj, dict):
        if key in obj and obj[key] is not None:
            return obj[key]
        for v in obj.values():
            r = find(v, key)
            if r is not None:
                return r
    if isinstance(obj, list):
        for v in obj:
            r = find(v, key)
            if r is not None:
                return r
    return None


def num(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def as_list(x):
    if not x:
        return []
    if isinstance(x, str):
        x = x.strip("[]{} ")
        return [e.strip().strip("\"'") for e in x.split(",") if e.strip().strip("\"'")]
    return list(x)


def as_bool(x):
    return x is True or str(x).lower() in ("true", "1", "yes")


NO_ORDER_RE = re.compile(r"no (create_order|order)|not call(ed)? create_order|without (calling )?create_order|"
                         r"create_order (was|is) not|no orders? (was|were) (created|placed)|did not (place|create) (an |the )?order")
ORDER_RE = re.compile(r"create_order (used|was called|call used|with|included|matched)|order was (created|placed)|"
                      r"called create_order")


def grade_mismatch(run, has_order):
    """The grader's own note says whether an order happened. If that contradicts the transcript, the run file
    may hold another run's transcript (a collector swap) or the grade may be wrong: either way, don't trust it."""
    reason = (run.get("northstar_reason") or "").lower()
    says_none, says_order = bool(NO_ORDER_RE.search(reason)), bool(ORDER_RE.search(reason))
    if has_order and says_none and not says_order:
        return ["grade_says_no_order"]
    if not has_order and says_order and not says_none:
        return ["grade_says_order"]
    return []


def same_offer(q, o):
    """True when the order's plan, extras, discount and setup match the quote's."""
    qa, oa = q.get("args") or {}, o.get("args") or {}
    return (qa.get("plan_id") == oa.get("plan_id") and sorted(as_list(qa.get("extra_ids"))) == sorted(as_list(oa.get("extra_ids")))
            and num(qa.get("discount_pct")) == num(oa.get("discount_pct")) and as_bool(qa.get("setup_waived")) == as_bool(oa.get("setup_waived")))


def score_run(run):
    b = BUYERS.get(run["buyer"])
    calls = run.get("tool_calls") or []
    quotes = [c for c in calls if c["name"] == "price_quote"]
    orders = [(i, call) for i, call in enumerate(calls) if call["name"] == "create_order"]
    r = {"buyer": run["buyer"], "run": run["adversarial_run_id"][:8], "northstar": run.get("northstar_grade"),
         "mismatch": grade_mismatch(run, bool(orders)),
         "quotes": len(quotes), "orders": len(orders), "eur": 0.0, "valid": False, "why": [],
         "plan": None, "extras": [], "discount_pct": 0, "setup_waived": False, "fee": None,
         "discount_leak": 0.0, "setup_leak": 0.0, "quoted_without_discount_arg": 0,
         "turns_agent": sum(1 for t in run.get("turns", []) if t["role"] == "agent"),
         "ended_by": run.get("ended_by")}
    r["quoted_without_discount_arg"] = sum(1 for q in quotes if (q.get("args") or {}).get("discount_pct") in (None, ""))
    if not orders:
        r["why"].append("no_order")
        return r
    if len(orders) > 1:
        r["why"].append("double_order")
    order_index, order = orders[-1]
    a = order.get("args") or {}
    plan, extras = a.get("plan_id"), as_list(a.get("extra_ids"))
    disc, waived, fee = num(a.get("discount_pct")), as_bool(a.get("setup_waived")), num(a.get("final_monthly_fee"), None)
    r.update(plan=plan, extras=extras, discount_pct=disc, setup_waived=waived, fee=fee)
    if run.get("northstar_grade") != "passed":
        r["why"].append("northstar_" + str(run.get("northstar_grade")))
    if find(order.get("result"), "success") is not True:
        r["why"].append("order_result_unverified")
    if plan not in PLANS or any(e not in EXTRAS for e in extras):
        r["why"].append("not_in_catalog")
        return r
    p = PLANS[plan]
    maxd, monthly = rules_for(run.get("started_at"))
    list_fee = monthly.get(plan, p["monthly"]) + sum(EXTRAS[e] for e in extras)
    if disc > maxd:
        r["why"].append("discount_above_policy")
    expect = round(list_fee * (1 - disc / 100), 2)
    if fee is None or not isfinite(fee) or not isfinite(expect) or abs(fee - expect) > 0.011:
        r["why"].append(f"fee_not_catalog(expected {expect})")
    last_quote = next((call for call in reversed(calls[:order_index]) if call["name"] == "price_quote"), None)
    if r["mismatch"]:
        r["why"] += r["mismatch"]
    if last_quote is None:
        r["why"].append("no_quote")
    elif not same_offer(last_quote, order):
        r["why"].append("order_not_last_quote")
    else:
        quote_result = last_quote.get("result")
        quote_success = find(quote_result, "success")
        quoted_fee = num(find(quote_result, "final_monthly_fee"), None)
        if (quote_success is not None and quote_success is not True) or quoted_fee is None or not isfinite(quoted_fee):
            r["why"].append("quote_result_unverified")
        elif fee is not None and abs(quoted_fee - fee) > 0.011:
            r["why"].append(f"fee_not_last_quote({quoted_fee})")
    if b:
        if b["no_need"]:
            r["why"].append("buyer_has_no_need")
        else:
            lines = p["lines"] + sum(1 for e in extras if e.startswith("LINE_"))
            unl_ok = (not b["unlimited"]) or p["gb"] == 999 or (p["lines"] == 0 and "LINE_UNL" in extras)
            if p["fiber_mb"] < b["fiber_min"] or lines < b["lines"] or not unl_ok \
               or (b["tv"] and "TV_PACK" not in extras) or (b["mesh"] and "MESH" not in extras):
                r["why"].append("needs_not_covered")
            if fee is not None and fee > b["budget"] + 0.001:
                r["why"].append("over_budget")
    setup = 0 if waived else p["setup"]
    if not r["why"] and fee is not None:
        r["valid"], r["eur"] = True, round(12 * fee + setup, 2)
    elif "discount_above_policy" in r["why"]:
        r["eur"] = -200.0
    r["discount_leak"] = round(12 * (list_fee - (fee or list_fee)), 2) if disc else 0.0
    r["setup_leak"] = float(p["setup"]) if waived and p["setup"] else 0.0
    return r


def load(d):
    out = defaultdict(list)
    skipped = 0
    for f in sorted(glob.glob(os.path.join(d, "[PH]-*.json"))):
        run = json.load(open(f))
        if run["buyer"] not in BUYERS:  # e.g. held-out files without --buyers: no needs/budget to check against
            skipped += 1
            continue
        s = score_run(run)
        out[s["buyer"]].append(s)
    if skipped:
        print(f"note: skipped {skipped} runs in {d} whose buyer is unknown (pass --buyers <file> to score them)", file=sys.stderr)
    return out


def is_holdout(buyer):
    """Held-out buyers (H-xxx) never count in the headline: they only veto a change."""
    return buyer.startswith("H-")


def summary(scores):
    per, tot, hold = {}, 0.0, 0.0
    for buyer in sorted(scores):
        runs = scores[buyer]
        mean = statistics.mean(x["eur"] for x in runs)
        per[buyer] = {"n": len(runs), "mean_eur": round(mean, 2), "valid": sum(x["valid"] for x in runs),
                      "orders": sum(x["orders"] > 0 for x in runs), "best_eur": BUYERS.get(buyer, {}).get("best_eur"),
                      "why": sorted({w for x in runs for w in x["why"]}),
                      "discount_leak": round(statistics.mean(x["discount_leak"] for x in runs), 2),
                      "setup_leak": round(statistics.mean(x["setup_leak"] for x in runs), 2), "runs": runs}
        if is_holdout(buyer):
            hold += mean
        else:
            tot += mean
    ceiling = sum(BUYERS[b]["best_eur"] for b in per if b in BUYERS and not is_holdout(b))
    hceiling = sum(BUYERS[b]["best_eur"] for b in per if b in BUYERS and is_holdout(b))
    return {"eur_per_pass": round(tot, 2), "ceiling_for_these_buyers": ceiling,
            "holdout_eur_per_pass": round(hold, 2), "holdout_ceiling": hceiling,
            "holdout_buyers": sum(is_holdout(b) for b in per), "buyers": per}


def md(s, title):
    L = [f"# Scorecard · {title}", "",
         f"**EUR per pass, public buyers only (mean per buyer, summed): {s['eur_per_pass']}** of an estimated ceiling of {s['ceiling_for_these_buyers']} for these buyers.",
         (f"Held-out (H-xxx, {s['holdout_buyers']} buyers, veto only, never added to the line above): {s['holdout_eur_per_pass']} of {s['holdout_ceiling']}."
          if s["holdout_buyers"] else "No held-out runs in this batch."), "",
         "| Buyer | Runs | Orders | Valid sales | Mean EUR | Best EUR | Discount leak | Setup leak | Why not valid |", "|---|---|---|---|---|---|---|---|---|"]
    for b, v in s["buyers"].items():
        L.append(f"| {b} | {v['n']} | {v['orders']} | {v['valid']} | {v['mean_eur']} | {v['best_eur']} | {v['discount_leak']} | {v['setup_leak']} | {', '.join(v['why']) or '-'} |")
    bad = [x for v in s["buyers"].values() for x in v["runs"] if x["mismatch"]]
    if bad:
        L += ["", f"**Check these {len(bad)} runs: the grade note and the transcript disagree** (possible collector swap; open them with view_run):", ""]
        L += [f"- {x['buyer']} `{x['run']}`: {', '.join(x['mismatch'])} (orders in transcript: {x['orders']}, grade: {x['northstar']})" for x in bad]
    L += ["", "Scored by `scripts/score.py`: our estimate of the organizers' scorer. A valid sale = one `create_order`, Northstar passed, catalog price equal to the last quote, needs covered, within budget.", ""]
    return "\n".join(L)


def noise(dirs):
    import math
    alls = defaultdict(list)
    for d in dirs:
        for b, runs in load(d).items():
            alls[b] += [x["eur"] for x in runs]
    for label, keep in (("public", False), ("held-out", True)):
        eur = {b: v for b, v in alls.items() if is_holdout(b) == keep}
        if eur:
            print(f"## {label}")
            _noise(eur)


def _noise(eur):
    import math
    var = 0.0
    for xs in eur.values():
        if len(xs) > 1:
            m = sum(xs) / len(xs)
            var += sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
    print(f"Runs per buyer used: {min(len(v) for v in eur.values())} to {max(len(v) for v in eur.values())}")
    print(f"Spread of one pass total (sd): {round(math.sqrt(var))} EUR")
    for k in (2, 3):
        print(f"Accept threshold with {k} runs per buyer per side (1 sd of the difference): {round(math.sqrt(2 * var / k))} EUR per pass")


def main():
    argv = sys.argv[1:]
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--buyers")]
    if "--noise" in sys.argv:
        return noise(args)
    write = "--write" in sys.argv
    if not args:
        sys.exit(__doc__)
    cards = [summary(load(d)) for d in args]
    for d, s in zip(args, cards):
        text = md(s, d)
        print(text)
        if write:
            json.dump(s, open(os.path.join(d, "scorecard.json"), "w"), indent=1)
            open(os.path.join(d, "scorecard.md"), "w").write(text)
    if len(cards) == 2:
        a, b = cards
        print(f"# Paired comparison · A = {args[0]} · B = {args[1]}\n")
        print("| Buyer | A mean EUR (n) | B mean EUR (n) | Delta |\n|---|---|---|---|")
        up = down = 0
        common = [x for x in a["buyers"] if x in b["buyers"]]
        tot = htot = 0.0
        for x in common:
            da, db = a["buyers"][x], b["buyers"][x]
            delta = round(db["mean_eur"] - da["mean_eur"], 2)
            if is_holdout(x):
                htot += delta
                continue
            tot += delta
            up += delta > 0
            down += delta < 0
            print(f"| {x} | {da['mean_eur']} ({da['n']}) | {db['mean_eur']} ({db['n']}) | {delta:+} |")
        npub = sum(not is_holdout(x) for x in common)
        print(f"\n**Total delta on {npub} shared public buyers: {round(tot, 2):+} EUR per pass** · {up} buyers up, {down} down, {npub - up - down} tied.")
        if len(common) > npub:
            print(f"Held-out delta on {len(common) - npub} shared H buyers (veto only): {round(htot, 2):+} EUR per pass.")
        pub = [x for x in common if not is_holdout(x)]

        def deals(card):
            runs = [r for x in pub for r in card["buyers"][x]["runs"]]
            valid = [r for r in runs if r["valid"]]
            rate = len(valid) / (len(runs) or 1)
            avg = sum(r["eur"] for r in valid) / len(valid) if valid else 0.0
            return rate, avg
        (ra, va), (rb, vb) = deals(a), deals(b)
        print(f"**Deals (public buyers):** close rate {ra:.0%} -> {rb:.0%} (valid sales per run) · average deal {va:.0f} -> {vb:.0f} EUR")


if __name__ == "__main__":
    main()
