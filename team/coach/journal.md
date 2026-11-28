# Journal · the coach

One entry per cycle that tested or decided something, newest at the bottom. Rejected ideas stay here with their numbers.

## 12:2x · coach-1-facts started
saw:      idea 1 (facts, `diagnostics/development-branch/01a21ea0-6f9a.md` pattern 1) is top of the queue; javier-facts has no change yet. No member branch beats the noise threshold so far.
change:   `coach-1-facts` from development-branch: prompt gets a "Company facts you can state" section (from `company_docs` `facts`) and a rule for unknowns. Commit 01a221dc-45ba. No tool or tool-description change.
expect:   P-001, P-010, P-016, P-020 (commitment, fixed price, fees questions) move from no order to sale.
result:   pass 1 of 3 launched (20 runs); pass 2 and 3 follow one at a time.
next:     collect, score, compare against development-branch (needs 3 runs per buyer; baseline has 1-2 so far).

## 12:4x · coach-1-facts pass 1 (01a221dc-74dc)
saw:      5,291 EUR per pass vs baseline 4,886: +405 on 1 run per side, below the ~1,000 threshold. 1 buyer up (P-009 +734), 4 slightly down (P-004 northstar failed, P-006/P-007 discount given, P-017 setup charged). Questions on commitment, fixed price and fees are now answered (P-016, P-010) but those buyers still did not order: P-016 stopped at a written-contract question, P-010 at "unlimited calls and SMS", P-020 at the price after discount.
learned:  facts alone remove the "I don't have that" exit but move to the next unknown detail; closing after an unknown is where Pablo's v2 works. Combining facts with v1/v2 closing is a candidate for a later coach branch.
result:   pass 2 of 3 launched; decision after 3 passes. Baseline still has 1 run per buyer: needs 2 more passes on development-branch before a valid paired comparison.

## 12:5x · coach-2-quote started
saw:      Pablo's clean v1 on `pablo-pricing-v1`: 6,367 EUR/pass, +1,481 vs baseline, 30 of 30 orders valid, 0 double orders (`diagnostics/pablo-pricing-v1/01a221d4-99d6.md`). v2 refuted. `coach-1-facts` pass 1 only +405.
change:   `coach-2-quote` from development-branch, commit 01a221f6-11af: price_quote and create_order descriptions (when to call, explicit discount_pct, one order after a clear yes) and Phase 2 (decision asked after each quote, ladder: ask amount, cheaper plan, setup waiver, smallest discount with reason and 12 months). Own wording, no buyer details, tool names and parameters untouched. The "around 50 euros" line replaced by "never say a price from memory".
expect:   P-018 valid (+504), P-003 leak gone, fewer unquoted or doubled orders.
result:   pending: baseline needs 3 runs per buyer (pass 2 launched on development-branch), coach-2 3 runs per buyer and held-out copies still to launch.

## 12:5x · coach-1-facts rejected alone
saw:      54 of 60 runs (3 passes, a few still in flight): 5,034 EUR per pass vs baseline 4,886 (+148, 1 baseline run per buyer, noise ~1,000). Valid sales hold on P-012, P-015, P-007; losses on P-004 and P-006 (northstar failed on orders without a clear yes), P-009 and P-017 (discount given, one above the 15% policy on P-017). Buyers with commitment or fee questions get answers now (P-016 1 of 3 sells) but P-010, P-011, P-013, P-020 still do not order.
learned:  stating facts removes one exit, but nothing in this change controls discounts or the moment of the order, so it gains little and adds leaks. Facts are worth combining with the quote discipline of coach-2, not alone.
next:     measure coach-2-quote; if it passes, a later coach branch adds the facts section on top of it.

