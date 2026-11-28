# CHANGELOG · Team 07

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).

## v2 · HH:MM · deployed | rolled back
made by:  coach | hand
evidence: what you saw, and in which runs
change:   exactly what changed (prompt section, tool description, initial message)
result:   public set before -> after, over N runs · regressions, if any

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
