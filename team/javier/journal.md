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

## 12:20 · Integrated sales candidate

C1 alone could not clear the noise threshold and two orders lacked explicit consent. The baseline also pitches before discovery and leaves the quote discount implicit. Test one compact call flow covering discovery, plan fit, pricing, facts and closing, with explicit quote and order conditions in the tool descriptions. Expect more correctly quoted orders and fewer consent failures. Judge the entire bundle with two runs per buyer in both cohorts against the original matched baseline.

Committed on HappyRobot `javier` as `01a221de-c6f0`. The sealed diff contains the prompt and the descriptions for `get_catalog`, `price_quote` and `create_order`. Started 60 separate test runs and recorded the scenario run IDs to associate each transcript with the correct candidate.

### First measured candidate

| Cohort | Baseline EUR/pass | Candidate EUR/pass | Delta | Two-run noise | Valid sales |
|---|---:|---:|---:|---:|---:|
| Public | 4,641.60 | 5,800.30 | +1,158.70 | 1,205 | 14 → 20 |
| Held-out | 3,140.30 | 4,319.20 | +1,178.90 | ~995 | 10 → 13 |

Two runs per buyer per side. All 60 candidate runs returned a Northstar grade. One held-out baseline audit failed, so the held-out gain would be +668.40 EUR/pass if that baseline order passed. No buyer went from selling in both baseline runs to no sales. The candidate had no duplicate orders, orders without a quote, mismatched last quotes or above-policy discounts. P-003 run `55c45e50` ordered after conditional acceptance and incorrectly described a 12-month commitment for a setup waiver alone. The public gain is inside the measured noise. Keep the results as evidence and continue testing on `javier`.

The candidate transcripts are in `runs/javier/integrated-01a221de-c6f0/`, selected by the 11:21:34–11:21:44 UTC creation window on `javier`. Their recorded working commit ID was later assigned to the next prompt edit.

### Consent and setup-waiver revision

HappyRobot commit `01a221e3-51b5` requires the agent to answer unresolved questions and wait for a fresh, unconditional yes. It also clarifies that waiving only the setup charge changes neither the commitment nor the monthly fee. Re-run the full matched batch before judging this revision.

All 60 revision tests were accepted by HappyRobot between 11:26:59 and 11:27:11 UTC on `javier`.

All 60 are graded and collected in `runs/javier/integrated-01a221e3-51b5/`. Public score: 5,782.30 EUR/pass (+1,140.70 vs baseline). Held-out score: 2,893.00 EUR/pass (−247.30 vs baseline and −1,426.20 vs the first candidate). Northstar marked no run failed, but the transcript for H-01 `c72227fd` shows two distinct order calls. H-02 dropped from two baseline sales to zero, and one public setup-waiver call still stated a commitment without a monthly discount. The first integrated candidate was restored on `javier` in commit `01a221ed-647c`. Neither version qualifies for promotion.

## 12:41 · Offer selection experiment

P-008 was quoted a redundant unlimited line in one call and a downgrade below the stated speed minimum in another. P-011 heard a discounted bundle without first being offered the lower-cost catalog combination that met the stated needs. Test a compact catalog comparison and preserve every stated minimum when changing offers. Expect fewer first quotes that overshoot the requirements and fewer discounts used to make an avoidably expensive offer fit. Compare against the restored integrated candidate and the original baseline, with matched public repetitions. Keep held-out evaluation blind.

### Offer selection · result (13:05)

Two public passes, collected in `runs/javier/offer-selection-01a221ed-661a/` (40 runs, all graded; no double orders, no order without a quote, no discount above 15%). Score: **6,670.80 EUR/pass**.

| Compared with | Their EUR/pass | Delta | Two-run noise |
|---|---:|---:|---:|
| Original baseline, two passes | 4,641.60 | +2,029.20 | 1,205 |
| First integrated candidate (public) | 5,800.30 | +870.50 | 1,205 |
| Pablo's v1, deployed as v2 (3 runs per buyer) | 6,367 | +304 | ~984 |

Only the baseline gain clears the noise. Moves: P-008 0 to 438.50, P-011 0 to 222, P-020 313.50 to 610.50. P-003 stayed near 414. Held-out buyers have not been run on this version, so it is not kept yet.

Pass 1 of P-003 lost the sale: one offer added mesh, waived setup and applied 5%, then offered a callback. Pass 2 sold the €69 plan with setup waived, then told the buyer there was a 12-month commitment, which is false for a setup waiver alone.

## 13:05 · Setup waiver and plan order

