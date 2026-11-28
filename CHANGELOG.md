# CHANGELOG · Team 07

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

## d11 · 15:56 · deployed
made by:  Juan's Claude improvement session on `juan-d11b-unknown-and-yes` (commit 01a222a7-4b09, forked from dev head 01a222a6-2916 = d10 + coach-10); PR #15, approved, merged and deployed by Juan's decision, merge commit 01a222a7-d599, deployment 01a222a7-f41b. PR #14 (same change on d10) was refused by a conflict with the coach-10 merge. Not a coach PR; no pr-reviewer report; no runs
evidence: the organizers' scoring of d7 (`zz-scorer-public-20261128-143005`, 20 runs read read-only): 6 of 10 winnable losses were "I can't confirm X" followed by the same closing question with nothing else, even when the price fit the budget; 2 orders were invalid because the buyer said yes plus a question and the agent ordered in the same turn
change:   prompt only, two sentences: after a missing detail, if the price already fits what they said they can pay, say so and remind them that without a discount there is no commitment; if a yes comes with a question, answer and ask again, never call create_order in the same turn as answering a question
result:   **not measured.** Deployed at 15:56, one minute past the team's 15:55 limit and before the 16:00 freeze; dev head = deployment, published. Revert = redeploy 01a222a6-2916 (d10 + coach-10) or 01a2229e-3fe1 (d1-on-offer)

## coach-10-voice-on-release · 15:54 · deployed
made by:  coach on `coach-10-voice-on-release` (commit 01a222a4-91ef), PR #13, merge commit 01a222a6-2916, deployment 01a222a6-2aa8 (100% of development traffic); merged and deployed by Pablo; idea from Pablo's live voice call
evidence: on d7, 55% of agent turns carry written symbols that the voice reads literally ("29 euros slash month"), and 0 orders end with the agent leading the close (it thanks and waits); coach-7 showed the fix works but sent one fee as text, coach-8 fixed that
change:   one prompt paragraph on d10 (d7 + d8 fixes + BlueWave line), before "You are calling the customer.": in speech, prices and numbers as spoken, no symbols, slashes, lists or bold; tool arguments always plain numbers; light follow-up (short check-in after answers; after the order confirm, next step, ask once if anything else; one question at a time, no push, never a second order). No tool, node or parameter change
result:   NOT measured on this exact text (0 runs; deployed at the deadline on a team decision, skipping the coach gate and the pr-reviewer report). Same paragraph on d7 (coach-8, 1 run per buyer): written-symbol turns 55% -> 0%, proactive close 0% -> 100% (10 of 10 orders), all orders valid with numeric fees; public EUR -845 (inside the 1,098 noise, P(gain) 0.20), close rate 65% -> 56%. Rollback target: d10 merge 01a222a1-b183

## d10 · 15:50 · deployed
made by:  Juan's Claude improvement session on `juan-d10-d7-bluewave` (commit 01a222a1-0b3d); PR #11, approved, merged and deployed by Juan's decision, merge commit 01a222a1-b183, deployment 01a222a1-d22b. Not a coach PR; no pr-reviewer report; no runs of this exact text
evidence: d7 measured 6,918 EUR per pass over 3 passes on our 20 public tests and 3,347 vs 2,174 on the control buyers, but 3,012 on the organizers' leaderboard, whose buyers mention the competitor BlueWave. The only difference Juan could act on before the 15:55 limit was the competitor line: d7 had a generic one, d1-on-offer named BlueWave
change:   d7 + d8 text restored (revert of the 15:46 rollback) and the competitor sentence replaced by d1-on-offer's: if they mention BlueWave or another competitor's price, ask what they need and what they would pay, quote the plan that fits, use the price steps only if a gap remains, claim nothing about the competitor beyond what the customer said
result:   **not measured.** The cause of the 3,012 is not established, so this is a bet, taken by the team lead against the session's recommendation to stay on d1-on-offer. Revert = redeploy d1-on-offer (01a2229e-3fe1)

