# Champion · what is deployed and its benchmark

_Written by the coach (stage 1 after collecting, step 1 after a merge). Stage 3 compares every challenger against the block at the top. The block below it is the rollback target._

## Current: hotfix-10pct on offer-selection
- `development-branch` merge commit 01a2222e-fe13, deployment 01a2222f-1224 (13:47). Agent text = offer-selection (Javier, PR #4) + 10% cap and competitor line (PR #5).
- Benchmark batches (identical agent text): **being measured**, PLAN step 1, pass 1 launched 13:52 on `development-branch`. Add each collected batch here.
- EUR per pass (public): pending · runs per buyer: 0 · noise threshold (`score.py --noise`): pending · G: pending · held-out: pending
- Metrics: `metrics/development-branch/<commit>/summary.md` when collected.
- Note: the policy changed at 13:45 (max discount 10%, FIB_600_2 at 49). `score.py` scores each run by the rules in force at its start, so batches from before 12:45Z are not comparable on discounts.

## Previous (rollback target): v1 on development-branch
- Merge commit 01a221fc-5618 (PR #1, Pablo's v1). Benchmark: `runs/development-branch/01a221fc-5621` (2 runs per buyer), 6,814 EUR per pass, close rate 50%.
- Offer-selection measured 6,671 over 2 runs per buyer on `runs/javier/offer-selection-01a221ed-661a` (-143 vs v1, inside noise).
- A rollback to v1 would need the 10% cap re-applied: restore v1's text plus the hotfix lines, never the old 15% ladder.