## 12:5x · PR #1 merged by Juan; coach-2 cancelled; coach-3-facts-on-v1 started
saw:      Juan merged Pablo's v1 (+1,481 vs baseline, 3 runs vs 1) and deployed it at 12:48-12:51 (CHANGELOG v2). `coach-2-quote` was a rewrite of the same idea: cancelled before any run.
change:   `coach-3-facts-on-v1` from the new development-branch, commit 01a221fd-34ea: adds the company facts section; for what is still unknown it says: check get_catalog and the facts first, say it once, restate what is confirmed, ask for the decision, never end the call over a detail. (v1 diagnosis: 2,687 EUR/pass lost to exits after "I can't confirm X"; Pablo's v2 failed by scripting the unknown and stopping lookups, so this one keeps the lookup first.)
expect:   P-001, P-010, P-016, P-003 (unknowns on commitment/fees) up; no change in order discipline.
result:   pass 1 of 3 launched 12:5x. A side = new development-branch: confirmation passes still to run. Held-out copies not yet on this branch.

## 13:0x · baseline re-measured: v1's gain is smaller than first reported
saw:      second full pass of the OLD baseline (development-branch text before PR #1, 12:38-12:47, runs/development-branch/01a21ea0-6f9a): with both passes the baseline is 5,796 EUR per pass (2 runs per buyer; first pass alone was 4,886). Pablo's v1 (3 runs per buyer) 6,367 vs that baseline: +571 per pass, 6 buyers up, 8 down, 6 tied. Noise from the baseline batches (sd of one pass 553; threshold 553 with 2 runs per side, 452 with 3).
learned:  v1 is above the noise threshold only barely (+571 vs 553), not by the +1,481 in PR #1, because the first baseline pass was low. Wide pass-to-pass spread (4,886 to ~6,700 for the same text) means any claim needs 3+ passes on both sides. v1 is not worse than baseline, so no revert.
next:     run confirmation passes on the NEW development-branch (v1) as A side for coach-3-facts-on-v1; compare coach-3 against those, not against the old baseline.

## 13:1x · frozen branches, v1 confirmation pass 1
change:   `coach/frozen_branches.txt` now lists `pablo-pricing-v1` (source of merged PR #1), and the coach's own `coach-1-facts` and `coach-2-quote` (rejected / cancelled). Did not create `pablo-pricing-v1-r2`: Pablo already has `pablo-v2` (id 01a22209-c6d2) cut from the new development-branch; he should note it in his journal and the CLAUDE.md branch table.
runs:     confirmation pass 1 of the NEW development-branch (v1, commit 01a221fc-5618) launched 13:1x as A side for coach-3-facts-on-v1; coach-3 pass 1 (launched 12:55) being collected.

## 13:3x · coach-3-facts-on-v1 rejected; v1 confirmed
saw:      new development-branch (v1, commit 01a221fc-5621) 6,814 EUR per pass over 2 runs per buyer (40 runs; old baseline 5,796 with 2 per buyer: +1,018, noise threshold ~925-1,133). coach-3 (facts on v1, commit 01a221fd-5d9a) 6,418 over 2 per buyer (pass 1 alone was 8,024, pass 2 much lower): -396 vs v1, 4 buyers up, 5 down, close rate 50% -> 48%. Losses: P-003, P-009, P-010, P-020 (the buyers where v1 closed on the first quote now ask more questions and leave); gains: P-001, P-007, P-011.
learned:  1) v1 holds on a second measurement: no revert. 2) Facts + 'never end the call over a detail' does not add EUR on top of v1; the unknown-question losses are partly buyers who would not buy anyway. 3) One pass of 20 can swing by ~1,600 (8,024 then ~4,800 for the same text), never judge on one pass.
next:     coach-3 frozen. Next idea: discovery before the first offer (queue idea 2) on top of v1; Juan's `juan-discovery` d1 pass 1 was 7,396 (1 run per buyer), check his runs before writing a coach version.

## 13:5x · plan step 1 started, candidate A committed
saw:      coach/PLAN.md (Juan, 13:45) overrides the queue until 15:30. Deployed dev = Javier's offer-selection (13:28) + 10% cap hotfix. Open PRs #2 (Pablo, unmeasured) and #3 (Javier, stale: already deployed via another PR) belong to the members; the coach does not merge them.
change:   step 1: pass 1 of 3 on development-branch launched 13:52. Step 2: `coach-4-d1-on-offer` from dev head, three small prompt edits only (language lock; skip questions if the customer already knows what they want; nearest plan presented as covering the need). Dev's prompt already has the short opening and one-question discovery, so A is a small delta over dev, not d1's whole Phase 1.
next:     collect pass 1, launch passes 2 and 3 one at a time, then A, then B.