## rollback to d1-on-offer · 15:46 · rolled back
made by:  Juan's Claude improvement session on `juan-revert-to-d1-on-offer` (reverts of merge commits 01a22298-efad and 01a2228f-d78e); PR #9, approved, merged and deployed by Juan's decision, merge commit 01a2229e-3fe1, deployment 01a2229e-588e
evidence: the organizers' leaderboard scored d7 at 3,012 EUR (7 orders, 25% conversion; scorer copy `zz-scorer-public-20261128-143005`, head = d7's merge commit), far below the previous deployed text. Our own tests of the same text gave 6,918 over 3 passes and 7,141 on dev after the deploy, and our one BlueWave buyer bought 2 of 2: our tests did not predict the leaderboard. d8 is d7 plus three lines, so it was rolled back with it
change:   prompt and the three tool descriptions restored to d1-on-offer (commit 01a2223d-a48a: offer-selection + 10% cap + d1 ideas). d7 and d8 stay on their branches
result:   `development-branch` head 01a2229e-3fe1 = deployment, published 15:46. Learned: the leaderboard buyers (BlueWave round) are not our 20 tests; a full change of base must be checked against them, and 40+ runs of ours were in flight in the org while the scorer ran. Cause still under investigation (`team/juan/journal.md`)

## coach-8-voice-followup · 15:4x · measured, not deployed (1 pass, time)
made by:  coach on `coach-8-voice-followup` (commit 01a22292-a08b, on d7 merge 01a2228f-d78e), ideas from Pablo's live voice call
evidence: on d7, 55% of agent turns carry written symbols read aloud and 0 of the orders end with the agent leading the close
change:   one paragraph: in speech, prices and numbers as spoken, no symbols, slashes, lists or bold; tool arguments always plain numbers (fixes the coach-7 failure); light follow-up: a short check-in after answers, after the order confirm, next step and ask once if anything else; one question at a time, no push, never a second order
result:   pass 1, 20 public: soft skills symbol turns 55% -> 0%, proactive close 0% -> 100% (10 of 10 orders), all 10 orders valid with numeric fees; public EUR -845 vs d7 (1 run vs 3, inside the 1,098 noise, P(gain) 0.20), close rate 65% -> 56%. Gate v2-ni: continue, non-inferiority needs 3 runs per buyer. Not deployed: no time for passes 2-3 before 15:55. d7 stays deployed

## d8 · 15:40 · deployed
made by:  Juan's Claude improvement session on `juan-d8-pass3-fixes` (commit 01a22291-97e1, forked from the deployed d7); PR #8 (`prs/8.md`), approved, merged and deployed by Juan's decision, merge commit 01a22298-efad, deployment 01a22299-0dd4. Not a coach PR; no pr-reviewer report
evidence: d7's third pass (4,657 EUR): `P-003__1c6fc2f5.json` ordered with the setup fee waived after quoting it unwaived (order not matching the last quote, 0 EUR); `P-015__cf716153.json` lost on "I can't guarantee future prices"; `P-009__866082fe.json` the agent ended the call over mesh installation terms. Also: the organizers' leaderboard showed Team 07 at 3,012 EUR after the d7 deploy
change:   prompt only, on top of d7: "no other fees" also covers installation and equipment in the quote; a list price is the standard price, not a promotion with an end date; when a detail is missing, say what is known and ask for the decision, never end the call over it; order exactly what was last quoted (quote again before waiving setup or changing the discount)
result:   one pass, 19 of 20 public buyers: 6,553 EUR, 11 orders, all valid; P-003 and P-015 sold, P-009 inconclusive. **Not proven** (one pass moves by ~880), no control runs. Revert = redeploy 01a2228f-d78e (d7) or 01a2223d-a48a (d1-on-offer)

## d7 · 15:30 · deployed
made by:  Juan's Claude improvement session (member branches `juan-d7-d1d2-facts` 01a22275-695a, measured, and `juan-d7-deploy` 01a2228c-86d4, the same text ported onto the dev head); PR #7 (`prs/7.md`), approved, merged and deployed by Juan's decision, merge commit 01a2228f-d78e, deployment 01a22290-0b29. Not a coach PR; no pr-reviewer report
evidence: d1 alone under the 13:45 rules (`juan-d6-d1-cap10`, 3 passes): 6,622, +103, with 2 orders without a clear yes (P-020, P-004) and 0 of 3 on P-016. d1 + d2 (`juan-d5-d1d2-cap10`, 3 passes): 6,466, -53, no orders without a yes but P-016/P-020 lost because the agent could not say "no commitment" (`P-020__1f7e884e.json`). d7 adds the company facts to d5
change:   prompt and the three tool descriptions replaced (names, parameters, model, nodes unchanged): d1 Phase 1 on Pablo's v1 Phase 2 and tool wording; discount ladder 5 then 10, never above 10; a competitor's price handled with the same steps; "a price, a budget or an answer is not a yes"; offer the plan without unrequested extras before saying nothing fits; facts block (no commitment on base plans, 12 months only with a discount, no other fees beyond the quote, free number transfer, 48 h install)
result:   public 20, 3 passes (60 runs): 6,918 EUR per pass vs deployed d1-on-offer 6,519 (3 passes): **+398, below the 720 threshold: not proven** (passes 8,595 / 7,501 / 4,657); 4 buyers up, 3 down; close rate 52% -> 58%; 0 orders without a yes, 0 double orders, max discount 10%; 1 of 36 orders did not match the last quote (P-003, setup waiver). Control (8 blind buyers x2): 3,347 vs 2,174 for the deployed text, noise 648: this is what the decision rests on. Not measured: BlueWave buyers, the web call. Revert = redeploy 01a2223d-a48a