saw:      P-003 pass 1 stacked mesh, a setup waiver and 5% in one offer and offered a callback; pass 2 sold at €69 but wrongly added a 12-month commitment. P-011 pass 1 offered a percent off the €42 plan before the cheaper €37 combination that fitted.
change:   prompt and `price_quote` text only. A setup waiver does not change the monthly price and adds no 12-month commitment. Quote the same monthly price with setup at zero, then ask once to set it up, with no callback offer. Name the cheaper fitting plan before any percent off. Opening message untouched.
expect:   P-003 sells at the plain monthly price with setup waived; P-011 stops discounting the dearer plan first. No double orders, no discount above 15%.
result:   pending. Run the 10 held-out buyers twice before keeping it, plus the 20 public buyers twice.
next:     keep only if public holds against 6,670.80 and held-out does not drop below the offer-selection held-out score.

## 12:35 · Candidates X and Y, held-out runs in flight
Hypothesis: X (`javier-v3`, 01a22216-38f3) = offer selection + setup-waiver sentence + cheaper plan before percent off + no mesh over budget. Y (`javier-v2plus`, 01a22219-b7ac) = Pablo's v2 + offer-selection section. Control = `javier` (01a221ed-661a).
Check: held-out H-01..H-10 x2 on each, scored with `--buyers team/javier/heldout.json`; noise threshold ~1,205 EUR/pass. Then public x2 on the survivor. Result: pending.
Note: `javier-on-v2` (01a22216-3dca) was a first attempt for Y; it lacks the held-out tests, so it is unused.

