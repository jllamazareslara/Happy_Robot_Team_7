# Champion · what is deployed and its benchmark

_Synced with HappyRobot 15:55 (coach, Pablo's session): development head 01a222a6-2916 = live deployment 01a222a6-2aa8. Earlier sync 14:24 (coach, Pablo's session): development head 01a2223d-a48a = live deployment 01a2223d-cde9 (100% traffic), 0 uncommitted changes._

_Written by the coach (stage 1 after collecting, step 1 after a merge). Stage 3 compares every challenger against the block at the top. The block below it is the rollback target._

_Final sync after the 16:00 freeze (from `CHANGELOG.md` and `team/juan/journal.md` 15:56; the org was read-only, so this block was not re-read from HappyRobot)._

## Frozen at 16:00: d11 on coach-10 on d10
- `development-branch` merge 01a222a7-d599 (PR #15), deployment 01a222a7-f41b at 15:56, dev head = deployment, 0 uncommitted changes. Text = d7 + d8's fixes + BlueWave line (d10) + the voice and follow-up paragraph (coach-10) + two sentences on missing details and "yes plus a question" (d11).
- Benchmark: none. No run of this exact text exists. Closest measured text: d7 (`runs/juan-d7-d1d2-facts/d7-01a22275-695a`, 6,918 over 3 passes; `runs/development-branch/d7-01a2228f-d78e`, 7,141 on 1 pass); organizers' leaderboard for d7: 3,012.
- Last text with a full benchmark: d1-on-offer, merge 01a2229e-3fe1 (= text of 01a2223d-a48a), 6,519 over 3 passes, 6,441 pooled over 4 runs per buyer.

## Previous: coach-10 voice paragraph on d10
- `development-branch` merge 01a222a6-2916 (PR #13), deployment 01a222a6-2aa8 at 15:54, 100% traffic, 0 uncommitted changes (checked 15:55). Text = d10 (d7 + d8 fixes + BlueWave line) + the coach-8 voice/follow-up paragraph.
- Benchmark: none (deployed unmeasured at the deadline). Evidence of the paragraph only on d7 (`runs/coach-8-voice-followup/01a22292-a08b`).

## Previous (rollback target): d10
- Merge 01a222a1-b183 (Juan, 15:49): d7 + d8 text restored plus the BlueWave line. Benchmark for d7: `runs/juan-d7-d1d2-facts/d7-01a22275-695a`.

## Older: d1-on-offer (coach-4 candidate A) on hotfix-10pct
- `development-branch` merge commit 01a2223d-a48a, deployment 01a2223d-cde9 (14:00), PR #6, merged and deployed by Juan before any run of this exact text. Agent text = offer-selection + 10% cap + three Phase 1 edits (language lock, skip questions for decided or hurried customers, nearest plan as cover).
- Benchmark batches (identical agent text): `runs/coach-4-d1-on-offer/01a22234-6931` (14:02 pass, same text as the deployed commit, launched by Juan on the coach-4 branch): **6,207 EUR per pass, 1 run per buyer, close rate 50%**. A pass on `development-branch` itself launched 14:21 (collect next cycle). G benchmark (own buyers, identical text on `coach-5-gsuite`, `runs/coach-5-gsuite/01a22251-4f2b/own`, 1 run each): 1,435.6 EUR per pass; G-001 unverifiable detail: no sale (agent offered written confirmation, then 'call back'); G-002 decided/hurried: sold 877; G-003 no need: correctly not sold; G-004 BlueWave 45: sold 558.6 at 5% (valid, at best_eur).
- Also `runs/development-branch/d1-on-offer-01a2223d-a48a` (Juan's confirmation pass 1, 6,569); passes 2-3 run by Juan's measure session, the coach does not duplicate them. Gate v2 (both batches vs hotfix pass): +1,059, P(gain) 0.81, close rate 50% -> 56%, verdict continue (not proven, not worse).
- vs previous champion hotfix-10pct (`runs/development-branch/01a2222e-fe3d`, 5,329, 1 run per buyer, close rate 45%): **+878**, 3 buyers up, 2 down, inside the ~945 noise of 2 runs; not below, so no rollback. Held-out: none.

## Previous (rollback target): hotfix-10pct on offer-selection
- `development-branch` merge commit 01a2222e-fe13, deployment 01a2222f-1224 (13:47 to 14:00). Benchmark: coach pass 1, launched 13:49, runs started 12:45Z-13:00Z in `runs/development-branch/` (being collected 14:08; this is the A side to judge A against).
- Offer-selection alone measured 6,671 over 2 runs per buyer (`runs/javier/offer-selection-01a221ed-661a`).
- Rollback = redeploy 01a2222e-fe13 (a revert PR restoring that text; revert PRs to the previous champion are pre-approved).
