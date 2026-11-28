# The story of the day · Team 07

_Kept by the repo steward for the final presentation. Last update 14:25._

## Three-minute demo script (draft, 14:25)
1. (0:00-0:30) The problem: a sales agent, Pablo, sells fibre plans to buyers it has never met. The starting agent earns 4,886 EUR per pass on the first pass and 5,796 averaged over two, of a ~11,776 ceiling (`runs/development-branch/01a21ea0-6f9a/`).
2. (0:30-1:15) The loop: three members each take one failure pattern; the coach collects every branch's runs, scores them with our scorer and trusts a gain only above the noise. Show the noise honestly: the same text swings from ~4,900 to ~6,700 per pass and up to ~3,900 in the coach's backtest, so one pass proves nothing.
3. (1:15-2:00) What it found and did: v1 (quote before order, smallest discount step) claimed +1,481, shrank to +571 and then +1,018 once the baseline had two passes: tell it as the loop correcting itself. Then the day moved under us: at 13:45 the market rules changed (cap 10%, price 49, a competitor); the team hotfixed the cap in minutes and the scorer now scores each run under the rules in force at its start. Deployed so far: v1, offer-selection, the 10% hotfix, and d1-on-offer (language lock, skip questions for decided buyers, nearest plan as cover). Show the rollback path and the revert policy.
4. (2:00-2:40) Live call with Pablo: [to fill in; the agent on `development-branch` is d1-on-offer, 6,569 EUR per pass on 1 run per buyer]. Suggested call: a buyer who asks for a TV channel list or an upload speed that exists nowhere, to show the d4 behaviour if it is deployed by then (not measured at 14:25).
5. (2:40-3:00) What the coach learned without being told: a scripted "I can't confirm" made the agent stop looking things up (-2,597, rolled back); facts alone do not sell (+148, then -396 on top of v1); deploying before measuring happened four times and the first post-deploy numbers were +878 on 1 run, which the gate rule calls "inside noise, not below"; the platform lists only 25 runs per test across branches, so runs must be collected soon and by branch.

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
- **Open at 14:25:** passes 2 and 3 of the deployed text, d4 edit and its measurement, pr-reviewer report for PR #6, CHANGELOG result for d1-on-offer, PR #2 (`pablo-v2`) stale and unmeasured, Javier's lane (no result entries for v3 / v2plus), held-out reference of the deployed text, own G buyers (none), BlueWave buyers (no test plays one), live-call slot of the demo.