## 13:47 · Hotfix: 10% cap after the market update
saw:      13:45 update: max discount 10% (was 15), FIB_600_2 at 49 (was 55), BlueWave sells Fiber 600 + 2 lines at 45. Deployed text still offered 15%.
change:   `javier-hotfix-10pct` (01a2222c-9552): ladder 5/10 with an explicit cap, BlueWave line (ask need and price, same ladder, no claims about them), `price_quote` text 5 or 10. PR #5, merged 01a2222e-fe13, deployed 01a2222f-1224.
expect:   no discount above 10 on any call; EUR roughly flat (49 x 0.9 = 44.10 beats BlueWave's 45).
result:   pending smoke runs P-003, P-009, P-011, P-020.
next:     `javier-facts-tool`: a `get_company_facts` tool reading `company_docs`, so the agent answers instead of ending the call (biggest loss pattern).

## 12:49Z · Held-out result for X and Y
Held-out H-01..H-10 x2, scored with `--buyers team/javier/heldout.json`, in `runs/javier-v3/01a22216-38f3/`, `runs/javier-v2plus/01a22219-b7ac/` and `runs/javier/offer-selection-heldout/`.

| Branch | Held-out EUR/pass | Delta vs control | Delta vs baseline |
|---|---:|---:|---:|
| X (`javier-v3`) | 3,177.5 | -1,125.5 | +37.2 |
| Y (`javier-v2plus`) | 4,179.5 | -123.5 | +1,039.2 |
| Control (`javier`, offer selection) | 4,303.0 | n/a | +1,162.7 |
| Baseline (`baseline-heldout`) | 3,140.3 | n/a | n/a |

Y includes one order graded Northstar-failed (H-09, order placed before an explicit yes), counted as zero. Strict scoring gives the same totals. No grade-vs-transcript mismatch and no discount above 10%.
result:   no candidate beat the control by more than the noise (~1,205 EUR/pass). X was 1,125.5 below it, still inside the noise.
decision: offer selection stays deployed; X and Y are dropped.
next:     `javier-facts-tool`.

## 14:00 · Haggle test: hold the list price at the first push
saw:      586 collected public runs: 222 of 253 sales at 0% off, 14 at 5%, 14 at 10%, 3 at 15%; average discount given away 7 EUR per sale. A lost sale costs 180-828 EUR. 68 lost runs mention price, mostly P-011 (19), P-014 (11), P-003 (9): budgets that a list-price plan fits.
change:   `javier-haggle` (01a2223b-00fe), forked from `javier-hotfix-10pct` (= deployed text), commit 01a2223b-0106, prompt only, appended after "Never offer more than 10%": no discount at the first price push (say what the plan covers, check no cheaper plan fits, ask what price works); 5% on a second push or a named price below list; 10% only if 5% leaves the stated gap; never discount when list fits; setup objection gets the waiver alone; after the step that closes the gap, ask for the decision instead of offering more.
expect:   same sales, smaller discounts on P-001, P-003, P-007, P-009, P-017, P-020. Ceiling ~50-100 EUR per pass, below the noise: the test is mainly "does holding the price lose sales?".
runs:     pass 1, 10 price-talk buyers, launched ~13:59 CET: P-001 07e62972, P-003 b91a6084, P-007 2ac1d626, P-008 a9dd539f, P-009 90c1b573, P-011 d0f0a99a, P-012 620203d0, P-014 fcdd8ce5, P-017 b0c93647, P-020 feac1893. A side = coach step 1 passes on development-branch (same text as the hotfix).
result:   pass 1 (1 run per buyer, `runs/javier-haggle/01a2223b-f38f/`): 3,889 EUR on these 10 buyers, 6 of 10 sold; same buyers on offer-selection 4,810.8 (13 of 20 runs sold), on v1 dev `01a221fc-5621` 4,720 (12 of 20). Inside noise at 1 run. Discounts: 0% on all 6 sales, one 10% quote (P-011, lost: wanted a permanent price at or under 38), none above 10. P-014 sold at list (0 of 4 before). Losses P-008/P-009 (guarantee question), P-020 (wanted written confirmation) are not price losses.

## 14:25 · Cross-branch loss scan finished (`team/javier/losses-main.md`)
saw:      15 folders, 204 lost public runs, 136,108 EUR (the buyer's best_eur per lost run). Biggest buckets: TV-channel "can't confirm" 39 runs / 40,474 EUR (P-002, P-013); "can't confirm" on facts that exist (no other fees, no commitment on base plans) 37 / 21,964; discount + 12 months refused 27 / 14,638; upload, ping or mesh coverage 21 / 16,421.
result:   P-002 and P-013 never ordered: 0 of 64 runs on any branch. Every fallback fails: offering the plan without TV (0 of 3), asking for the decision anyway, and ordering on a conditional yes (Northstar says holding back was correct, P-013 `a708eccd`).
decision: size changes without P-002 and P-013 (2,017 EUR per pass) until the coach's Candidate B ("no commitment" as the answer to the channel question) is measured. That answer appears in none of the 64 runs. Existing-fact misses are rare with a facts section (coach-3 1 of 17 lost runs) but still occur on offer-selection (4 of 15), the base of the deployed text.
next:     check how often the deployed text still says "can't confirm" on an existing fact, and whether coach-3's facts section already fixes it.

## 14:35 · Candidate B: reassure on unverifiable details (`javier-reassure`)
saw:      `losses-main.md`, 204 lost public runs over all branches: "can't confirm" exits are the largest loss (channel lists alone 39 runs, 40,474 EUR; P-002 and P-013 0 orders in 64 runs). The deployed prompt (browser copy `team/javier/browser-dump-1410.md`) causes it: "For details you cannot verify, such as specific channels, taxes or upload speeds, offer to confirm in writing." The agent offers writing and stops. Leaderboard 14:06: Team 07 45% close rate vs Team 06 70%, similar average order, so the gap is close rate.
change:   HappyRobot `javier-reassure` (01a2224f-89d6-7f4f-8865-b763bba822a4), forked from `development-branch` at the d1-on-offer merge 01a2223d-a48a; commit 01a2224f-89ff, Prompt only (`compare_commits`). That one sentence replaced by: "There are no fees beyond the quoted monthly price and setup charge. For a detail you cannot verify, such as an exact channel list, upload speed or ping, say once that you will confirm it in writing, then say what the plan does include and, if no discount applies, that the base plan has no commitment; claim nothing about commitment on extras. Then ask once whether they want to go ahead. Never invent a detail, and never end the call over one." (coach PLAN step 3, candidate B)
expect:   P-002, P-013, P-016, P-010 move toward a sale; fast closers (P-003, P-009, P-020) unchanged. Risk seen in coach-3: extra talk slows fast closers.
runs:     public 20 x1, launched ~13:3xZ (14:3x CET), scenario ids P-001 7367d457, P-002 8e5f691a, P-003 4a99ead5, P-004 041dccf2, P-005 ee1e05c3, P-006 ec10efdd, P-007 87882b02, P-008 4278d86a, P-009 6206f0c4, P-010 edc23676, P-011 9448bbe8, P-012 1f457380, P-013 7699ccdf, P-014 8f5a7fc8, P-015 e69dbde0, P-016 f22b602e, P-017 c9afc3fc, P-018 0441e4dc, P-019 7591696e, P-020 a2e6b35d. Held-out skipped (time; user decision). A side = coach/Juan passes of d1-on-offer text.
result:   pending.
