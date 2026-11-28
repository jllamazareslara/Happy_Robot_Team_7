# Journal · Javier Cruz

HappyRobot branch: `javier-facts` (id `01a221af-da0e-76d0-81aa-446c747f02e7`), forked from `development-branch` at 11:25. Topic: baseline Pattern 1, questions the agent can't answer (commitment, fixed price, taxes, TV channels; ~4156 EUR lost).

Append one entry per hypothesis or finding, newest at the bottom. `/watch` adds its own entries.

## Entry template
```
## HH:MM · <short title>
saw:      what the runs showed (run files, EUR)
change:   which lever (prompt section, tool description, initial message) and what, in one line
expect:   which buyers should move, and by how much
result:   filled in after the runs (EUR before -> after, runs per buyer)
next:     keep, rework or drop, and why
```

## 11:50 · Branch change: working on HappyRobot `javier` + GitHub `javier`
HappyRobot branch `javier` (id `01a221b9-a592-7f31-83ce-c39ceb87cb9f`), forked from `development-branch` head `01a21e9c-5b81`. Replaces `javier-facts` (left unused). Repo notes go to GitHub branch `javier`. `scripts/sync.sh` now pushes to the current branch, so nothing from here lands on `main` by accident. Plan: `docs/plans/2026-11-28-javier-plan.md`.
Held-out set: 10 own buyers H-01..H-10 created on `javier` (`team/javier/held_out_buyers.md`, ground truth `team/javier/heldout.json`, estimated ceiling 5,989 EUR). Score with `python3 scripts/score.py runs/javier/<c> --buyers team/javier/heldout.json`. Baseline: held-out ×2 started 11:42 on the untouched agent.

## 11:55 · C1 company facts + "when you don't know"
saw:      baseline Pattern 1: 6 buyers (P-001, 002, 010, 013, 016, 020) lost after asking about commitment, fixed price, extra fees/taxes or TV channels. Agent said "I can't confirm" and never asked for the decision. 4,156 EUR at stake (diagnostics/development-branch/01a21ea0-6f9a.md).
change:   prompt: new section "Nimbus facts" (company_docs only: no commitment on base plans, 12 months only with a discount, discount lasts 12 months then list price, no other fees, free portability, 48 h install, TV_PACK = sports and movies) + "When you don't know": say so, offer written confirmation, give what you do know, ask whether they want to go ahead. Nothing else changed.
expect:   P-001, P-010, P-016, P-020 move from 0 to a sale (~+2,100 EUR per pass); P-002/P-013 maybe. No public buyer that sold before stops selling. Held-out H-10 (asks "is the price final") should hold or improve.
result:   (after 2 runs per buyer)
next:
