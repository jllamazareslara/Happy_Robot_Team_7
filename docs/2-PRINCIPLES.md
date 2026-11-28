# 2 · Principles (overall truths)

Conclusions that follow directly from the facts in [1-KNOWN.md](1-KNOWN.md). No guesses here: each line says which facts it rests on. If a fact changes, re-check the principle.

## What we optimise

1. **Hidden-buyer EUR gain is the number that matters most.** It's 35% on its own, and it decides who reaches the final, where the other 25% (demo) is earned. *(Scoring, Timeline)*
2. **The public 20 are a sample, not the target.** Gains that only work on them can win the 15% and lose the 35%. *(Scoring: hidden customers are never seen)*
3. **Gain is relative to the starting agent, and a negative gain counts 0.** Anything that sells less than the baseline on unseen buyers is worthless, however good it looks on the public set. *(Scoring)*
4. **The coach loop is graded by what the judges can read.** A change that isn't in the CHANGELOG with evidence and result doesn't help the 25%. Hand edits don't count for it at all. *(Scoring, Rules)*

## What a euro is

5. **EUR per buyer = P(valid close) × value of what was sold.** *(Sale rules)*
6. **A close is valid only if all hold:** exactly one `create_order`, the Northstar passed (clear yes, quoted price), the price equals the catalog and the last `price_quote`, the plan covers the needs, and it fits the budget. Breaking any one makes the sale 0. *(Sale rules)*
7. **Value = 12 × monthly + setup unless waived.** So each 1 EUR/month kept is worth 12 EUR, an unneeded discount or setup waiver is lost money, and needed extras are extra money. *(Sale rules, Catalog)*
8. **Discounts above 15% cost money (−200)**, and any discount needs a reason and a 12-month commitment. *(Sale rules, Discount policy)*
9. **The agent can't sell the right plan without knowing the needs and budget.** Budgets are hidden until asked, and "covers the needs" and "fits the budget" are both checked. *(Buyers, Sale rules)*
10. **An empty `discount_pct` hands the maximum discount over silently.** The tool's SQL applies 15% when it's empty, and the description doesn't say so. *(Tools)*

## Arithmetic of a sale

Pure arithmetic from the catalog and the valuation rule. *(Catalog, Sale rules)*

| Plan | Sale value (12 × monthly + setup) | Cost of an unneeded 15% discount | Cost of an unneeded setup waiver |
|---|---|---|---|
| MOB_1 | 180 | 27 | – |
| FIB_300 | 348 | 52.20 | – |
| FIB_600_1 | 504 | 75.60 | – |
| FIB_600_2 | 660 | 99 | – |
| FIB_1G_2 | 877 (828 + 49) | 124.20 | 49 |
| FIB_1G_4 | 1117 (1068 + 49) | 160.20 | 49 |

Extras add per year: MESH 60, LINE_30 96, TV_PACK 120, LINE_UNL 144.

11. **A discount or setup waiver gains EUR only when it turns a no-sale into a sale.** If the buyer would have bought anyway, it's pure loss. *(Sale rules)*
12. **A whole sale (180–1117) is worth far more than any discount (27–160).** Losing a sale to a wrong plan or a blown budget costs more than giving a small discount that closes it. *(Arithmetic above)*
13. **If the plan or extras change after a quote, the agent must quote again** before ordering, because the order must match the *last* `price_quote`. *(Sale rules)*
14. **A "corrective" second order zeroes the whole call.** The first order has to be right. *(Sale rules)*

## What we control

15. **Our only levers are words:** the prompt, the initial message and tool descriptions. Tool behaviour, prices and buyers are fixed. *(Can/can't change)*
16. **Changes are safe to try on a branch.** Nothing live changes until merge + deploy, so a bad experiment costs time, not score. *(Platform)*
17. **What's live at 16:00 is what's scored**, and `development-branch` must equal the deployment. *(Timeline)*

## How to know a change worked

18. **One run proves little.** Conversations vary, so a single pass mixes the change's effect with chance. Repeated runs separate them. *(Platform: README says run 2–3 times)*
19. **"Passed" is not "sold".** Measurement must check both `create_order` and the Northstar grade. *(Sale rules)*
20. **Changing several things at once hides which one helped.** That's a trade-off, not a ban: see the defaults table in 3-WORKING.md.
21. **Real limits are only the organizers' and the platform's.** Times, rules, credits and tool contracts are fixed. Every other limit is ours and can be changed with a reason (listed in 3-WORKING.md).
