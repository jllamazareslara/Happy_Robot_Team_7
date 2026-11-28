# Journal · the coach

One entry per cycle that tested or decided something, newest at the bottom. Rejected ideas stay here with their numbers.

## 12:2x · coach-1-facts started
saw:      idea 1 (facts, `diagnostics/development-branch/01a21ea0-6f9a.md` pattern 1) is top of the queue; javier-facts has no change yet. No member branch beats the noise threshold so far.
change:   `coach-1-facts` from development-branch: prompt gets a "Company facts you can state" section (from `company_docs` `facts`) and a rule for unknowns. Commit 01a221dc-45ba. No tool or tool-description change.
expect:   P-001, P-010, P-016, P-020 (commitment, fixed price, fees questions) move from no order to sale.
result:   pass 1 of 3 launched (20 runs); pass 2 and 3 follow one at a time.
next:     collect, score, compare against development-branch (needs 3 runs per buyer; baseline has 1-2 so far).

## 12:4x · coach-1-facts pass 1 (01a221dc-74dc)
saw:      5,291 EUR per pass vs baseline 4,886: +405 on 1 run per side, below the ~1,000 threshold. 1 buyer up (P-009 +734), 4 slightly down (P-004 northstar failed, P-006/P-007 discount given, P-017 setup charged). Questions on commitment, fixed price and fees are now answered (P-016, P-010) but those buyers still did not order: P-016 stopped at a written-contract question, P-010 at "unlimited calls and SMS", P-020 at the price after discount.
learned:  facts alone remove the "I don't have that" exit but move to the next unknown detail; closing after an unknown is where Pablo's v2 works. Combining facts with v1/v2 closing is a candidate for a later coach branch.
result:   pass 2 of 3 launched; decision after 3 passes. Baseline still has 1 run per buyer: needs 2 more passes on development-branch before a valid paired comparison.

## 12:5x · coach-2-quote started
saw:      Pablo's clean v1 on `pablo-pricing-v1`: 6,367 EUR/pass, +1,481 vs baseline, 30 of 30 orders valid, 0 double orders (`diagnostics/pablo-pricing-v1/01a221d4-99d6.md`). v2 refuted. `coach-1-facts` pass 1 only +405.
change:   `coach-2-quote` from development-branch, commit 01a221f6-11af: price_quote and create_order descriptions (when to call, explicit discount_pct, one order after a clear yes) and Phase 2 (decision asked after each quote, ladder: ask amount, cheaper plan, setup waiver, smallest discount with reason and 12 months). Own wording, no buyer details, tool names and parameters untouched. The "around 50 euros" line replaced by "never say a price from memory".
expect:   P-018 valid (+504), P-003 leak gone, fewer unquoted or doubled orders.
result:   pending: baseline needs 3 runs per buyer (pass 2 launched on development-branch), coach-2 3 runs per buyer and held-out copies still to launch.
