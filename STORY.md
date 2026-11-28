# The story of the day · Team 07

_Kept by the repo steward for the final presentation; steward's last update 16:22. The last 40 minutes and the final rows were added after the freeze from `CHANGELOG.md` and the journals. What it adds up to: [RETRO.md](RETRO.md). The coach's own telling: [team/coach/story.md](team/coach/story.md). Live-call buyer script: [team/pablo/demo-roleplay-P-017.md](team/pablo/demo-roleplay-P-017.md)._

## Three-minute demo script (draft written at 15:22, before the last five deploys; not updated)
1. (0:00-0:30) The problem: a sales agent, Pablo, sells fibre plans to buyers it has never met. The starting agent earns 4,886 EUR per pass on the first pass and 5,796 averaged over two, of a ~11,776 ceiling (`runs/development-branch/01a21ea0-6f9a/`).
2. (0:30-1:15) The loop: three members each take one failure pattern; the coach collects every branch's runs, scores them with our scorer and trusts a gain only above the noise. Show the noise honestly: the same text swings from ~4,900 to ~6,700 per pass and up to ~3,900 in the coach's backtest, so one pass proves nothing.
3. (1:15-2:00) What it found and did: v1 (quote before order, smallest discount step) claimed +1,481, shrank to +571 and then +1,018 once the baseline had two passes: tell it as the loop correcting itself. Then the day moved under us: at 13:45 the market rules changed (cap 10%, price 49, a competitor); the team hotfixed the cap in minutes and the scorer now scores each run under the rules in force at its start. Deployed so far: v1, offer-selection, the 10% hotfix, and d1-on-offer (language lock, skip questions for decided buyers, nearest plan as cover). Show the rollback path and the revert policy.
4. (2:00-2:40) Live call with Pablo: the agent on `development-branch` is d1-on-offer (6,519 EUR per pass over 3 passes). Pablo's own call at ~15:10 found two things a score cannot see: prices read aloud as written ("29 euros slash month") and no question after the order. Call it again, ask for a TV channel list or an upload speed that exists nowhere, and show how the agent answers; say plainly what is deployed at that moment (nothing since 14:00 unless the 15:55 deploy happens).
5. (2:40-3:00) What the coach learned without being told: a scripted "I can't confirm" made the agent stop looking things up (-2,597, rolled back); facts alone do not sell (+148, then -396 on top of v1); a narrow rule (cold-open) can fix its target buyer and still lose the pass (-1,333); a voice rule moved the form metrics from 48% to 0% symbols and 0% to 90% proactive close but broke an order argument, which the guardrail check caught; any first pass that looks +2,000 better has shrunk on repetition three times (d1, coach-3, and d7 is pending); deploying before measuring happened four times; the platform lists only 25 runs per test across branches.
6. (optional, if d7 holds) Close with the one number that survived: d7's facts block, only if pass 2, pass 3 and the held-out control agree. If it does not hold, say that, and show the gate refusing it.

