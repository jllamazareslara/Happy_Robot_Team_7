# The story of the day · Team 07

_Kept by the repo steward for the final presentation. Last update 13:25._

## Three-minute demo script (draft, 13:25)
1. (0:00-0:30) The problem: a sales agent, Pablo, sells fibre plans to buyers it has never met. Baseline earns 4,886 EUR per pass on the first pass and 5,796 averaged over two passes, of a ~11,776 ceiling.
2. (0:30-1:15) The loop: three members each take one failure pattern; the coach collects every branch's runs, scores them with our scorer and trusts gains only above the noise (~1,000 EUR per pass, measured by two identical baseline passes: 4,886 vs 4,397).
3. (1:15-2:00) What it found and did: the first v1 test said +24 EUR (noise) and the loop refused to call it a win; it found a stray model change and 7 platform failures hiding the result, forked a clean branch and reran 3 per buyer: 6,367 EUR per pass, 30 of 30 orders valid; first read +1,481, but when the coach re-measured the baseline with a second pass the gain shrank to +571 against a noise threshold of 553. Tell it as the coach correcting itself. That change (quote before order, smallest discount step with reason) was merged and deployed at 12:51. Show honesty: the reviewer gave MEDIUM confidence, because the baseline has 1 run per buyer and the held-out check is not done; a rollback path is written.
4. (2:00-2:40) Live call with Pablo: [to fill in; `development-branch` now runs v1, not measured live yet].
5. (2:40-3:00) What the coach learned without being told: a scripted "I can't confirm" fallback made the agent stop looking things up and repeat the same close (-2,597 EUR, rolled back); facts alone do not sell (+148, rejected); parallel runs trigger platform audit failures; branches inherit stray edits; held-out buyers need validation too.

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
- **Open at 12:53 (still open at 13:25 unless noted):** held-out check on the deployed branch, 3-run baseline, v2-negotiation score, Javier and Juan have no agent change yet.
- **Open at 13:25:** passes 2 and 3 of d1 and coach-3, confirmation passes of v1 as the A side, `pablo-v2` first runs, CHANGELOG correction for v1's gain, Javier's lane (no journal entry), live-call slot of the demo.