## 14:0x · coach-4 candidate A deployed by Juan before measurement; champion updated
saw:      PR #6 (coach-4-d1-on-offer, commit 01a22234-6931) merged and deployed 14:00 by Juan (merge 01a2223d-a48a). Coach CLAUDE.md is now a 3-stage loop with champion benchmark, ledger and auto-rollback. My step-1 pass on the hotfix-10pct text (launched 13:49, 20 runs) is now the A side to judge d1-on-offer against.
change:   `coach/CHAMPION.md` rewritten (current = d1-on-offer, previous = hotfix-10pct as rollback target), ledger row 8, `coach-4-d1-on-offer` frozen. Not launched: a new pass, because 17 runs started 14:02 are in flight (likely the post-deploy confirmation).
next:     collect the hotfix pass (A side) and the 14:02 pass (B side, d1-on-offer), score, metrics, then apply the auto-rollback rule; G buyers still missing (`data/own_buyers.json` does not exist): run buyer-designer.

## 14:25 · post-deploy check of d1-on-offer (auto-rollback rule)
saw:      pass of the deployed text (runs on `coach-4-d1-on-offer`, same commit text, launched by Juan 14:02): 6,207 EUR per pass, close rate 50%. Hotfix-10pct pass (my 13:49 launch): 5,329, close rate 45%. Delta +878 over 1 run per buyer, 3 buyers up, 2 down. Not below the previous champion, so the rollback rule does not fire. Not proof either: noise threshold with 2 runs per side is ~945.
change:   none to the agent. CHAMPION.md updated, ledger row 8 closed as `kept`. A pass on development-branch (d1-on-offer text) launched 14:21 to put its own runs in the benchmark.
learned:  all collectors saw that `get_adversarial_test_runs` lists only 25 runs per test across all branches, so collect each batch soon after it ends. Run pools differ in size (many runs on the same shared tests), which makes a clean paired comparison depend on collecting by branch + time window.
next:     collect the 14:21 dev pass; G buyers (buyer-designer) and conversation-analyst labels still not done; candidate B (reassure on unverifiable details, PLAN step 3) is the next proposal, only once nothing else is under measurement.

