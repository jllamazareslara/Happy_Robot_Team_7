# CHANGELOG · Team 07

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

## offer-selection · 12:30 · deployed
made by:  Javier's Claude session on `javier` (commit 01a221ed-661a), rebased as `javier-deploy` (01a22220-a8f7), PR #4, merge commit 01a22220-ccd0; deployed by Javier's request after the team asked for his best version
evidence: `team/javier/journal.md` 13:05 table: lost sales came from quoting before comparing eligible plans and extras
change:   prompt "Discover and recommend" section: rule out any option that misses a minimum or includes a ruled-out service, count included lines and data before extras, quote the lowest list-price option that fits. Javier's `price_quote`, `create_order` and `get_catalog` descriptions replace v2's (conflicts resolved to the tested state)
result:   public 20: 6,670.80 EUR per pass (2 runs per buyer) vs v2 6,367 (3 runs per buyer): +304, inside the ~984 noise. No held-out score for this exact version: held-out runs on `javier`, `javier-v3`, `javier-v2plus` in flight. Risk: it drops v2's tool-description wording; revert by redeploying v2 head 01a221fc-5618

## v2 · 12:51 · deployed
made by:  Pablo's Claude session on `pablo-pricing-v1` (member branch, not the coach); merged and deployed by Juan by team decision, before the pr-reviewer report finished
evidence: baseline patterns 3 and 4 (`diagnostics/development-branch/01a21ea0-6f9a.md`): orders without a `price_quote` (P-018, 2 of 2 runs invalid); discounts at the first objection, with no reason or 12-month commitment (P-003, P-011, P-020)
change:   PR #1 (`prs/1.md`), merge commit 01a221fc-5618. `price_quote` description: quote before any price and after any change, `discount_pct` always explicit (0 by default), smallest 5/10/15 step only after a cheaper plan, setup waived only when it is the objection. `create_order` description: exactly once, after a clear yes, same parameters as the last quote. Prompt: "around 50 euros" anchor replaced by "never say a price from memory"; Phase 2 replaced by: ask for the decision after each quote, discount ladder, honest exit, one order at the last quote
result:   public 20: 4,886 (baseline, 1 run per buyer) and 4,397 (baseline repeat, 1 run) -> 6,367 EUR per pass (3 runs per buyer): +1,481 vs baseline, +1,726 vs the two-pass average; noise threshold ~984. 30 of 30 orders valid, no double orders, no discount above 15%. Held-out (veto): 2,553 vs 1,314 on 8 buyers · regressions: P-008 0 of 3 (baseline 1 of 2); P-003, P-006, P-012, P-014 lost some runs (`impact/pablo-pricing-v1__01a221bf-de54.md`). The baseline has only 1-2 runs per buyer: confirmation pass on `development-branch` next

## coach-1-facts · 12:43 · rejected (never merged)
made by:  coach on `coach-1-facts` (commit 01a221dc-45ba)
evidence: baseline pattern 1, buyers leave on questions the agent can't answer (6 buyers, ~4,156 EUR/pass, `diagnostics/development-branch/01a21ea0-6f9a.md`)
change:   prompt section "Company facts you can state" (commitment, no other fees, 12-month price, portability, 48 h install, from `company_docs`) plus a rule for unknowns. No tool description change
result:   54 of 60 runs: 5,034 vs 4,886 EUR/pass (+148, inside the ~1,000 noise) · new discount above policy on P-017 · decision: rejected alone; facts text kept to combine with v1's quote discipline (`coach/QUEUE.md`, `team/coach/journal.md` 12:5x)

## pablo-close v2 · 12:42 · rejected (never merged)
made by:  Pablo's Claude session on `pablo-close` (commit 01a221d6-2ad9, forked from v1)
evidence: clean v1 diagnosis (`diagnostics/pablo-pricing-v1/01a221d4-99d6.md`): after "I can't confirm X" the agent handed the buyer the exit, 10 runs, 2,687 EUR/pass
change:   Phase 2 only: new section "When you can't confirm something" (say so once, restate the offer, ask for the decision); no discount when the list price fits the stated budget; no extras the plan already includes; "confirm X" is not a yes
result:   56 of 60 runs vs clean v1: -2,597 EUR/pass (1 buyer up, 11 down, 8 tied), more than 2x the noise · cause: the fallback became the default answer (P-003 "can't verify mesh availability" although MESH is in the catalog; P-018 "can't confirm a commitment period" and the same close repeated 3 times) · decision: rejected, branch kept as evidence (`runs/pablo-close/01a221d6-bd9b/`, `team/pablo/journal.md` 12:42, `insights/LEARNINGS.md`)

## v1 · 10:25 · starting agent
made by:  nobody (untouched baseline on `development-branch`)
evidence: 20 public buyers, 1 run each: `runs/development-branch/01a21ea0-6f9a/`, diagnosis in `diagnostics/development-branch/01a21ea0-6f9a.md`
result:   4,886 EUR per pass, 8 of 20 valid sales, scored by `scripts/score.py` (our estimate of the scorer). 1 run per buyer, so the noise is not measured yet
