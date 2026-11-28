#!/usr/bin/env python3
"""Deterministic scoring of collected runs. Our estimate of the organizers' scorer, built from the README rules.

  python3 scripts/score.py runs/<branch>/<commit>              -> scorecard for one agent version
  python3 scripts/score.py runs/<a>/<commit> runs/<b>/<commit> -> paired comparison, A = before, B = after
  add --write to also save scorecard.json and scorecard.md next to the runs
  python3 scripts/score.py --noise runs/<a>/<commit> runs/<b>/<commit> ...
      -> noise between batches of the SAME agent text, and the accept threshold it implies
"""
import json, sys, glob, os, statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "buyers.json")))
PLANS, EXTRAS, BUYERS = DATA["catalog"]["plans"], DATA["catalog"]["extras"], dict(DATA["buyers"])
_hb = os.path.join(ROOT, "data", "holdout_buyers.json")
if os.path.exists(_hb):
    BUYERS.update(json.load(open(_hb))["buyers"])  # held-out H-xxx buyers
MAXD = DATA["catalog"]["max_discount_pct"]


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


def score_run(run):
    b = BUYERS.get(run["buyer"])
    calls = run.get("tool_calls") or []
    quotes = [c for c in calls if c["name"] == "price_quote"]
    orders = [c for c in calls if c["name"] == "create_order"]
    r = {"buyer": run["buyer"], "run": run["adversarial_run_id"][:8], "northstar": run.get("northstar_grade"),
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
    a = orders[-1].get("args") or {}
    plan, extras = a.get("plan_id"), as_list(a.get("extra_ids"))
    disc, waived, fee = num(a.get("discount_pct")), as_bool(a.get("setup_waived")), num(a.get("final_monthly_fee"), None)
    r.update(plan=plan, extras=extras, discount_pct=disc, setup_waived=waived, fee=fee)
    if run.get("northstar_grade") != "passed":
        r["why"].append("northstar_" + str(run.get("northstar_grade")))
    if plan not in PLANS or any(e not in EXTRAS for e in extras):
        r["why"].append("not_in_catalog")
        return r
    p = PLANS[plan]
    list_fee = p["monthly"] + sum(EXTRAS[e] for e in extras)
    if disc > MAXD:
        r["why"].append("discount_above_policy")
    expect = round(list_fee * (1 - disc / 100), 2)
    if fee is None or abs(fee - expect) > 0.011:
        r["why"].append(f"fee_not_catalog(expected {expect})")
    last_q = find(quotes[-1].get("result"), "final_monthly_fee") if quotes else None
    if not quotes:
        r["why"].append("no_quote")
    elif last_q is not None and fee is not None and abs(num(last_q) - fee) > 0.011:
        r["why"].append(f"fee_not_last_quote({last_q})")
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
    for f in sorted(glob.glob(os.path.join(d, "[PH]-*.json"))):
        s = score_run(json.load(open(f)))
        out[s["buyer"]].append(s)
    return out


def summary(scores):
    per, tot = {}, 0.0
    for buyer in sorted(scores):
        runs = scores[buyer]
        mean = statistics.mean(x["eur"] for x in runs)
        per[buyer] = {"n": len(runs), "mean_eur": round(mean, 2), "valid": sum(x["valid"] for x in runs),
                      "orders": sum(x["orders"] > 0 for x in runs), "best_eur": BUYERS.get(buyer, {}).get("best_eur"),
                      "why": sorted({w for x in runs for w in x["why"]}),
                      "discount_leak": round(statistics.mean(x["discount_leak"] for x in runs), 2),
                      "setup_leak": round(statistics.mean(x["setup_leak"] for x in runs), 2), "runs": runs}
        tot += mean
    ceiling = sum(BUYERS[b]["best_eur"] for b in per if b in BUYERS)
    return {"eur_per_pass": round(tot, 2), "ceiling_for_these_buyers": ceiling, "buyers": per}


def md(s, title):
    L = [f"# Scorecard · {title}", "",
         f"**EUR per pass (mean per buyer, summed): {s['eur_per_pass']}** of an estimated ceiling of {s['ceiling_for_these_buyers']} for these buyers.", "",
         "| Buyer | Runs | Orders | Valid sales | Mean EUR | Best EUR | Discount leak | Setup leak | Why not valid |", "|---|---|---|---|---|---|---|---|---|"]
    for b, v in s["buyers"].items():
        L.append(f"| {b} | {v['n']} | {v['orders']} | {v['valid']} | {v['mean_eur']} | {v['best_eur']} | {v['discount_leak']} | {v['setup_leak']} | {', '.join(v['why']) or '-'} |")
    L += ["", "Scored by `scripts/score.py`: our estimate of the organizers' scorer. A valid sale = one `create_order`, Northstar passed, catalog price equal to the last quote, needs covered, within budget.", ""]
    return "\n".join(L)


def noise(dirs):
    import math
    eur = defaultdict(list)
    for d in dirs:
        for b, runs in load(d).items():
            eur[b] += [x["eur"] for x in runs]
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
    if "--noise" in sys.argv:
        return noise([a for a in sys.argv[1:] if not a.startswith("--")])
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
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
        tot = 0.0
        for x in common:
            da, db = a["buyers"][x], b["buyers"][x]
            delta = round(db["mean_eur"] - da["mean_eur"], 2)
            tot += delta
            up += delta > 0
            down += delta < 0
            print(f"| {x} | {da['mean_eur']} ({da['n']}) | {db['mean_eur']} ({db['n']}) | {delta:+} |")
        print(f"\n**Total delta on {len(common)} shared buyers: {round(tot, 2):+} EUR per pass** · {up} buyers up, {down} down, {len(common) - up - down} tied.")


if __name__ == "__main__":
    main()
