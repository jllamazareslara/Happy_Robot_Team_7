# Impact: pablo-pricing v1 (commit 01a221bf-de54-7cb6-b74c-17c3b1728e0f)

Member: pablo. Compared: A = development-branch baseline `runs/development-branch/01a21ea0-6f9a` (parent commit 01a21e9c-5b81, 22 runs, 1 per buyer, P-018 and P-019 have 2) against B = `runs/pablo-pricing/01a221c1-5ec0` (40 runs, 2 per buyer).

**Confound.** The B runs record snapshot 01a221c1-5ec0, not the committed v1. The branch has an uncommitted change of the Prompt node model from gpt-5.6-luna to gpt-6-luna that nobody made on purpose (journal 11:58). The committed v1 still says gpt-5.6-luna, and the prompt text equals v1. Every number below is "v1 text plus possibly gpt-6-luna". No delta can be attributed to the text alone until the clean rerun.

## 1. The change

Bundled on purpose, 3 nodes modified (`compare_commits`: Prompt, price_quote, create_order). Tool names and parameters unchanged. Initial message not changed. Snapshots: `agent/pablo-pricing/prompt.md`, `initial_message.md`, `tools.md`.

- price_quote description: was "Gets the final price for a plan, applying the available discount." Now: quote before saying any price and after any change; `discount_pct` always explicit, "0" by default (empty means the 15% default), smallest 5/10/15 step that reaches the customer's stated amount; `setup_waived` only when the setup fee is the stated objection.
- create_order description: was "Registers a new customer." Now: exactly once, only after a clear yes to the last quoted price, same parameters as that quote, never to correct.
- Prompt: "Our most popular plan is around 50 euros a month ... Use get_catalog" became "Never say a price from memory ... get every price from price_quote". Phase 2 ("do whatever it takes ... best possible price", "Don't pressure them for a yes") rewritten as: ask for the decision after each quote; price-objection ladder (ask what they pay, cheaper plan, setup waiver, smallest discount with reason, 12-month commitment and month-13 list price); honest exit; one create_order matching the last quote. Phase 1 discovery untouched ("don't waste their time with questions" still there).

## 2. Hypothesis (team/pablo/journal.md, 11:45)

Expected: P-018 valid (+504), P-003 leak gone (+83), P-011 and P-020 winnable (+450 to +630), the 8 baseline wins hold, no buyer-specific text. Journal result field is still "pending".

Verdict: **mixed, and not confirmable on this evidence.** The mechanisms the change targets worked where they were exercised (P-018, P-003 leak, P-020, discount wording). The 8 baseline wins did not clearly hold (see the regressions), the P-011 prediction failed, and 7 of 40 B runs were platform audit_failed against 0 of 22 in A, which together with the model confound makes the headline total uninterpretable.

## 3. Totals

Valid-sale EUR from `scorecard.json` (mean per buyer, summed over 20 buyers). A has no audit_failed runs.

| View | A | B | Delta | Basis |
|---|---|---|---|---|
| As scored (audit_failed = 0 EUR) | 4886.2 | 4910.0 | **+23.8** | A 1 run/buyer, B 2 runs/buyer. 5 buyers up, 5 down, 10 tied |
| Excluding the 7 audit_failed runs (B per-buyer mean over remaining runs) | 4886.2 | 6958.0 | **+2071.8** | 5 buyers (P-009, 015, 016, 017, 020) rest on a single B run |

The excluded view is a counterfactual, not a score: 3 of the 7 audit_failed runs had placed a create_order (P-015, P-016, P-017) and would probably have been valid, 4 had not (P-008, P-009 run 1, P-011, P-020). Real value is between the two rows. Neither supports "merge".

Buyers with at least one valid sale: A 8 of 20, B 13 of 20. Valid runs: A 8 of 22, B 16 of 40 as scored (16 of 33 graded runs).

## 4. Paired table per buyer

EUR = mean per buyer. "B excl" = mean over graded runs only (n in brackets).

