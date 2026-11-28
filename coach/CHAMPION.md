# Champion · what is deployed and its benchmark

_Written by the coach (stage 1 after collecting, step 1 after a merge). Stage 3 compares every challenger against the block at the top. The block below it is the rollback target._

## Current: d1-on-offer (coach-4 candidate A) on hotfix-10pct
- `development-branch` merge commit 01a2223d-a48a, deployment 01a2223d-cde9 (14:00), PR #6, merged and deployed by Juan before any run of this exact text. Agent text = offer-selection + 10% cap + three Phase 1 edits (language lock, skip questions for decided or hurried customers, nearest plan as cover).
- Benchmark batches (identical agent text): **none yet**. A confirmation pass was launched by someone at 14:02 (17 runs in flight); add it here once collected. No G buyers exist yet (`data/own_buyers.json` missing).
- EUR per pass (public): pending · runs per buyer: 0 · noise threshold: pending · G: none · held-out: none

## Previous (rollback target): hotfix-10pct on offer-selection
- `development-branch` merge commit 01a2222e-fe13, deployment 01a2222f-1224 (13:47 to 14:00). Benchmark: coach pass 1, launched 13:49, runs started 12:45Z-13:00Z in `runs/development-branch/` (being collected 14:08; this is the A side to judge A against).
- Offer-selection alone measured 6,671 over 2 runs per buyer (`runs/javier/offer-selection-01a221ed-661a`).
- Rollback = redeploy 01a2222e-fe13 (a revert PR restoring that text; revert PRs to the previous champion are pre-approved).
