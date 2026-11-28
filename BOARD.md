# Board · who is doing what

_Kept by the repo steward. Last update: 2026-11-28 12:22 CET (steward run 1). Sources read: `team/*/journal.md`, `coach/QUEUE.md`, `impact/`, `diagnostics/`, `runs/*/*/scorecard.json`, `agent/`, `CHANGELOG.md`. No `prs/` folder exists yet: no pull request is waiting for approval._

## Needs a decision
1. **Overlap: unknowns handling is being edited in two places.** Coach (`coach-1-facts`, commit 01a221dc-45ba) adds a "Company facts you can state" section plus a rule for unknowns. Pablo's v2 (`pablo-close`, commit 01a221d6-2ad9) adds "When you can't confirm something" in Phase 2. Both change what the agent says when it lacks a fact. Proposal: measure each alone, then let the coach combine them in one `coach-*` branch. Keep Pablo on closing wording after an unknown; keep facts content with the coach/Javier.
2. **Javier's lane is covered by the coach, and Javier has no change yet.** `javier-facts` (pattern 1, the biggest loss, ~4,156 EUR/pass) has no journal entry past the template. `coach-1-facts` is testing the same hypothesis. Javier should either post a different angle or take over reading the `coach-1-facts` results.
3. **Open conflict inside Pablo's prompt.** Phase 1 still says "Don't waste their time with questions" (Juan's lane) while Pablo's ladder step 1 asks what the buyer pays (`team/pablo/journal.md` 11:52). `juan-discovery` has no agent change yet (identical to baseline), so pattern 2 (no discovery) has no active fix. Suggestion: Juan writes his first hypothesis now; otherwise the coach queue item 2 should take it.
4. **Claims resting on too few runs.** Baseline is 1 run per buyer (2 for P-018, P-019), so every per-buyer delta against it rests on 1 run. Pablo's v1 number (+23.8 EUR) has 2 runs per buyer plus an unintended model change (`gpt-6-luna`) and 7 platform `audit_failed` runs. The clean rerun on `pablo-pricing-v1` is at pass 1 of 3. Nothing is mergeable yet.
5. **Files disagree (not resolved here).** Valid runs for v1: `team/pablo/journal.md` 12:20 and `diagnostics/pablo-pricing/01a221c1-5ec0.md` say 17 of 40; `impact/pablo-pricing__01a221bf-de54.md` says 16 of 40. Noise floor: `team/juan/journal.md` says ~1,200 EUR per pass (~1,000 with 3 runs), `CLAUDE.md` says ~1,000. Also P-009 shows 864 EUR in one B run, above the scorecard `best_eur` 816 (impact file flags it: check the ceiling).
6. **Open pull requests:** none.

Uncovered work: held-out tests H-002, H-003, H-008, H-009 score 0 on both baseline and v1; nobody has said whether the agent misses or the test is too hard (Pablo's next step, 12:10). Language drift to Spanish with no cue (P-006, P-011, P-019) is noted in diagnostics, owned by nobody.

## Members
| Member | Branch | Hypothesis | Lever | Latest result | Status |
|---|---|---|---|---|---|
| Juan | `juan-discovery` (01a221b1-1b3e) | Pattern 2: ask needs and budget before offering | none yet | Only a baseline repeat: 4,397 EUR/pass, 1 run per buyer, same agent text as baseline | not started (no agent change) |
| Javier | `javier-facts` (01a221af-da0e) | Pattern 1: answer company questions the agent can't | none yet | none | not started (no journal entry) |
| Pablo | `pablo-pricing-v1` (01a221d4-99d3), `pablo-close` (01a221d6-2ad0); `pablo-pricing` abandoned (stray model edit) | v1: pricing ladder, quote before order, explicit close. v2: no exit offer after unknowns, "confirm X" is not a yes, no discount if list fits budget, no extras the plan includes | Prompt Phase 2, `price_quote` and `create_order` descriptions | v1 (snapshot 01a221c1-5ec0, possibly gpt-6-luna): 4,910 EUR/pass vs 4,886 baseline (+23.8, noise); 4,910 excluding 7 `audit_failed` would be 6,958 (counterfactual, not a score). Held-out H tests: v1 2,553 vs baseline 1,314 EUR/pass, 2 runs per test | v1 clean rerun, pass 1 of 3 in flight; v2 committed, waits for v1 to finish |
| Coach | `coach-1-facts` (01a221dc-45ba), `coach-holdout-base` | Idea 1: company facts section + "never invent unknowns" | Prompt (new facts section) | none yet; pass 1 of 3 launched ~12:15 | testing |

## Coach queue (from `coach/QUEUE.md`)
1 facts (testing) · 2 discovery / drop the "around 50 euros" anchor (queued; Pablo's v1 already removed the anchor line) · 3 discount last, smallest step (queued; partly in Pablo's v1) · 4 quote before order (queued; done in Pablo's v1, P-018 +504 repeated 2 of 2 runs).

## development-branch
Baseline agent, untouched: 4,886.2 EUR per pass, 8 valid of 20 buyers, 1 run per buyer (`runs/development-branch/01a21ea0-6f9a/`). Nothing deployed, so `CHANGELOG.md` has no entry beyond v1 = baseline.
