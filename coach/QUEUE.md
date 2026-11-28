# Coach queue

_Rewritten by the coach every cycle. Highest expected EUR first._

| # | Idea | Source | Evidence | Expected EUR per pass | Status |
|---|---|---|---|---|---|
| 1 | Give the agent the company facts it's asked for (commitment, no other fees, price for 12 months, portability, 48 h install), so it answers instead of "I don't have that" | `diagnostics/development-branch/01a21ea0-6f9a.md` pattern 1 | 6 buyers lost, 1 run each | up to ~4,156 | rejected alone: `coach-1-facts` 54 of 60 runs: 5,034 EUR per pass vs baseline 4,886 (+148, noise ~1,000); facts answered but sales did not follow; new discount_above_policy on P-017. Keep the facts text to combine with coach-2 later |
| 2 | Ask needs and budget before offering; drop the "around 50 euros" anchor | same file, pattern 2 | P-008, P-009, P-011, P-020 | up to ~2,770 | queued |
| 3 | Discount only as the last step, smallest step, with reason and 12 months; `discount_pct` always explicit | same file, pattern 2 | P-003 | ~83 plus hidden buyers | MERGED by Juan 12:48 as PR #1 (Pablo's v1, `pablo-pricing-v1`); `coach-2-quote` cancelled, it re-measured the same idea |
| 4 | Always `price_quote` before `create_order`, one order at the last quoted price | same file, pattern 3 | P-018, 2 runs | up to ~504; Pablo's clean v1 measured +1,481 vs baseline (3 runs vs 1), the best evidence so far | MERGED as PR #1 (v1). Confirmation pass of the new development-branch next |

Notes 12:2x: member branches so far show no gain beyond noise (juan-discovery 4,397 and pablo-pricing v1 4,910 vs baseline 4,886; noise ~1,000-1,200). pablo-pricing-v1 and pablo-close runs still in flight, not collected by the coach yet. Coach runs one pass at a time to avoid `audit_failed` when many runs are in flight.

Notes 12:5x: v2 of Pablo (`pablo-close`) was refuted (-2,597 vs clean v1): the 'can't confirm' script stops the agent from looking things up. Do not copy it. Coach-2 takes only v1's mechanics in the coach's own words. Baseline pass 2 launched on development-branch for a valid A side.

Notes 12:5x: development-branch is now Pablo's v1 (PR #1 merged and deployed by Juan, commit 01a221fc-5618). New top idea on top of it: facts + never end the call over an unconfirmed detail (`coach-3-facts-on-v1`, commit 01a221fd-34ea, pass 1 of 3 launched). Baseline A side for any comparison must now be the NEW development-branch, not the old baseline.

Note 13:0x: re-measured old baseline (2 passes, 5,796 EUR per pass): v1 gain is +571 (threshold ~553), not +1,481. Same-text passes vary from ~4,900 to ~6,700, so compare only with 3+ passes on both sides.

Note 13:3x: coach-3-facts-on-v1 rejected (-396 vs v1 over 2 runs per buyer, close rate down). v1 confirmed at 6,814 (2 per buyer) vs old baseline 5,796. Next: idea 2 (discovery) on top of v1, from Juan's branch evidence.