## EUR per pass over time (20 public buyers, our scorer)
| Time | Agent version | EUR per pass | Valid sales | Runs per buyer | What changed |
|---|---|---|---|---|---|
| 10:25 | baseline (`development-branch`) | 4,886.2 | 8 of 20 buyers | 1 | nothing: the starting agent |
| 11:28 | baseline repeat (`juan-discovery`, same text) | 4,397.0 | not read | 1 | nothing: noise measurement |
| ~11:50 | old v1 (`pablo-pricing`, snapshot 01a221c1-5ec0, possibly gpt-6-luna) | 4,910.0 | 17 of 40 runs (one file says 16) | 2 | pricing ladder, quote before order, explicit close. +23.8: noise. 7 of 40 runs `audit_failed` |
| 12:10 | held-out H tests: baseline vs old v1 (8 tests) | 1,314 vs 2,553 (ceiling ~5,075) | not read | 2 per test | same agents on new buyers; not yet re-checked on the deployed branch |
| 12:27 | clean v1 (`pablo-pricing-v1`, gpt-5.6-luna) | 6,367.2 | 30 of 60 runs, all 30 orders valid | 3 | same text as old v1, passes run one at a time, 0 `audit_failed`. +1,481 vs baseline, +1,726 vs two-baseline average. Reviewer: +161 without P-009 and P-018 |
| 12:42 | `pablo-close` v2 (v1 + "can't confirm" script) | total not read; -2,597 vs clean v1 | not read | 2 (56 of 60 runs collected) | **refuted**, -2,597 vs v1: 1 buyer up, 11 down |
| 12:5x | `coach-1-facts` (company facts section) | 5,034 | 54 of 60 runs collected | 3 | +148 vs baseline: noise, rejected alone |
| 12:51 | `development-branch` = v1 deployed (PR #1) | claimed 6,367 | | confirmation pass launched 12:52 | merged and deployed; not re-measured on the branch yet |
| 12:3x-12:47 | old baseline pass 2 (`development-branch` before PR #1) | pass 2 alone not read; mean of 2 passes 5,796.4 | not read | 2 (mean) | re-measure: v1 gain +571 vs threshold 553 (`runs/development-branch/01a21ea0-6f9a/scorecard.md`) |
| 13:16 | `juan-discovery` d1 (Phase 1 rewrite on v1), pass 1 of 3 | 7,396 | not read | 1 | +1,029 vs v1's 6,367, but 1 run vs 3: not a verdict. Held-out 3,730 of 5,213 |
| 13:16 | `coach-3-facts-on-v1` (facts + look up first), pass 1 of 3 | 8,023.6 | 12 of 20 buyers | 1 | not compared to a v1 A side yet; confirmation pass of v1 launched 13:1x |
| 13:03 | `pablo-v2` (negotiation, on clean v1) | not measured | | not run | `pablo-pricing` runs were on the wrong model and are discarded |
| 13:05 | `javier` offer-selection (two passes) | 6,670.8 | all graded | 2 | +304 vs v1's 6,367, inside the noise; deployed 13:28. On the coach's dev benchmark -143 vs v1 (6,814) (`BENCHMARK.md`) |
| 13:3x | v1 on `development-branch` (confirmation) | 6,814.0 | not read | 2 | +1,018 vs the 2-pass baseline (`runs/development-branch/01a221fc-5621`) |
| 13:3x | `coach-3-facts-on-v1`, 2 passes | 6,418.3 | not read | 2 | pass 1 alone was 8,023.6; -396 vs v1 on dev: rejected |
| 13:40 | `juan-discovery` d1 (Phase 1 rewrite on v1), 3 passes | 7,096.0 | not read | 3 | +550 vs the deployed text pooled over 5 runs (6,546); below the ~656 threshold; pass 2 alone 6,891 |
| 13:4x | `javier` integrated candidates (before offer-selection) | 5,800.3 and 5,782.3 | not read | 2 | +1,159 / +1,141 vs Javier's matched baseline (4,641.6); held-out 4,319 then 2,893; both not promoted |
| 13:49 | `development-branch` hotfix-10pct (10% cap, new rules from 13:45) | 5,329.0 | not read | 1 | first pass under the new rules; close rate 45% |
| 14:02 | `coach-4-d1-on-offer` (same text as deployed d1-on-offer) | 6,207.4 | not read | 1 | +878 vs hotfix, inside noise (~945); close rate 50%; no rollback |
| 14:01 | `juan-discovery` d2 (d1 + budget is not a yes) | 6,793.0 | not read | 1 | confounded by the rule change (old 15% text); held-out 1,554 vs 4,118; rejected as written |
| 14:19 | `development-branch` d1-on-offer pass 1 of 3 (deployed 14:00) | 6,569.0 | not read | 1 | vs offer-selection 6,671 (old rules) -102, not like for like; passes 2 and 3 pending |
| 14:44 | `development-branch` d1-on-offer, 3 passes | 6,519 | not read | 3 | confirmation of the deployed text; sd of one pass 882, threshold 720 for 3 v 3; with the coach's 6,207 pass the 4-run mean is 6,441 (`team/juan/journal.md` 14:44, 15:12) |
| 14:37 | `juan-d4-reassure` (answer from facts, true safeguard, ask once) | 5,737 | not read | 1 | vs 6,399 deployed at the time (-662); stopped at pass 1 |
| 15:18 | `juan-d5-d1d2-cap10` (d1 + d2 at the 10% cap), 3 passes | 6,466 | not read | 3 | -53 vs deployed: rejected |
| 15:18 | `juan-d6-d1-cap10` (d1 alone at the cap), 3 passes | 6,622 | not read | 3 | +103, below threshold; 2 orders without a yes (Northstar failed) |
| 15:10 | `juan-d1-rules` (d1 + 10% cap + BlueWave line), 3 passes | 6,049 | not read | 3 | -470 vs deployed: rejected |
| 15:05 | `coach-6-cold-open`, 2 passes | not read (delta only) | not read | 2 vs 3 | -1,333 vs champion, P(gain) 0.05, close rate 57% to 44%: rejected |
| 15:08 | `pablo-v3-answer`, 7 flip buyers only | not a full pass | v3 2 of 7, deployed 4 of 7 | 1 per side | no EUR effect shown; 0 `$` and 0 written-confirmation exits |
| 15:16 | `coach-7-voice-close`, pass 1 (19 of 20 buyers) | delta only | not read | 1 | +295 vs champion, P 0.59, but one `create_order` failed (spoken number in a tool argument): rejected by the guardrail check |
| 15:17 | `juan-d9-deployed-v3answer`, pass 1 | 5,833 | not read | 1 | -608 vs deployed 6,441; pass 2 partial pulls pooled to about -1,064; held-out control pass 1 3,351 vs reference 2,173.6 (mixed pass counts) |
| 15:18 | `juan-d7-d1d2-facts` (d1 + d2 + cap + facts block), pass 1 | 8,595 | not read | 1 | +2,075 vs deployed, 8 buyers up, 0 down, close rate 75%: one pass, not a verdict; pass 2 (16 runs) and control launched 15:20 |

| 15:23 | `juan-d9-deployed-v3answer`, 2 passes | 5,497 | 19 of 40 runs | 2 | -944 vs deployed 6,441, P(gain) 0.12: rejected; control 2,366 vs 2,174 |
| 15:28 | `juan-d7-d1d2-facts`, 3 passes | 6,918 | 35 of 60 runs | 3 | passes 8,595 / 7,501 / 4,657; +398 vs deployed, below the 720 threshold; control 3,347 vs 2,174 |
| 15:36 | `development-branch` = d7 (deployed 15:30), post-deploy pass | 7,141 | 11 of 20 | 1 | "keep"; the organizers' leaderboard read 3,012 for the same text at 15:32 |
| 15:39 | `juan-d8-pass3-fixes` (d7 + four lines), 19 buyers | 6,553 | 10 of 19 | 1 | deployed 15:40 on this one pass |
| 15:4x | `coach-8-voice-followup` on d7 | 6,073 | 10 of 20 | 1 | -845 vs d7 inside noise; symbols 55% to 0%, proactive close 0% to 100%; not deployed as measured |
| 15:46 | `development-branch` rolled back to d1-on-offer | 6,519 (earlier runs) | | 3 | rollback after the leaderboard reading |
| 15:50-15:56 | `development-branch` = d10, then coach-10, then d11 (frozen) | not measured | | 0 | three deploys in six minutes, no runs |
## Timeline
- **10:25** · 20 baseline runs on the starting agent.
- **11:00** · Facts, principles and research filed in `docs/`.
- **11:45** · Team workflow, scorer and diagnosis agents set up (`WORKFLOW.md`).
- **11:28-12:05** · Juan reran the baseline untouched: 4,397 vs 4,886 EUR. 7 of 20 buyers flipped. Accept threshold set at ~1,000-1,200 EUR per pass, 3 runs per buyer.
- **11:44-11:52** · Pablo committed v1 (pricing ladder, quote-before-order, explicit close; 3 nodes changed) and launched 40 runs.
- **11:58** · The run snapshot showed an uncommitted model change (`gpt-6-luna`) nobody made on purpose; old v1 runs are labelled "possibly gpt-6-luna". 8 held-out buyers added so the 20 public ones aren't the only judge.
- **12:00-12:04** · Old v1 result: +23.8 EUR, inside noise. 7 runs failed platform grading and hid 1.3-2.1k EUR. Verdict: run more, don't merge.
- **12:12** · Pablo forked the clean branch `pablo-pricing-v1` to shed the model edit; rerun 3x per buyer, one pass at a time.
- **12:15-12:20** · Coach started `coach-1-facts` (company facts + never invent unknowns). Coach insight: run one pass at a time.
- **12:16-12:20** · Pablo's `pablo-close` v2 hypothesis: no exit offer after unknowns. Held-out tests read and validated (H-008 found flawed and rewritten).
- **12:27** · Clean v1 result: 6,367 EUR/pass, +1,481 vs baseline, 30 of 30 orders valid. First change to clear the noise threshold. Pablo told the coach that queue items 3 and 4 are exactly v1.
- **12:30-12:38** · Juan added 5 held-out buyers and an anti-bias guard (held-out are blind, veto only; 8 of 13 discriminate). Pablo's other session wrote v2-negotiation (a 30% ask must get the smallest step, not the 15% max) and launched 46 runs; they are not scored yet.
- **12:42** · **Rolled back:** `pablo-close` v2, -2,597 EUR/pass vs v1. The scripted "I can't confirm X" became the default answer; the agent stopped checking the catalog and repeated the same close until the buyer left. Lesson filed in `insights/LEARNINGS.md`.
- **12:46-12:49** · Coach added a fast path: a member branch that already beats the noise gets a pull request instead of being rewritten. Coach rejected `coach-1-facts` alone (+148) and started `coach-2-quote`.
- **12:47** · PR #1 `pablo-pricing-v1` -> `development-branch` opened by team decision. `pr-reviewer`: MEDIUM confidence; the gain reproduces, but the baseline has 1 run per buyer, 1,320 of the 1,481 EUR comes from one truncated baseline run and one scorer assumption, and the held-out veto was not verified.
- **12:51** · **Merged and deployed:** PR #1 (merge commit 01a221fc-5618), before the review finished. First change in `development-branch`; `CHANGELOG.md` entry written. Confirmation pass on `development-branch` launched 12:52; baseline pass 2 also running. Rollback path written (revert the merge through a PR).
- **12:53-13:03** · Coach re-ran the old baseline: 2 passes average 5,796 (first pass alone 4,886). v1's gain became +571 vs threshold 553 (barely above noise). Same text ranged ~4,900 to ~6,700 per pass. The CHANGELOG still says +1,481.
- **12:55** · Juan committed d1 on `juan-discovery`: Phase 1 rewrite (ask needs before offering, nearest plan framed as cover, reply in the buyer's language). Pass 1 launched.
- **13:03** · Pablo found the v2-negotiation commit carried the `gpt-6-luna` model, discarded its 22 runs, retired `pablo-pricing` and rebuilt the change on clean `pablo-v2`. Coach froze merged/rejected branches.
- **13:15** · Juan found the platform returns other branches' runs for shared test ids (6 `javier-strategy-test` runs in his folder) and fixed the collector. 
- **13:16** · d1 pass 1: 7,396 EUR (1 run per buyer); coach-3 pass 1: 8,023.6 (1 run per buyer). Both unconfirmed.
- **13:05-13:28** · Javier's offer-selection (rule out options that miss a minimum, count included lines before extras, quote the cheapest that fits): 6,671 on 2 passes. Merged and deployed 13:28 by team request (PR #4).
- **13:3x** · Coach rejected `coach-3-facts-on-v1` (-396 vs v1; pass 1 alone had been 8,024). v1 re-measured on dev at 6,814, so +1,018 vs the starting agent after two baseline passes. Juan corrected the CHANGELOG entry.
- **13:42-13:46** · Juan wrote the rest-of-day plan (`coach/PLAN.md`): measure deployed, d1 on offer-selection, risk reversal, decide at ~15:10; members stop starting new ideas. d1 after 3 passes: 7,096, +550, below threshold; kept as an unproven base.
- **13:45** · **The market changed:** max discount 15% -> 10%, FIB_600_2 55 -> 49, new competitor BlueWave. Javier shipped the 10% hotfix at 13:47 (PR #5) and the scorer now applies the rules in force at each run's start.
- **13:51-14:03** · Pablo rebuilt the coach as a 3-stage loop (analyse, propose, evaluate) with metrics, ledger, champion benchmark, gate and automatic rollback. Revert policy added (14:03): a revert to the previous champion is pre-approved.
- **14:00** · Juan merged and deployed `d1-on-offer` (PR #6) before its own runs; he stopped his loop at 13:58 as the plan asks. Coach check 14:25: +878 vs hotfix on 1 run per buyer, inside noise, no rollback.
- **14:01-14:02** · d2 rejected as written: held-out 1,554 vs 4,118, one pass, confounded by the rule change.
- **14:14-14:21** · Juan forked `juan-d4-reassure` for candidate B (answer from known facts, true safeguard, ask once, no "written confirmation" exits: 3 of 10 no-sale runs, 2,317 EUR in the deployed-text pass) and launched control runs before editing. 14:21 the organizers allowed workflow changes; d4 stays prompt-only.
- **14:3x** · Coach loop stopped at Juan's request; confirmation passes of the deployed text keep running.
- **Open at 14:25 (superseded below):** passes 2 and 3 of the deployed text, d4 edit and its measurement, pr-reviewer report for PR #6, CHANGELOG result for d1-on-offer, PR #2 (`pablo-v2`) stale and unmeasured, Javier's lane (no result entries for v3 / v2plus), held-out reference of the deployed text, own G buyers (none), BlueWave buyers (no test plays one), live-call slot of the demo.
- **14:24-14:40** · Coach restarted in Pablo's session with the new 3-stage loop; own test buyers G-001..G-004 (BlueWave included) live on `coach-5-gsuite`; champion G benchmark 1,435.6.
- **14:37** · Juan stopped d4 at pass 1 (5,737 vs 6,399) and restarted from d1 and d2 ported to the 10% cap (d5).
- **14:44** · Deployed d1-on-offer confirmed over 3 passes at 6,519 (Juan). d1-rules (d1 + new rules) started.
- **14:5x-15:05** · Coach's own proposal `coach-6-cold-open`: fired in 4 of 40 runs, fixed P-001, and lost the pass (-1,333); rejected by gate v2 with an early stop.
- **14:58-15:10** · Pablo's `pablo-v3-answer` (one fixed answer for unverifiable details, euros only): mechanics worked on 7 flip buyers, no EUR effect shown.
- **15:01-15:03** · Juan: d5 loses to the missing company facts, d7 adds a facts block; at 15:02 the benchmark session decided no challenger above the deployed 6,441 and stopped d5, d6, d1-rules.
- **15:08-15:12** · Juan carried Pablo's v3 section on two lines: d8 (unlaunched) and d9 on the deployed text; decision rule for d9 written before reading any number.
- **15:10** · d1-rules rejected (-470, 3 passes). Pablo called the agent live: prices spoken as written, no question after the order.
- **15:12-15:16** · `coach-7-voice-close` from Pablo's call; Pablo stopped the coach loop ~15:1x and asked for a soft-skill layer (symbols, turn length, language, proactive close; tone, listening, follow-up rubric). coach-7 rejected on a guardrail break.
- **15:1x** · Pablo's `pablo-v4-recommend` (recommend_plan tool): first workflow-lever experiment; works, no gain visible, not deployed.
- **15:17-15:20** · d9 pass 1 -608; d5 and d6 at 3 passes (not better); d7 pass 1 8,595, the only candidate above the deployed text; Juan approved running d7 passes and controls at 15:20.
- **Open at 15:22:** d7 pass 2 and 3 and its held-out control; d9 pass 2 and control; the decision to deploy anything by 15:55; pr-reviewer report and CHANGELOG evidence for the deployed text; PR #2 stale; Javier's status; the live-call content.
- **15:22-15:23** · d9 finished 2 passes at 5,497 (-944): rejected, the deployed text stays. The "I don't have that detail on this call" line fired in 12 of 40 runs.
- **15:25-15:30** · d7 after 2 passes looked +1,529; pass 3 came in at 4,657 and the gain fell to +398, below the threshold. Juan deployed it on the control buyers' result (3,347 vs 2,174), PR #7.
- **15:32** · The organizers' leaderboard showed Team 07 at 3,012 EUR, 7 orders. Our post-deploy pass of the same text said 7,141 and "keep".
- **15:40** · d8 (four lines for d7's pass-3 failures) deployed on one pass of 19 buyers, PR #8.
- **15:44-15:46** · Scorer branch checked: its head is d7's merge, so the 3,012 is d7. **Rolled back** to d1-on-offer, PR #9. First read of the organizers' scored conversations.
- **15:48-15:50** · Juan asked to bring d7 back with d1-on-offer's BlueWave line (d10, PR #11), against the session's recommendation; deployed with no runs.
- **15:52** · Reading of the 20 scored runs of d7: 6 of 10 winnable losses on "I can't confirm X" plus the same close, 2 on BlueWave answered with "I can't verify", 2 invalid orders on "yes" plus a question.
- **15:54** · Pablo merged the voice and follow-up paragraph on d10 (coach-10, PR #13), unmeasured. Juan's d11 (PR #14) was refused by a merge conflict with it.
- **15:56** · d11 rebuilt on the new head and deployed (PR #15), one minute past the team's limit. **Frozen text: d7 + d8 + d10 + coach-10 + d11, never run as a whole.**
- **16:1x** · After the event: `gate.py` gets `--preflight`, `--smoke` and tool-call guardrails; the coach gets a freeze clock and the "market update first" rule.
