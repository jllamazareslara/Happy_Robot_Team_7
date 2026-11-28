# Retro · why we finished where we did

Written after the 16:00 freeze from the journals, the ledger and the runs in this repo. Every claim names its source. Numbers are EUR per pass on the 20 public buyers by our scorer unless stated.

## What happened, in one paragraph

By 12:51 we had one real gain: v1 (quote before every order, smallest discount step, ask for the decision) took the starting agent from 5,796 to 6,814. From then until 15:30 we tried more than a dozen further changes and none cleared the noise. At 15:30 we deployed d7, a change of base that our tests put at 6,918 (+398, below our own threshold); the organizers' leaderboard scored it at 3,012. We rolled back at 15:46, then redeployed d7 with three further unmeasured layers in the last ten minutes. The frozen agent has no run of ours.

## The six causes, in order of weight

### 1. Our tests stopped representing the scored buyers at 13:45, and we kept deciding on them
At 13:45 the organizers cut the discount cap to 10%, lowered one price and added a competitor, BlueWave. The leaderboard's buyers mention BlueWave from that round; our 20 public tests stayed the morning buyers (`team/juan/journal.md` 14:21). We added four own buyers at 14:40, one of them citing BlueWave (`data/own_buyers.json`), and no challenger was judged on more than that one.

The cost showed at 15:32. d7 measured 6,918 over three passes, 7,141 on the post-deploy pass, 3,347 vs 2,174 on the blind control, and our BlueWave buyer bought 2 of 2. The leaderboard gave it 3,012 with 7 orders. Reading the organizers' scorer runs (`team/juan/journal.md` 15:52): 6 of 10 winnable losses were "I can't confirm X" followed by the same closing question, 2 were a BlueWave objection answered with "I can't verify BlueWave's offer", and 2 orders were invalid because the buyer said yes with a question attached.

Those scorer runs were readable all afternoon, on the `zz-scorer-public-…` branches. We first opened them at 15:44.

### 2. We never calibrated our scorer against the leaderboard
`scripts/score.py` is our reading of the README rules. Pablo wrote "compare score.py with the leaderboard when a deployment exists" as a next step in the morning (`team/pablo/journal.md`), and it was not done. Every decision of the day rests on a number whose relation to the real score we did not know. The first comparison we made was the 3,012.

### 3. The noise was larger than every gain we were chasing
The same text swings about 900 EUR between passes, and 7 of 20 buyers flip between sale and no sale (`insights/LEARNINGS.md` rules 8, 17, 25). With 3 runs per buyer on each side, the threshold is about 720. After v1, the gains on offer were +100 to +550.

| Change | First pass | After all passes | Source |
|---|---|---|---|
| d1 | 7,396 | 7,096 (3 passes), +550, below threshold | `team/juan/journal.md` 13:46 |
| coach-3 | 8,024 | 6,418 (2 passes), -396 | `coach/LEDGER.md` row 6 |
| d7 | 8,595 | 6,918 (3 passes), +398; pass 3 alone 4,657 | `team/juan/journal.md` 15:28 |

A budget of about 100 runs per half hour buys one comparison at this noise level. We spent it on many comparisons with one or two passes each, so most verdicts were "not proven", and "not proven" was read as permission to keep going.

### 4. We deployed before measuring, all day, and five times in the last 26 minutes
Our own rule: nothing reaches `development-branch` without a measured pull request and a reviewer's report (`CLAUDE.md`). What we did:

| Deploy | What was missing |
|---|---|
| v1, 12:51 | Merged before the reviewer finished; its +1,481 became +1,018 when the baseline got a second pass |
| offer-selection, 13:28 | No coach PR, no review; +304 inside noise |
| hotfix, 13:47 | Merged before its smoke runs (justified: every minute on the old text risked a policy break) |
| d1-on-offer, 14:00 | No run of that exact text before the deploy |
| d7, 15:30 | +398 against a 720 threshold; decided on the control buyers |
| d8, 15:40 | One pass of 19 buyers |
| d10, 15:50 | No runs; against the session's recommendation to stay on d1-on-offer |
| coach-10, 15:54 | No runs on that text; skipped the coach's own gate |
| d11, 15:56 | No runs; one minute past the team's 15:55 limit |

The steward flagged the habit at 14:25 (`insights/LEARNINGS.md` rule 24: "no loss caused so far"). The loss came an hour later. The plan written at 13:45 (`coach/PLAN.md`) said to decide at 15:10 and start nothing new after 15:30; d8, d10, coach-10 and d11 all started after it.

