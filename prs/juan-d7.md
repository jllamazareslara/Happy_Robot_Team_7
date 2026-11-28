# PR proposal (not opened) · juan-d7-d1d2-facts -> development-branch

_Written by Juan's improvement session at 15:25. Nothing is merged or deployed: Juan decides. The HappyRobot PR number is assigned when it is opened; rename this file then._

Source: branch `juan-d7-d1d2-facts` (01a22275-6957-7544-a2bd-e489eca3afdc), commit 01a22275-695a-7977-a2a4-b413b5d49551. Target: `development-branch` head 01a2223d-a48a (deployed d1-on-offer). Revert = redeploy 01a2223d-a48a.

## What changes
This is a replacement of the deployed text, not a small edit: the prompt and the `price_quote` / `create_order` / `get_catalog` descriptions go from offer-selection + d1 ideas (Javier's base) to d1 on Pablo's v1 base, plus three additions. Tool names and parameters are unchanged, model unchanged (gpt-5.6-luna), no new tools or nodes. Full text in `agent/juan-d7-d1d2-facts/`.
1. **Base = d1** (`juan-discovery` 01a221ff-65d4): Phase 1 with a who-and-why opening, one or two need questions before any offer, smallest covering plan, nearest plan presented as cover, language lock, short turns; Phase 2 and tool descriptions from Pablo's v1 (quote before any price, ask for the decision, price ladder, one order at the last quote).
2. **New rules** (13:45): discount ladder "5, then 10 percent, never more than 10"; `price_quote` description allows 0, 5, 10 only; a competitor's price is handled with the same steps and nothing is claimed about the competitor beyond what the customer said.
3. **d2's two lines**: a price, a budget or an answer is not a yes (if the plan fits, say so and ask before ordering); before saying nothing fits, offer once the plan without any extra the customer did not ask for.
4. **Facts block**: answer from the catalog, the last quote and the company facts (no commitment on base plans; 12 months only with a discount, then list price; no other fees beyond the quote; free number transfer; install in 48 hours); never guess, never promise future prices or performance.

## Why
- d1 alone under the new rules (`juan-d6-d1-cap10`, 3 passes): 6,622, +103, with 2 orders without a clear yes (`P-020__85d5a6ac.json`, `P-004__ecd20b0f.json`) and 0 of 3 on P-016.
- d1 + d2 (`juan-d5-d1d2-cap10`, 3 passes): 6,466, -53, 0 orders without a yes, but 0 of 4 on P-016/P-020 in the first two passes because the agent could not say "no commitment" (`P-020__1f7e884e.json`: "I won't set it up without that confirmation").
- d7 adds the facts to d5, so it carries the fix for each of d6's two failures.

## Evidence (public 20, `scripts/score.py`, rules in force since 13:45)
| Version | EUR per pass | Runs per buyer | Close rate | Orders without a yes |
|---|---|---|---|---|
| Deployed d1-on-offer (`runs/development-branch/d1-on-offer-01a2223d-a48a`) | 6,519 | 3 | 52% | 0 |
| d7 (`runs/juan-d7-d1d2-facts/d7-01a22275-695a`) | 8,048 | 2 (pass 1 8,595; pass 2 7,501) | 68% | 0 |

- Delta **+1,529 EUR per pass**, 7 buyers up, 1 down, 12 tied. Threshold: 882 with 2 runs per buyer per side, 720 with 3 (`score.py --noise` on the deployed runs, sd of one pass 882).
- Up: P-011 +433 (0 of 3 deployed, 2 of 2 here, one at 5%), P-010 +336, P-003 +266, P-009 +248, P-020 +196, P-014 +90, P-001 +58. Down: P-016 -98 (1 of 2; the lost run ended `inconclusive`).
- Compliance over 40 public runs: 27 orders, all valid; 0 double orders; highest discount quoted or ordered 10%; 0 Northstar failures.
- Control (8 blind buyers x2, totals only): **3,347 of 5,213** vs 2,174 for the deployed text on the same buyers (`runs/juan-d4-reassure/control-ref-pre-edit`). Control noise 648. No veto; 0 double orders, 0 discounts above 10%, 0 Northstar failures in the 16 runs.
- Pass 3 launched 15:24; this file is updated when it is collected.

## Regressions and risks
- P-002, P-008 and P-013 still sell 0, as in every version (exact TV channel list, latency).
- 8 of 40 d7 runs ended `inconclusive` (platform result, counts 0): P-001, P-002, P-005, P-013, P-014, P-016 and P-019 x2. The deployed batch has 10 of 60. Three of the eight are buyers who never buy (P-005, P-019), so the cost to d7 is at most P-001, P-014 and P-016 in one run each.
- The tool descriptions change back to Pablo's v1 wording; Javier's offer-selection wording is dropped. That is a bundled change: the gain cannot be split between base, d2 and facts beyond the d5/d6/d7 comparison above.

## What we don't know
- BlueWave buyers: none of our tests plays one. d7 has one general line for a competitor's price; the deployed text names BlueWave. The leaderboard uses those buyers.
- The web call (voice) path was not tested, only the text tests.
- 2 passes on the B side (3 once pass 3 lands) against 3 on the A side; both sides measured after 13:45, A between 14:06 and 14:45, B between 15:08 and 15:25.
- The control reference was run on a copy of the same 8 tests on another branch (`juan-d4-reassure` before its edit), not on development-branch itself.

## UPDATE 15:28 · pass 3 collected: the public gain is no longer above the threshold
- d7 with 3 passes (60 runs): **6,918 EUR per pass vs deployed 6,519: +398**, 4 buyers up, 3 down, 13 tied. Threshold with 3 runs per side: 720. **Not proven on the public 20.** Passes: 8,595 / 7,501 / 4,657.
- Pass 3 losses: `P-003__1c6fc2f5.json` ordered with setup_waived true after quoting it with false, so the order does not match the last quote and scores 0 (new failure, 1 of 36 orders); `P-015__cf716153.json` lost on "I can't guarantee future prices"; `P-009__866082fe.json` lost on mesh installation terms and the agent ended the call; P-001 and P-016 ended `inconclusive`.
- Per buyer over 3 passes: up P-010 +336, P-011 +289, P-020 +196, P-014 +60; down P-015 -276, P-016 -196, P-003 -10.
- Still true: 0 orders without a yes, 0 double orders, max discount 10%, close rate 52% -> 58%, control 3,347 vs 2,174 (noise 648).
- The 2-pass numbers above (+1,529) are superseded by this block.
- A clean deploy branch exists: `juan-d7-deploy` (01a2228c-86c9-7743-bdb4-07c7e0a51861), forked from development-branch head with only the prompt and the three tool descriptions replaced by d7's text. No PR opened.
