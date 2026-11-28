# Learnings · what we know about selling to these buyers

_Kept by the repo steward. Each rule: claim, evidence, who found it, status (hypothesis, seen once, confirmed, refuted). Last update 2026-11-28 12:22 CET._

## Rules
| # | Rule | Evidence | Found by | Status |
|---|---|---|---|---|
| 1 | Buyers leave when the agent can't answer commitment, fixed-price, tax, TV-channel or upload-speed questions. It is the biggest loss. | Baseline: 6 buyers, 4,156 EUR/pass (`diagnostics/development-branch/01a21ea0-6f9a.md` pattern 1). v1 batch: still the largest remaining loss (P-001, P-002, P-010, P-011, P-012, P-013) (`impact/pablo-pricing__01a221bf-de54.md` s.6). 1-2 runs per buyer | diagnostics, Pablo | seen repeatedly, fix not yet measured (`coach-1-facts` pass 1 in flight) |
| 2 | After "I can't confirm X", asking "proceed or would you prefer not to continue?" hands the buyer the exit. | 6 runs, ~2,683 EUR/pass (P-002, P-010, P-012, P-013) in v1 batch (`diagnostics/pablo-pricing/01a221c1-5ec0.md`). Baseline lost the same buyers | Pablo | hypothesis; v2 on `pablo-close` targets it, not run yet |
| 3 | Quote with `price_quote` before every `create_order`; order must match the last quote. | P-018: baseline 2 of 2 runs invalid (no_quote, -504); v1 2 of 2 valid (+504) | Pablo | seen twice on one buyer; the only effect repeated on both sides |
| 4 | Don't go to the maximum discount at the first price objection; ask what they pay first, give the smallest 5/10/15 step with reason and 12-month commitment. | Baseline P-011 (15% then "promotional rate"), P-020 (10% at first remark). v1: P-020 sold at 5% with full disclosure (valid run P-020__359413f7), all 4 discounted quotes disclosed | Pablo | seen once per buyer; gain not separable from run variance |
| 5 | Check whether the list price already fits the stated budget before discounting. | v1 still gave 15% on 37 vs budget 38 (P-011) and 10% on 69 vs 75 (P-008), ~890 EUR/pass | Pablo | hypothesis; v2 step 0 targets it |
| 6 | "Please confirm the total is X" is a question, not a yes; ordering on it fails the Northstar judge. | P-003 run 2 in v1 batch, -414/pass (journal 12:20). The impact file reads the same run as possible judge strictness and says it can't be proven from 1 run | Pablo | seen once, readings differ |
| 7 | Don't add an extra the plan already includes (LINE_UNL on a plan with unlimited lines). | P-008 v1: 81 instead of 69, lost 877 | Pablo | seen once |
| 8 | Baseline run-to-run noise is about 1,000-1,200 EUR per pass; 7 of 20 buyers flip between sale and no sale on identical text. | 4,886 (10:25) vs 4,397 (`juan-discovery`, same text) (`team/juan/journal.md` 12:05) | Juan | measured once (two passes) |
| 9 | The baseline can lose money, not only sales: P-014 ordered at 20% off, above the 15% policy max (-200 in scorer). | `team/juan/journal.md` 12:05 | Juan | seen once |
| 10 | Many runs in flight at once can trigger platform `audit_failed` (score 0, no grade). Run one pass at a time. | 7 of 40 v1 runs, all started within 6 s while 40 runs were live; 0 of 22 baseline (`impact/...` s.6) | Pablo, coach | hypothesis (cause not proven; the model change is a competing explanation) |
| 11 | Zero questions asked in all 22 baseline runs; first pitch is the "popular 55 plan" regardless of need (P-003, P-015, P-017 needed 1 Gb). | `diagnostics/development-branch/01a21ea0-6f9a.md` pattern 2 | diagnostics | seen in baseline only; no fix tested (Juan has no change yet) |
| 12 | A branch can pick up an uncommitted edit from another session (model changed to `gpt-6-luna`); runs then record a snapshot id, not your commit. Fork to get rid of it. | `team/pablo/journal.md` 11:58 and 12:12 | Pablo | confirmed (happened once) |

## What didn't work
- **`pablo-pricing` v1 as a headline gain: not confirmed.** +23.8 EUR/pass (4,910 vs 4,886) is far inside the noise; confounded by the model change and 7 `audit_failed` runs (`impact/pablo-pricing__01a221bf-de54.md`: "run more; do not merge"). The mechanics (quote before order, disclosed discounts) held; the total did not move.
- **`pablo-pricing` branch itself:** abandoned because of the stray model edit; replaced by `pablo-pricing-v1` (journal 12:12).
- Nothing else has been refuted yet. No idea has been tried with 3 runs per buyer on both sides.