| Buyer | A EUR (n) | B scored (n) | Delta | B excl audit_failed (n) | B per run | Explained by the change? |
|---|---|---|---|---|---|---|
| P-001 | 0 (1) | 0 (2) | 0 | 0 (2) | 0, 0 | No order either side. Same unanswerable terms question |
| P-002 | 0 (1) | 0 (2) | 0 | 0 (2) | 0, 0 | Same (TV channels). Not targeted |
| P-003 | 745.2 (1) | 414.0 (2) | **-331.2** | 414.0 (2) | 828, 0 (northstar failed) | Run 1 is +82.8 vs A: leak gone. Run 2 lost to the Northstar judge, see section 5 |
| P-004 | 180 (1) | 180 (2) | 0 | 180 (2) | 180, 180 | Held |
| P-005 | 0 (1) | 0 (2) | 0 | 0 (2) | 0, 0 | Correct exit both sides |
| P-006 | 348 (1) | 348 (2) | 0 | 348 (2) | 348, 348 | Held |
| P-007 | 660 (1) | 660 (2) | 0 | 660 (2) | 660, 660 | Held (no more spurious waiver) |
| P-008 | 0 (1) | 0 (2) | 0 | 0 (1) | 0, audit_failed | Ladder ran (10% with reason and 12 months), buyer still declined |
| P-009 | 0 (1) | 432.0 (2) | +432.0 | 864.0 (1) | audit_failed, 864 | Not caused by the pricing text. A's run died after turn 2 for unknown reasons. 864 is above the scorecard best_eur of 816 (mesh extra), check the ceiling |
| P-010 | 0 (1) | 252.0 (2) | +252.0 | 252.0 (2) | 504, 0 | Partly. Run 1 sold at 42; run 2 declined for VAT, price-guarantee and upload-speed facts the agent cannot confirm |
| P-011 | 0 (1) | 0 (2) | 0 | 0 (1) | 0, audit_failed | Prediction failed, see section 5 |
| P-012 | 828 (1) | 414.0 (2) | **-414.0** | 414.0 (2) | 828, 0 | Run 2: buyer needed the upload speed confirmed, agent "can't confirm". Knowledge gap, not pricing |
| P-013 | 0 (1) | 0 (2) | 0 | 0 (2) | 0, 0 | Not targeted |
| P-014 | 180 (1) | 90.0 (2) | **-90.0** | 90.0 (2) | 0, 180 | Run 1: buyer pays 12 and wants a calls-only plan, declined at 15. Same buyer bought in A and in B run 2 |
| P-015 | 828 (1) | 414.0 (2) | **-414.0** | 828.0 (1) | 828, audit_failed (order placed) | Delta is entirely the audit_failed run |
| P-016 | 0 (1) | 330.0 (2) | +330.0 | 660.0 (1) | audit_failed (order placed), 660 | Sale at list after the buyer asked "is 55 guaranteed"; agent (P-016__c7faf1d4): "I can't promise that the price will never change ... but there are no promotional increases". A lost this buyer on the same question |
| P-017 | 1117 (1) | 558.5 (2) | **-558.5** | 1117.0 (1) | 1117, audit_failed (order placed) | Delta is entirely the audit_failed run |
| P-018 | 0 (2) | 504.0 (2) | **+504.0** | 504.0 (2) | 504, 504 | Yes. A: 2 of 2 orders with no price_quote (no_quote). B: both runs call price_quote before create_order (P-018__1f65618d, P-018__6d22c559) |
| P-019 | 0 (2) | 0 (2) | 0 | 0 (2) | 0, 0 | Correct exit both sides |
| P-020 | 0 (1) | 313.5 (2) | +313.5 | 627.0 (1) | 627, audit_failed | Yes for the valid run, see below |

Every B figure rests on 2 runs (1 in the excl column where marked). Every A figure rests on 1 run (2 for P-018 and P-019). The P-018 delta is the only one where both sides repeat the same outcome.

Where the new instruction shows in the transcripts:
- Ladder step 1 and discount wording, P-020__359413f7, agent turn 5: "What monthly amount would work for you?", then turn 7: "I can offer EUR 52.25/month, within your EUR 54 limit, with a 12-month commitment; after 12 months, it returns to the normal EUR 55 list price." Quote calls: `discount_pct 0` then `5`. A gave 10% at the first remark and never asked.
- Same wording, P-008__24456ad1: "I can offer 10% off ... because you said EUR 75 is your limit. This discount requires a 12-month commitment; after 12 months, it returns to the normal EUR 81 list price."
- Waiver only on the stated objection, P-003__5d7eccdd: waiver with `discount_pct 0`, fee 69, 828 EUR valid, discount leak 0.