## 14:3x · coach loop stopped on Juan's request
what:     the recurring /coach cron (every 15 min) of this session was deleted; no new cycles, collectors, branches or deployments. Requested by Juan through another of his sessions (relayed by message, not typed here).
state:    champion = d1-on-offer (PR #6, deployed 14:00 by Juan). One pass of 20 runs on development-branch (d1 text) was launched at 14:21 and is not collected; the hotfix pass and the coach-4 pass are scored (5,329 vs 6,207). Nothing half-edited, no open coach PR, no rollback needed. Candidate B (PLAN step 3) and the G buyers were not started.

## 14:24 · coach restarted in Pablo's session (self-paced /loop /coach), new 3-stage loop
state:    HappyRobot development head 01a2223d-a48a = live deployment, 0 uncommitted: champion d1-on-offer confirmed. Juan's sessions measure the champion (passes 2-3 on development-branch) and build PLAN step 3 / candidate B on `juan-d4-reassure`: the coach does not duplicate either.
gate:     champion (2 batches, 1 run per buyer each) vs hotfix-10pct pass: +1,059, P(gain) 0.81, close rate 50% -> 56%: continue, not proven and not worse, so no rollback.
started:  stage 1 labels of the 20 lost champion runs (conversation-analyst x2); first own test buyers G-001 (unverifiable detail, honest answer sells), G-002 (decided and hurried, punishes over-discovery), G-003 (no need, must not be sold) on new branch `coach-5-gsuite` (01a22251-4f24, identical to dev), validated with 1 run each.
next:     loss map from labels; G runs as the champion's G benchmark; copy the G suite to `juan-d4-reassure` (ask Juan) so candidate B gets the G layer.

## 14:27 · stage 1 loss map of the champion (20 lost runs labelled, 2 batches)
saw:      unanswerable_detail is the biggest loss on both batches: 4-5 runs, 3,145-3,635 EUR per pass (channels, taxes/VAT included, 12-month price permanence, ping; the agent offers written details and the buyer waits or asks for a callback: P-002, P-008, P-010, P-011, P-013, P-015, P-016). Then ended_too_early 528-2,219 (P-001 hangs up after the opener; P-002/P-014 transcripts stop on the agent's first question, ended_by unknown: possible platform cut-offs, a noise source), wrong_offer 877 (P-008, unneeded LINE_UNL), no_need P-005/P-019.
learned:  the loss map points at the same mechanism as Juan's candidate B (`juan-d4-reassure`, unknown-detail-reassure): the coach backs it and does not write a second version. Note: `needs_asked_before_offer` is only labelled on lost runs, so it is not comparable across batches yet.
fix:      metrics.py reads labels written in cp1252 by subagents on Windows.

## 14:28 · cycle: waiting on G validation and Juan's passes; two notes
state:    no PR open; dev head unchanged (01a2223d-a48a); champion pass 2 (Juan) and d4 pass 1 (Juan, candidate B) in flight; G-001..G-003 created on `coach-5-gsuite` (tests 01a22252-9ba2, -9ece, -a21f), validation runs in flight.
rules:    organizers now allow workflow changes under four conditions (Juan 14:21); docs/1-KNOWN.md updated. The leaderboard plays BlueWave buyers since 13:45, our public 20 don't: a gap in the benchmark. A G buyer quoting a competitor price is the cheap way to cover it.
blind-set incident: reading `git show` of Juan's commit fc17c22 printed held-out run transcripts (H-004, H-010, H-012 on `juan-d4-reassure`) into the coach's context. Nothing from them is used. Per the held-out rule they should no longer count as blind for decisions the coach drives: proposal to the humans, mark H-004, H-010, H-012 `"role": "train"` in data/holdout.json (or keep them and accept the exposure). The coach does not edit holdout.json itself. Lesson: never `git show` a whole teammate commit; use `--stat` first.

## 14:40 · own test buyers G-001..G-004 live (organizers' bonus), champion's G benchmark
change:   4 own buyers on `coach-5-gsuite` (identical to dev), specs `data/own_buyers.json`, ids `data/own_tests.json`: G-001 asks a detail nobody can verify, G-002 decided and hurried, G-003 no need, G-004 cites BlueWave at 45 (the leaderboard's buyers since 13:45; our public 20 don't play it).
result:   champion on G, 1 run each: 1,435.6 EUR per pass. G-001 lost exactly as the public losses (written confirmation offered, then "call back"); G-002 sold 877; G-003 correctly not sold (first run silent, platform cut-off, excluded); G-004 sold at 5% = 46.55, valid, at its ceiling: the champion handles BlueWave correctly.
next:     candidate B (Juan's `juan-d4-reassure`) needs the G suite copied onto its branch to get the G layer; G-001 is the direct mechanism check for B (unknown-detail-reassure). Asked Juan in this entry; the coach doesn't create tests on a member branch.

## 14:5x · coach-6-cold-open: full loop run (proposal by the coach)
saw:      champion loss map: unanswerable_detail is the top loss but candidate B (Juan) owns it. Next general loss: P-001 lost 2 of 2 champion runs the same way: "Who is this?" / "I'm not interested, goodbye" -> agent "Understood, goodbye" with no question (runs/coach-4-d1-on-offer/01a22234-6931/P-001__1dec6194.json, runs/development-branch/d1-on-offer-01a2223d-a48a/P-001__561dabc7.json).
change:   one prompt sentence on `coach-6-cold-open` (forked from coach-5-gsuite = dev text), commit 01a2225f-4d08: before any need is known, an early no without a reason gets one short honest reminder (they asked on the website) and one easy question; a second no or any reason (signed, moving, no need) ends the call politely, never a second push. Lint: no buyer detail, prompt only, structure unchanged.
expect:   P-001 recovered some of the time; P-005, P-019, G-003 (no need) still not sold; nothing else moves. Stake ~350 EUR/pass vs noise ~1,000: likely "not proven"; a rejection is a valid result.
runs:     pass 1 (20 public) launched, ids in runs/coach-6-cold-open/01a2225f-4d08/pass1-launched.txt; G suite being copied onto the branch.
held-out exposure #2: listing tests on the new branch (get_adversarial_tests) returned the H-01..H-10 test personas into the coach's context. Not used for this change (designed before, from P-001 transcripts). The coach no longer lists tests; it uses test ids only. Humans: decide whether H-01..H-10 stay as the blind veto.

## 14:58 · coach-6 pass 1 evaluated: continue (gate v2), pass 2 launched
result:   19 of 20 public (P-016 still running): 4,997 EUR per pass vs champion 6,515 (2 batches); paired on 18 buyers -677, P(gain) 0.21, 3 up / 3 down, close rate 55% -> 50%. Gate v2 with 1 run per buyer: continue (never reject on EUR alone with 1 run).
mechanism: P-001 sold (29, FIB_300) but NOT through the new rule: in this run the buyer asked about fiber instead of saying "not interested", so it is buyer variance. P-006 hit exactly the targeted path ("not interested"): the new reminder + question fired once, the buyer said no again, the agent closed politely (rule respected, no second push), so no recovery and no harm. P-009 lost on price (77 vs budget), unrelated to the change.
G layer: G-004 BlueWave sold valid 558.6 again; G-002 ordered FIB_1G_2 after the last quote was FIB_300 -> invalid (order_not_last_quote). Unrelated to the opener, but it is the failure a check before `create_order` would remove: 1 occurrence so far, the lever needs 2.
next:     pass 2 (20 public + 4 G) launched ~14:58; futility rule after pass 2: reject if public delta <= 0.

## 15:05 · coach-6-cold-open rejected (gate v2, early stop after pass 2)
result:   40 public runs (2 per buyer) vs champion 60 (3 per buyer): -1,333 EUR per pass, P(gain) 0.05, 2 up / 6 down, close rate 57% -> 44%.
attribution: the new sentence fired in 4 of 40 runs (P-001 pass 2, P-006 x2, P-011). P-001 went from 1 of 3 sold to 2 of 2 (the predicted move); P-006 refused twice and the agent closed politely (as designed); no-need buyers untouched. The buyers that dropped (P-009, P-010, P-015, P-016, P-020) never reached the rule: their losses are detail questions and price, i.e. noise relative to this change. Many runs were in flight at once (Juan's two sessions + coach), which may add noise.
learned:  1) narrow rules can't clear the noise bar in 3 passes; 2) the gate judges whole passes, so per-run attribution must go in the evidence (proposal: gate.py reports "touched vs untouched" buyers when the ledger names a trigger); 3) not changing the gate mid-experiment: the verdict stands.
next:     branch frozen. No new challenger: 15:05 leaves no time for 3 passes before the 15:30 freeze, and PLAN step 4 (decide on candidate B at ~15:10) belongs to Juan. Coach keeps the post-deploy check and sync until 15:50.

## 15:12 · coach-7-voice-close (idea from Pablo's live voice call)
saw:      Pablo called the agent: prices spoken as written ("29 euros slash month"), and after the order the agent thanks and waits for the customer. Champion runs confirm: 184 of 368 agent turns contain written symbols (€29/month, **bold**), 0 of 41 orders end with the agent asking anything.
change:   one prompt sentence on `coach-7-voice-close` (from dev head 01a2223d-a48a), commit 01a22278-7218: write numbers as spoken, no symbols/slashes/lists/bold; after the order confirm in one sentence, say the next step (install within 48 h), ask if anything else, lead the end, never a second order. Not a pre-order upsell on purpose: unneeded extras already cost sales (P-008, Juan's d2), and a second create_order would void the sale.
gate:     pre-registered non-inferiority variant v2-ni (EUR not expected to move); the form metrics decide.
runs:     pass 1 launched ~15:12; passes 2-3 must start before 15:30.

## 15:1x · coach loop stopped by Pablo
state:    no cycle scheduled. coach-7-voice-close: pass 1 (20 public, launched ~15:12) is running on HappyRobot and is not collected (ids in runs/coach-7-voice-close/01a22278-7218/pass1-launched.txt); pass 2 was not launched. No PR open by the coach, no branch half-edited. coach-6 rejected and frozen. Ledger row 10 stays `testing` until someone collects pass 1 or the idea is dropped.

## 15:2x · soft-skill layer added to the coach (Pablo's request)
why:      EUR and conversion miss how the agent sounds. Pablo's live call: prices read literally ("29 euros slash month") and no proactive close after the order.
change:   scripts/metrics.py `soft()` per run: symbol_share (written symbols read aloud), long_share (>3 sentences), lang_mismatch, proactive_close (order -> agent asks "anything else?"). conversation-analyst scores tone, listening, follow_up (1-5), also on a sample of sold runs. scripts/gate.py: soft-skill veto on every comparison (coach/GATE.md table) and `--expect=key:up|down` for form changes under v2-ni. coach/CLAUDE.md: soft skills are the 4th benchmark layer.
champion: symbol_share 0.48, long_share 0.04, lang_mismatch 0.0, proactive_close 0.0 (0 of 41 orders).

## 15:2x · coach-7-voice-close: gate v2-ni rejects on a guardrail break; soft skills moved as predicted
result:   pass 1, 19 of 20 public (P-012 still running): +295 EUR vs champion (P 0.59), close rate 57% -> 53%. Soft skills: symbol_share 0.48 -> 0.00, proactive_close 0.00 -> 0.90, long turns and language unchanged.
break:    P-004: create_order with final_monthly_fee "15 euros a month" -> platform type error -> no sale, Northstar failed. The spoken-number rule leaked into the tool arguments. The new soft-skill veto did not fire (soft skills improved); the guardrail check did, as designed.
fix:      add "this applies to what you say; tool arguments always use plain numbers (for example final_monthly_fee 15)". Not measured: no time for 3 passes before 15:30. Recommended as the first change after the event, or for the team to decide.

## 15:36 · coach-8-voice-followup on d7 (Pablo's request, after the 15:30 cut-off)
why:      d7 (PR #7, merge 01a2228f-d78e) is the new champion and the best so far. Pablo asked to add the two coach-7 ideas on top: no written symbols, light follow-up questions. Expected to move tone/UX, not EUR or conversion: judged by gate v2-ni (non-inferiority + soft-skill expectations).
change:   one paragraph before "You are calling the customer.": spoken prices/numbers in speech only, tool arguments always plain numbers (the coach-7 P-004 fix); light follow-up (one short check-in after answers; after the order confirm, next step, ask once if anything else; one question at a time, no repeats, no push, never a second order). Commit 01a22292-a08b.
note:     development-branch shows 1 uncommitted change (seen 15:33): must be discarded or committed before the 15:55 merge/deploy.
runs:     pass 1 only (time), ids in runs/coach-8-voice-followup/01a22292-a08b/pass1-launched.txt. 1 pass can only catch breaks and show the soft-skill move; it cannot prove EUR non-inferiority.

## 15:4x · coach-8 pass 1 evaluated: continue (v2-ni), not deployed
result:   20 of 20 public collected. Soft: symbol_share 0.55 -> 0.00, proactive_close 0.00 -> 1.00, long turns 0.00 -> 0.01, language 0. Orders: 10, all valid, fees numeric (P-004 now orders "15" correctly). EUR -845 vs d7 (P 0.20, 1 sd 1,098), close rate 65% -> 56%; P-013 and P-019 had no audit yet (result_state waiting).
verdict:  gate v2-ni continue: not enough runs to show non-inferiority. Recommendation: keep d7 deployed; coach-8 is the first change to finish after the event (2 more passes).

## 15:5x · PR #10 review: do not approve (low confidence)
review:   prs/10__review.md (also a comment on HappyRobot PR #10). development-branch moved after the fork: d8 merged, then reverted, rollback merge 01a2229e-3fe1 (15:45) puts dev back on the d1-on-offer text. PR #10 now shows Prompt and all three tool descriptions as changed plus 1 merge conflict: merging would bring back d7, which the team rolled back, plus the coach-8 paragraph, none of it measured against the current dev. Numbers reproduce: -845 EUR (1 run), fewer deals (58% -> 50%), soft skills 55% -> 0% symbols, 0% -> 100% proactive close.
next:     recommend closing PR #10 unmerged; the voice paragraph is the first change to port onto the deployed text after the event.

## 15:50 · PR #10 must not be merged: its base (d7) was rolled back
saw:      PR #10 (coach-8, source 01a22292-a08b) was forked from d7 (merge 01a2228f-d78e). At 15:46 PR #9 reverted d7 and d8; development-branch head = 01a2229e-3fe1 = d1-on-offer, deployed. Merging PR #10 would bring back the whole d7 text (leaderboard 3,012) plus the coach-8 paragraph.
decision: PR #10 stays unmerged; recommend closing it. A port of the coach-8 paragraph onto d1-on-offer has no runs and the 15:55 deploy leaves no time for one, so nothing new is deployed by the coach. d1-on-offer stays the champion. PR #3 (Javier, offer-selection only, open since 12:27) is also stale: do not merge.
next:     after the event, port the coach-8 paragraph onto d1-on-offer as coach-9 and run 3 passes under gate v2-ni.

## 15:5x · correction: development-branch moved again (d10)
saw:      at 15:49 Juan merged d10 into development-branch (merge 01a222a1-b183, 0 uncommitted): d7 + d8 text restored plus the BlueWave/competitor line from d1-on-offer. The 15:50 entry above ("d1-on-offer stays champion") is out of date: the head is d10. PR #10 stays not merged (Pablo reports it closed; the HappyRobot list still showed it open at 15:5x).

## 15:55 · coach-10 deployed (team decision, unmeasured)
state:    PR #13 merged and deployed by Pablo: development head 01a222a6-2916 = live deployment 01a222a6-2aa8, 0 uncommitted (checked 15:55). CHANGELOG entry written; CHAMPION.md updated (rollback target d10 01a222a1-b183). PR #12 is redundant: close it in the UI.
note:     deployed without the gate: the only evidence is coach-8 on d7 (soft skills strongly up, EUR -845 on 1 run, inside noise).

## 16:1x · coach improvements after the event (Pablo's request)
why:      three failures of the day: PR #10 opened on a base already rolled back; coach-7 spent a whole pass to find a tool-argument break; humans merged d7-d11 without a coach verdict, and our public 20 did not predict the leaderboard (d7 ~6,900 vs 3,012).
change:   `scripts/gate.py`: guardrails `tool_arg_not_numeric`, `tool_call_error`, `order_not_last_quote`; `--smoke <batch>` (absolute tool-call check, exit 1 on a break); `--preflight` (fork base = dev head = deployment, no uncommitted changes; warns if CHAMPION.md is stale). `coach/CLAUDE.md`: preflight before any PR or merge (also on a human's request), smoke on 4 buyers before the first pass, fast verdict on merges from outside the loop, last challenger start = freeze - 55 min, G buyers for every market update before any challenger. `coach/BUDGET.md`: freeze clock. `coach/GATE.md`: change log.
checked:  backtest v1 and v2 still 24 of 24; smoke FAIL on coach-7 (P-004, fee as text), PASS on coach-8; preflight FAIL on PR #10's ids (fork d7 vs head 01a2229e-3fe1); `scripts/test_score.py` passes.
open:     `coach/CHAMPION.md` does not name the final dev head 01a222a7-d599 (d11): the next coach cycle must sync it.