## coach-7-voice-close · 15:2x · rejected (never merged)
made by:  coach on `coach-7-voice-close` (commit 01a22278-7218), idea from Pablo's live voice call (prices read as "29 euros slash month"; agent waits silently after the order)
evidence: champion runs: 184 of 368 agent turns carry written symbols (EUR signs, /month, bold); 0 of 41 orders end with the agent offering more help
change:   one prompt sentence: write prices and numbers as spoken, no symbols, slashes, lists or bold; after the order confirm in one sentence, say the next step (installation within 48 hours) and ask if anything else is needed; never a second order
result:   pass 1 (1 run per buyer, 19 buyers): soft skills moved as predicted, written-symbol turns 48% -> 0%, proactive close after the order 0% -> 90%; public EUR +295 (P(gain) 0.59, inside noise), close rate 57% -> 53%. Rejected by the non-inferiority gate (v2-ni) on a guardrail break: in P-004 the agent passed final_monthly_fee as the text "15 euros a month", create_order failed and the sale was lost. Learned: spoken-format rules must say they apply to speech only, tool arguments stay plain numbers. Not re-measured before the 15:30 freeze

## d9 · 15:23 · rejected (never merged)
made by:  Juan's Claude benchmark session on `juan-d9-deployed-v3answer` (commit 01a2227b-a5fd, forked from the deployed d1-on-offer); public passes by that session, control runs by session juanl-c2
evidence: benchmark of every batch run after the 13:45 market update (`team/juan/journal.md` 15:03): no challenger above the deployed text (6,441 EUR per pass, 4 runs per buyer); biggest loss category on it is the unanswerable detail (~3,600 EUR per pass, `metrics/development-branch/d1-on-offer-01a2223d-a48a/summary.md`), and 3 of 10 lost runs ended on an offer of "written confirmation" the agent cannot send
change:   prompt only, on the deployed text: section "Answer accurately" replaced by Pablo's v3 wording (look it up first, the company facts, one fixed answer plus the true safeguard for a detail nobody holds, no written-confirmation or callback offers, euros only); one clause in "Close and end": a price or a budget is not consent
result:   public 20, 2 runs per buyer (`runs/juan-d9-deployed-v3answer/d9-01a2227b-a5fd/`): 6,441 -> 5,497 EUR per pass, -944 (1 sd 689), P(gain) 0.12, 3 buyers up, 4 down, close rate 57% -> 53%: gate v2 reject (futility). 0 invalid orders, 0 orders without a yes. Control (8 blind buyers x2): 2,366 vs 2,174, inside noise. Cause: the "I don't have that detail on this call" line fired in 12 of 40 runs, also on coverage and price-guarantee questions the deployed text answered or let pass (P-009 0 of 2 vs 3 of 4), and the buyer refused after it. Third measurement against this wording (d4 -188, d9 two passes). Deployed text unchanged

## d1-rules · 15:10 · rejected (never merged)
made by:  Juan's Claude session on `juan-d1-rules` (commit 01a22263-e896): d1 as measured in the morning, plus only the 13:45 rule changes (discount steps 5/10, never above 10% in the prompt and `price_quote`; BlueWave line)
evidence: d1 was the best measured text under the old rules (7,096, 3 runs per buyer); the question was whether it still beats the deployed d1-on-offer under the new rules
result:   6,049 vs 6,519 EUR per pass (3 runs per buyer each side): -470, threshold 720; close rate 52% -> 48%; no discount above 10% · decision: rejected, deployed d1-on-offer stays (`team/juan/journal.md` 15:10)

