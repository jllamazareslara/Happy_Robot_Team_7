# The story of the day · Team 07

_Kept by the repo steward for the final presentation._

## Three-minute demo script (draft, 12:22)
1. (0:00-0:30) The problem: a sales agent, Pablo, sells fibre plans to buyers it has never met. Baseline earns 4,886 EUR per pass of a ~11,776 ceiling (8 of 20 valid sales).
2. (0:30-1:15) The loop: three members each take one failure pattern; the coach collects every branch's runs, scores them with our scorer and only trusts gains above the noise (~1,000 EUR per pass, measured by two identical baseline passes: 4,886 vs 4,397).
3. (1:15-2:00) What it found: the agent can't answer company questions (4,156 EUR/pass lost), hands buyers the exit after an unknown, and once ordered without a quote (P-018, fixed: +504 in 2 of 2 runs). Show honesty: v1 moved the total only +24 EUR, and the loop said "not confirmable" instead of claiming a win.
4. (2:00-2:40) Live call with Pablo: [to fill in once a version beats the noise; not measured yet].
5. (2:40-3:00) What the coach learned without being told: parallel runs trigger platform audit failures; branches can inherit stray edits; held-out buyers (H-001..H-010) expose over-fitting to the 20 public ones.

## EUR per pass over time (20 public buyers, our scorer)
| Time | Agent version | EUR per pass | Valid sales | Runs per buyer | What changed |
|---|---|---|---|---|---|
| 10:25 | baseline (`development-branch`) | 4,886.2 | 8 of 20 buyers | 1 | nothing: the starting agent |
| 11:28 | baseline repeat (`juan-discovery`, same text) | 4,397.0 | not read | 1 | nothing: noise measurement |
| ~11:50 | pablo-pricing v1 (snapshot 01a221c1-5ec0, possibly gpt-6-luna) | 4,910.0 | 13 of 20 buyers with at least one | 2 | pricing ladder, quote before order, explicit close. +23.8: noise. 7 of 40 runs `audit_failed` |
| 12:10 | held-out H tests: baseline vs v1 (8 tests) | 1,314 vs 2,553 (ceiling ~5,075) | not read | 2 per test | same agents on new buyers; 2 runs per test, not yet judged against noise |
| 12:2x | pablo-pricing-v1 clean rerun, pablo-close v2, coach-1-facts | not measured | | in flight | |

## Timeline
- **10:25** · 20 baseline runs on the starting agent.
- **11:00** · Facts, principles and research filed in `docs/`.
- **11:45** · Team workflow, scorer and diagnosis agents set up (`WORKFLOW.md`).
- **11:28-12:05** · Juan reran the baseline untouched: 4,397 vs 4,886 EUR. 7 of 20 buyers flipped. Accept threshold set at ~1,000-1,200 EUR per pass, 3 runs per buyer.
- **11:44-11:52** · Pablo committed v1 (pricing ladder, quote-before-order, explicit close; 3 nodes changed) and launched 40 runs.
- **11:58** · The run snapshot showed an uncommitted model change (`gpt-6-luna`) nobody made on purpose; v1 runs are labelled "possibly gpt-6-luna".
- **12:00-12:04** · v1 result: +23.8 EUR, inside noise. Mechanics held (P-018 fixed, discounts disclosed) but 7 runs failed platform grading and hid 1.3-2.1k EUR. Verdict: run more, don't merge. 8 held-out buyers added so the 20 public ones aren't the only judge.
- **12:12** · Pablo forked a clean branch `pablo-pricing-v1` to shed the model edit; rerun 3x per buyer one pass at a time.
- **12:16-12:18** · Pablo's v2 on `pablo-close`: no exit offer after unknowns, "confirm X" is not a yes, no discount if the list price fits.
- **12:15-12:20** · Coach started `coach-1-facts` (company facts + never invent unknowns), pass 1 of 3. Coach insight: run one pass at a time.
- **Rolled back / merged so far:** nothing. No pull request open.