### 5. We attacked the biggest loss seven times with the same kind of fix
The largest loss on every version is the buyer who asks for a detail nobody holds: a TV channel list, an upload speed, a tax breakdown (about 3,600 per pass on the deployed text, `metrics/development-branch/d1-on-offer-01a2223d-a48a/summary.md`). The fix we kept writing was company facts plus a scripted answer for unknowns:

| Attempt | Result |
|---|---|
| C1 (Javier, 12:16) | -183, rolled back |
| pablo-close (12:42) | -2,597: the fallback became the default answer |
| coach-1-facts (12:43) | +148, rejected |
| coach-3-facts-on-v1 (13:30) | -396, rejected |
| d4 (Juan, 14:37) | -188 over 2 passes |
| pablo-v3-answer (15:10) | no effect on the 7 buyers tested |
| d9 (15:23) | -944 over 2 passes, rejected |

The ledger blocks a rejected mechanism for the coach (`coach/LEDGER.md`). It did not bind the members, and three of us rebuilt the same idea on different bases. P-002 and P-013 sold 0 in every version of the day. What we did not try: a different kind of answer (say what the pack does include and let the no-commitment fact do the work without announcing a gap), or accepting that these buyers are not winnable with the data in the org and spending the runs elsewhere.

### 6. Too many sessions, two bases, one shared run limit
- **Parallel sessions.** By 15:00 each of the three members had more than one Claude session launching passes. The platform lists 25 runs per test across all branches and grades fail when many runs are in flight; at 15:07 there were 31 in flight against our cap of 20 (`insights/LEARNINGS.md` rule 34), and at 15:39 four runs of one pass ended `inconclusive` with 40+ in flight.
- **Two bases.** The deployed text descended from Javier's offer-selection; Juan's line (d1, d5, d6, d7) descended from Pablo's v1. Four experiments (d5, d6, d1-rules, d7) asked whether to switch base, a question worth one clean comparison.
- **Duplicated work.** d4, pablo-v3-answer and d9 are the same section; d5, d6 and d1-rules differ by two lines.
- **A late coach.** The three-stage loop with a gate, ledger and rollback was built between 13:51 and 14:40 (`team/pablo/journal.md`). It was stopped by a human twice, and of nine deploys two were coach-made (d1-on-offer, coach-10). The automatic post-deploy check ran on d7 and said keep (7,141), because it measures on the same unrepresentative buyers as everything else. The rollback at 15:46 was a human reading the leaderboard.

## What worked

- **v1.** Quote before order and the smallest discount step: 30 of 30 orders valid, +1,018, confirmed on a second measurement.
- **Honest numbers.** v1's first claim (+1,481) was corrected in the CHANGELOG to +1,018 once the baseline had two passes; three first-pass "wins" of about +2,000 were retracted on repetition.
- **The gate.** `scripts/gate.py` reproduces 24 of 24 known verdicts in backtest, stopped coach-6 after two passes, and caught a form change (coach-7) that broke a tool argument while EUR looked fine.
- **Blind held-out buyers.** Kept as totals only all day; three exposures of their specs were logged when they happened (`team/juan/journal.md` 15:12, `team/pablo/journal.md` 14:59).
- **Negative results kept.** Every rejected change has its runs, its ledger row and a line in `insights/LEARNINGS.md`.
- **The 13:45 hotfix.** Two minutes from the market change to a compliant deploy, with the scorer made time-aware so later numbers stayed comparable.

## What we would do differently

1. **Calibrate first.** On the first deploy, score the organizers' own runs with `score.py` and reconcile the two numbers before trusting ours.
2. **When the market changes, change the tests before the agent.** At least two own buyers per new condition, and the deployed text re-measured on them, before any challenger. This is now a rule in `coach/CLAUDE.md` ("Market update first").
3. **Read the scored conversations every round.** They were the only sample of the buyers that count.
4. **One base, one challenger, one launcher.** A single session owns the run budget; members write hypotheses, the coach runs them in turn.
5. **Fewer ideas, more passes.** With this noise, three passes on each side is the minimum; five for a change of base.
6. **A freeze clock the humans also obey.** Last challenger starts 55 minutes before the deadline; after that only a rollback to a measured text. Added to `coach/BUDGET.md` and `scripts/gate.py --preflight` after the event.
7. **A rejected mechanism is rejected for everyone**, until someone brings evidence that something changed.

## Where the rest is

- Hour by hour: [STORY.md](STORY.md). Every change: [CHANGELOG.md](CHANGELOG.md). Every experiment: [coach/LEDGER.md](coach/LEDGER.md).
- The reading of the organizers' scorer runs: `team/juan/journal.md` 15:52.
- Coach changes made after the event from these lessons: `team/coach/journal.md` 16:1x.