## coach-6-cold-open · 15:05 · rejected (never merged)
made by:  coach on `coach-6-cold-open` (commit 01a2225f-4d08, runs tagged 01a22260-95b6), full loop: analyse -> propose -> measure -> gate
evidence: champion loss map (`metrics/`): after unanswerable details (owned by candidate B), P-001 lost 2 of 2 champion runs at the opener ("Who is this?" / "not interested" -> agent says goodbye with no question)
change:   one prompt sentence: an early "not interested" with no reason, before any need is known, gets one short honest reminder (they asked on the website) and one easy question; a second no or any reason ends the call politely, never a second push
result:   public 20, 2 runs per buyer vs 3 on the champion: 6,515 -> ~5,200 EUR per pass, -1,333, P(gain) 0.05, close rate 57% -> 44%: gate v2 early stop, rejected. Mechanism: the rule fired in 4 of 40 runs; P-001 recovered (2 of 2 sold vs 1 of 3), P-006 refused twice (no push), no-need buyers unaffected; the drop came from 5 buyers the rule never touched (pass-to-pass noise). Own buyers: G-004 (BlueWave) sold at 5% both passes. Learned: a narrow rule (~10% of calls) cannot be proven in 3 passes; bundle it with a bigger change or drop it

## d1-on-offer · 14:00 · deployed
made by:  coach (`coach-4-d1-on-offer`, commit 01a22234-6931, candidate A of `coach/PLAN.md` step 2: d1 ideas ported onto the deployed offer-selection); merged and deployed by Juan (team lead) before its own runs, PR #6 (`prs/6.md`), merge commit 01a2223d-a48a, deployment 01a2223d-cde9
evidence: Juan's d1 (`juan-discovery` 01a221ff-65d4) is the best measured version of the day: 7,096 EUR per pass, 3 runs per buyer, vs the v1 text 6,546 over 5 runs (+550, below the ~656 threshold); close rate 50% -> 57%; 0 Spanish drift (v1 5 of 60), 0 turns over 3 sentences, 0 opening losses (`diagnostics/juan-discovery/01a221ff-65d4.md`)
change:   Prompt only, three edits on top of offer-selection + 10% cap: speak the customer's language and never switch on your own; if the customer already knows what they want or is in a hurry, ask nothing more and quote; if no plan matches exactly, present the nearest covering plan as cover for the need, never the unrequested part as a cost
result:   confirmation 3 runs per buyer (`runs/development-branch/d1-on-offer-01a2223d-a48a/`): 6,519 EUR per pass vs offer-selection 6,671 (2 runs, measured before the 13:45 price change): -151, inside the noise; close rate 52% both; no discount above 10% · decision: kept. Revert = redeploy 01a2222e-fe13

## hotfix-10pct · 13:47 · deployed
made by:  Javier's Claude session on `javier-hotfix-10pct` (commit 01a2222c-9552, forked from the deployed offer-selection), PR #5 (`prs/5.md`), merge commit 01a2222e-fe13, deployment 01a2222f-1224
evidence: market update 13:45: `discount_policy` max_pct 15 -> 10 (steps 5,10), FIB_600_2 55 -> 49, competitor BlueWave (Fiber 600 + 2 lines at 45). The deployed prompt and `price_quote` description still offered 15%, and `price_quote` applies any value, so a 15% sale would now break policy
change:   prompt discount ladder "5% or 10%" plus "Never offer more than 10%"; one line for BlueWave or any competitor price: ask need and target price, quote the plan that fits, use the same ladder, claim nothing about the competitor beyond what the customer said. `price_quote` description: steps 5 or 10, never more than 10. Tool names and parameters unchanged
result:   compliance fix, no EUR claim. Merged before the 4 smoke runs (P-003, P-009, P-011, P-020) finished because every minute on the old text risked a violation; those runs are checked for any discount above 10 after deploy. Scorer now applies the rules in force at each run's start (`scripts/score.py`, 12:45Z cutover). Revert: redeploy 01a22220-ccd0 (only if the cap is lifted again)

## offer-selection · 13:28 · deployed
made by:  Javier's Claude session on `javier` (commit 01a221ed-661a), rebased as `javier-deploy` (01a22220-a8f7), PR #4, merge commit 01a22220-ccd0; deployed by Javier's request after the team asked for his best version
evidence: `team/javier/journal.md` 13:05 table: lost sales came from quoting before comparing eligible plans and extras
change:   prompt "Discover and recommend" section: rule out any option that misses a minimum or includes a ruled-out service, count included lines and data before extras, quote the lowest list-price option that fits. Javier's `price_quote`, `create_order` and `get_catalog` descriptions replace v2's (conflicts resolved to the tested state)
result:   public 20: 6,670.80 EUR per pass (2 runs per buyer) vs v2 6,367 (3 runs per buyer): +304, inside the ~984 noise. No held-out score for this exact version: held-out runs on `javier`, `javier-v3`, `javier-v2plus` in flight. Risk: it drops v2's tool-description wording; revert by redeploying v2 head 01a221fc-5618

