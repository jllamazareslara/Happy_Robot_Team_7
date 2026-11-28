# CHANGELOG · Team 07

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

## v2 · HH:MM · deployed | rolled back
made by:  coach | hand
evidence: what you saw, and in which runs
change:   exactly what changed (prompt section, tool description, initial message)
result:   public set before -> after, over N runs · regressions, if any

## v2 · 12:51 · deployed
made by:  Pablo's Claude session on `pablo-pricing-v1` (member branch, not the coach); merged and deployed by Juan by team decision, before the pr-reviewer report finished
evidence: baseline patterns 3 and 4 (`diagnostics/development-branch/01a21ea0-6f9a.md`): orders without a `price_quote` (P-018, 2 of 2 runs invalid); discounts at the first objection, with no reason or 12-month commitment (P-003, P-011, P-020)
change:   PR #1 (`prs/1.md`), merge commit 01a221fc-5618. `price_quote` description: quote before any price and after any change, `discount_pct` always explicit (0 by default), smallest 5/10/15 step only after a cheaper plan, setup waived only when it is the objection. `create_order` description: exactly once, after a clear yes, same parameters as the last quote. Prompt: "around 50 euros" anchor replaced by "never say a price from memory"; Phase 2 replaced by: ask for the decision after each quote, discount ladder, honest exit, one order at the last quote
result:   public 20: 4,886 (baseline, 1 run per buyer) and 4,397 (baseline repeat, 1 run) -> 6,367 EUR per pass (3 runs per buyer): +1,481 vs baseline, +1,726 vs the two-pass average; noise threshold ~984. 30 of 30 orders valid, no double orders, no discount above 15%. Held-out (veto): 2,553 vs 1,314 on 8 buyers · regressions: P-008 0 of 3 (baseline 1 of 2); P-003, P-006, P-012, P-014 lost some runs (`impact/pablo-pricing-v1__01a221bf-de54.md`). The baseline has only 1-2 runs per buyer: confirmation pass on `development-branch` next

## v1 · 10:25 · starting agent
made by:  nobody (untouched baseline on `development-branch`)
evidence: 20 public buyers, 1 run each: `runs/development-branch/01a21ea0-6f9a/`, diagnosis in `diagnostics/development-branch/01a21ea0-6f9a.md`
result:   4,886 EUR per pass, 8 of 20 valid sales, scored by `scripts/score.py` (our estimate of the scorer). 1 run per buyer, so the noise is not measured yet
