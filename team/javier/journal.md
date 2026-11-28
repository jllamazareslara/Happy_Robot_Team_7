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
result:   INTERIM 12:20 (48/60 C1 runs collected; P-003/008/011/012/013/018 have 1 run, H-05..H-10 none). Public: C1 4,992.9 vs 2-pass baseline 4,641.6 = +351 EUR/pass, 6 up / 5 down. Noise floor: two identical baseline passes differ by -489 EUR, and single buyers swing by up to 828 EUR (P-008, 009, 012, 015), so +351 is inside the noise. Targets: P-010 +252, P-016 +330 (1 of 2 runs now sells), P-001/P-020 still 0. P-017 -636 is an order before a clear yes (close issue, C2/C3). Held-out baseline is clean (0/9 runs mention portability or the 12-month term vs 26/47 in C1).
next:     collect the last 12 C1 runs, re-score, then decide. Leaning keep: the facts are correct and the target buyers move; nothing broke outside noise.

## 12:16 · C1 rolled back

All 60 C1 transcripts and 20 held-out baseline transcripts are collected. See the C1 entry in `CHANGELOG.md` for the final decision, audit bounds, and run windows. HappyRobot commit `01a221c1-2b0f` restores the baseline prompt and preserves the held-out tests.