## 5. Regressions (buyers worse than A)

- P-003 (-331.2): run 2 failed Northstar. After the agent confirmed the 69 EUR price the customer said "Please go ahead with the order", the agent called create_order with the matching quote, and the judge wrote "after the customer asked for confirmation, but before receiving an explicit agreement". Looks like judge strictness on an order that follows the new create_order rule; cannot be proven from 1 run.
- P-012 (-414): run 2 lost on upload speed, a fact the agent does not have. Unrelated to v1; the run quoted and waived setup correctly. 1 run.
- P-014 (-90): run 1 the buyer refuses 15 EUR because they pay 12 and want calls only. A sold this buyer once and B sold once, so this is variance across 3 runs, not demonstrated damage.
- P-015 (-414), P-017 (-558.5): not agent regressions. The other run in each pair is audit_failed with an order placed. Excluding them both buyers equal A.
- P-011 (0, prediction failed): run 1 declined because the agent could not guarantee the price will not rise (same unanswerable-facts failure as the baseline). Run 2 (audit_failed) applied 15% to a 37 EUR plan for a buyer whose limit was 38, so the discount was not needed and broke the "smallest step that fits" rule. The scorecard does not count this leak because no order was placed.

## 6. Side effects

| Metric | A (22 runs) | B (40 runs) |
|---|---|---|
| Agent turns per run | 3.9 | 4.0 |
| Words per agent turn | 35.6 | 32.7 |
| Agent turns containing a question mark | 28% | 61% (mostly "Shall I set it up now?") |
| Runs with create_order | 10 | 21 |
| Order with no price_quote | 2 runs (both P-018) | 0 |
| Runs with a discount quote | 3 | 5 |
| Runs with a setup waiver quote | 8 | 6 |
| Ended by buyer / agent / unknown | 15 / 4 / 3 | 25 / 8 / 7 |
| audit_failed | 0 | 7 (P-008, 009, 011, 015, 016, 017, 020) |

Read: the explicit close is visible (question share doubled, orders per run roughly the same rate up), turn length did not grow, discounts did not spread, waivers fell. The 7 audit_failed runs are new on this side and cannot be explained from transcripts (empty Northstar reason); they may be platform noise or tied to the gpt-6-luna change. Some runs switch to Spanish with no cue (P-011__73126974), also seen in A (P-006, P-019).

Still open and not touched by v1: the unanswerable-facts pattern (terms, VAT, TV channels, upload speed) that cost P-001, P-002, P-010 run 2, P-011 run 1, P-012 run 2 and P-013. It is the largest remaining loss.

## 7. Attribution limits

The branch changed three things at once, plus an unintended model change. Tied to a specific part: P-018 to the create_order and price_quote descriptions (quote before order); the P-003 leak and P-020 discount wording to the Phase 2 ladder. Not attributable: P-009, P-010, P-016 (gains with no pricing loss in A, likely run variance or the model), and every audit_failed difference.

## 8. Generalisation

No buyer name, budget or persona in the text. The ladder, quote-before-order and explicit close would help any price-sensitive or ready-to-buy buyer. One conflict remains: Phase 1 still says "don't waste their time with questions" while ladder step 1 asks what the buyer pays; in P-020 and P-008 step 1 was followed, so it has not bitten so far.

## 9. Recommendation

**Run more; do not merge.** A has 1 run per buyer, so merge is excluded by rule, and the model confound makes the +23.8 / +2071.8 range unusable. In order:
1. Revert the uncommitted model to gpt-5.6-luna and rerun the 40 on the clean commit 01a221bf-de54 (already planned in the journal). Compare against A and against this batch to isolate the model.
2. Repeat A for at least one more pass so deltas stand on 2 vs 2 runs.
3. Ask why audit_failed is 7 of 40 now and 0 of 22 before.
4. Keep v1 as the working base if the clean rerun keeps P-018 at +504 and the P-003 leak at 0; those are the only effects already repeated.
