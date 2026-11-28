# Coach queue

_Rewritten by the coach every cycle. Highest expected EUR first._

| # | Idea | Source | Evidence | Expected EUR per pass | Status |
|---|---|---|---|---|---|
| 1 | Give the agent the company facts it's asked for (commitment, no other fees, price for 12 months, portability, 48 h install), so it answers instead of "I don't have that" | `diagnostics/development-branch/01a21ea0-6f9a.md` pattern 1 | 6 buyers lost, 1 run each | up to ~4,156 | testing: `coach-1-facts` commit 01a221dc-45ba, pass 1 scored: 5,291 EUR vs baseline 4,886 (+405, 1 run per side, below noise); pass 2 launched ~12:40 |
| 2 | Ask needs and budget before offering; drop the "around 50 euros" anchor | same file, pattern 2 | P-008, P-009, P-011, P-020 | up to ~2,770 | queued |
| 3 | Discount only as the last step, smallest step, with reason and 12 months; `discount_pct` always explicit | same file, pattern 2 | P-003 | ~83 plus hidden buyers | queued |
| 4 | Always `price_quote` before `create_order`, one order at the last quoted price | same file, pattern 3 | P-018, 2 runs | up to ~504 (if the scorer rejects unquoted orders) | queued |

Notes 12:2x: member branches so far show no gain beyond noise (juan-discovery 4,397 and pablo-pricing v1 4,910 vs baseline 4,886; noise ~1,000-1,200). pablo-pricing-v1 and pablo-close runs still in flight, not collected by the coach yet. Coach runs one pass at a time to avoid `audit_failed` when many runs are in flight.