## v2 · 12:51 · deployed
made by:  Pablo's Claude session on `pablo-pricing-v1` (member branch, not the coach); merged and deployed by Juan by team decision, before the pr-reviewer report finished
evidence: baseline patterns 3 and 4 (`diagnostics/development-branch/01a21ea0-6f9a.md`): orders without a `price_quote` (P-018, 2 of 2 runs invalid); discounts at the first objection, with no reason or 12-month commitment (P-003, P-011, P-020)
change:   PR #1 (`prs/1.md`), merge commit 01a221fc-5618. `price_quote` description: quote before any price and after any change, `discount_pct` always explicit (0 by default), smallest 5/10/15 step only after a cheaper plan, setup waived only when it is the objection. `create_order` description: exactly once, after a clear yes, same parameters as the last quote. Prompt: "around 50 euros" anchor replaced by "never say a price from memory"; Phase 2 replaced by: ask for the decision after each quote, discount ladder, honest exit, one order at the last quote
result:   public 20: 4,886 (baseline, 1 run per buyer) and 4,397 (baseline repeat, 1 run) -> 6,367 EUR per pass (3 runs per buyer): +1,481 vs baseline, +1,726 vs the two-pass average; noise threshold ~984. 30 of 30 orders valid, no double orders, no discount above 15%. Held-out (veto): 2,553 vs 1,314 on 8 buyers · regressions: P-008 0 of 3 (baseline 1 of 2); P-003, P-006, P-012, P-014 lost some runs (`impact/pablo-pricing-v1__01a221bf-de54.md`). The baseline has only 1-2 runs per buyer: confirmation pass on `development-branch` next
correction (13:40, Juan): measured again by the coach with 2 runs per buyer on each side: deployed text 6,814 EUR per pass (`runs/development-branch/01a221fc-5621`) vs starting agent 5,796 (2 passes): **+1,018**, at the noise threshold (~925-1,133), not the +1,481 above. "v2" here is the deployed version number; the text is Pablo's v1 (`pablo-pricing-v1`).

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

## Integrated close revision · 12:31 CET · rolled back on Javier's test branch

The revision in HappyRobot commit `01a221e3-51b5` clarified conditional consent and setup waivers. Two runs per buyer on both versions showed public EUR/pass of 5,800.30 → 5,782.30 and held-out EUR/pass of 4,319.20 → 2,893.00. Transcript `H-01__c72227fd.json` showed two order calls despite a passing Northstar. Restored the first integrated candidate on `javier` in commit `01a221ed-647c` for further tests. Evidence and baseline deltas are in `team/javier/journal.md`.

## C1 · 12:16 CET · rolled back on Javier's test branch

The C1 change added company-policy facts and guidance for answering questions when details are unknown. The baseline prompt was restored on HappyRobot branch `javier` in commit `01a221c1-2b0f`. The held-out test definitions are still available on that branch.

| Cohort | Baseline EUR/pass | C1 EUR/pass | Delta | Two-run noise |
|---|---:|---:|---:|---:|
| Public (20 buyers) | 4,641.60 | 4,458.30 | −183.30 | 1,205 |
| Held-out (10 buyers) | 3,140.30 | 2,892.00 | −248.30 | ~995 |

Each cohort had two transcripts per buyer per side. The public baseline uses the Nov 28 09:25–09:26 UTC window in `runs/development-branch/01a21ea0-6f9a/` and the second pass in `runs/javier/baseline-public-2/`. The held-out baseline in `runs/javier/baseline-heldout/` finished before C1 was committed. C1 itself is the 10:44–10:47 UTC batch in `runs/javier/01a221c1-2b0f/`. That directory is named for the working commit ID HappyRobot later assigned to the rollback, so use the run window to identify C1.

Five public C1 audits were pending and one held-out baseline audit failed to complete. Orders without a passing audit earn zero. Even if both pending C1 orders passed, the public delta would be +603.30 EUR per pass. The held-out delta would widen to −758.80 EUR per pass if the unaudited baseline order passed. One held-out buyer went from two valid sales to zero. Northstar flagged two C1 orders without explicit consent. Those results rule out promoting C1 on its own.

## v1 · 10:25 · starting agent
made by:  nobody (untouched baseline on `development-branch`)
evidence: 20 public buyers, 1 run each: `runs/development-branch/01a21ea0-6f9a/`, diagnosis in `diagnostics/development-branch/01a21ea0-6f9a.md`
result:   4,886 EUR per pass, 8 of 20 valid sales, scored by `scripts/score.py` (our estimate of the scorer). 1 run per buyer, so the noise is not measured yet
