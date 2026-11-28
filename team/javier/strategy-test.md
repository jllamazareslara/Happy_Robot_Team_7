# Javier's strategy trial

HappyRobot test branch: `javier-strategy-test`, forked from Javier's restored
integrated prompt at `01a221ed-647c`.

## Hypothesis

If Pablo states what he can verify and avoids promising written confirmation
he cannot send, calls with a material unknown will end cleanly without an
unsupported promise or order. Keep the ability to order when requirements
are verified and the customer accepts the latest quote.

Change one sentence in the prompt. Compare supported statements, unsupported
follow-up promises, orders and valid-sale EUR against the same public scenarios
from the first integrated batch. This is a targeted check of the mechanism.
The archived controls and small selected cohort cannot establish revenue lift.

## Local screen

Claude Sonnet simulated one next action on four cases for the current prompt,
an explicit budget-and-offer ladder, and an evidence-only follow-up rule.
All three passed the action checks. A second screen exposed only the existing
catalog, quote, and order tools. When asked to send a channel list or arrange a
callback, the current prompt promised both unsupported actions. The
evidence-only rule avoided both promises and left the decisions with the callers.
These were controlled prompt checks on Sonnet, not a sales benchmark.

The budget-ladder variant also described a new combination as under budget
before receiving a quote. Keep that distinction in the future full-call test:
the catalog identifies eligible combinations, and the quote confirms the
customer's actual price. The mock assumed a fiber-only plan could take the
mobile extra. Check that assumption against the catalog's compatibility rules
before relying on that example.

## Live trial setup

The sealed HappyRobot candidate is `01a221f3-7262`. I verified that the
fork's parent matches the archived integrated reference and that the sealed
candidate diff changes only the prompt. The model is still `gpt-5.6-luna`.
Two passes were submitted for P-002, P-004, P-007, P-013 and P-016.

Measure a promise to send or arrange follow-up separately from a question
offering an unverified callback. Count a sale only from the stored scorer
and a successful Northstar audit.

## Live outcome

All ten calls returned a Northstar grade. The archived reference made
unsupported promises to send or arrange follow-up in six of ten calls.
The candidate made no explicit promises, but offered one callback it later
said it could not arrange (P-013, `09a4634b`). The existing closing instruction
still encourages callbacks. Resolve that instruction before a wider test.

Both prompts produced four valid sales and €840 per five-buyer pass, with
zero duplicate orders. The candidate gained one sale on P-016 and lost one
on P-007. In that P-007 call, the buyer asked whether calls and texts were
included. The catalog in the call confirmed data allowance only, so Pablo
left the order unplaced. This is a product-information gap.

| Scenario | Trial pass 1 | Trial pass 2 |
| --- | --- | --- |
| P-002 | `6af1d76c` | `07754dc5` |
| P-004 | `00354269` | `934ba08a` |
| P-007 | `37320917` | `a911ec64` |
| P-013 | `09a4634b` | `af46f47b` |
| P-016 | `390eaa54` | `5efbdd9f` |

Keep this candidate isolated. The sample supports a follow-up behavior
improvement. A full matched run is needed to judge revenue and regressions.

## Follow-up and setup-waiver retests

- **Callback capability.** On top of the verified-follow-up candidate, replace
  the closing instruction to offer a callback when asked. Test whether the
  agent now avoids both offering an unavailable callback and promising one.
  Use targeted public repeats of the channel questions that exposed the issue.
- **Setup-only waiver.** Start from the restored integrated prompt and change
  only the setup-waiver behavior. Keep the current plan, extras, monthly
  discount and commitment; quote the revised setup fee and ask once to order
  at the revised terms. Use targeted setup-objection calls and inspect the
  quotes, spoken terms, and authorization before the order.

These are separate prompt comparisons on the disposable branch. The
offer-selection experiment remains with the session running it on `javier`.

## Retest launch · 12:5x CET

Two single-change tests, 2 runs per buyer. Branches never touch `javier`.

**A. Callback fix.** Branch `javier-strategy-test`, sealed commit `01a221f3-de3f`
(closing offers a callback only through a verified capability). Buyers P-002,
P-007, P-013. Expect: no promise to send or arrange follow-up, and no offered
callback that cannot be arranged. Control: the 10 earlier runs on `01a221f3-7262`.
Scenario runs: P-002 `fc2d54cf` `8be174ba`; P-007 `e74372cd` `f89431ad`;
P-013 `b2c4a042` `c5142506`.

**B. Setup-only waiver.** New branch `javier-setup-waiver-test`
(`01a22203-e1a4-745a-bbf5-041b3384a3e4`) forked from the restored integrated
candidate `01a221ed-647c`, sealed commit `01a22203-e1aa`. One sentence added after
"Waive setup if that charge is the blocker.": only setup waived keeps monthly price
and commitment, say the new setup fee, ask once, state 12 months only with a
monthly discount. Buyers P-003, P-012, P-015. Expect: no 12-month commitment
stated for a setup-only waiver, and no order before an unconditional yes.
Control: the two runs per buyer in `runs/javier/integrated-01a221de-c6f0/`.
Scenario runs: P-003 `2295c9c8` `71f8ce2f`; P-012 `e9c1286a` `33eab71c`;
P-015 `6991da15` `c5673a59`.

## Retest results · 13:15 CET

All 12 runs completed and graded. Transcripts: `runs/javier-strategy-test/01a22200-4450/` and `runs/javier-setup-waiver-test/01a22204-6144/` (untracked here).

**A. Callback fix (`01a221f3-de3f`), counted, not scored in EUR.** 6 runs on P-002, P-007, P-013: 0 promises to send or arrange follow-up, 0 callbacks offered. P-002 `fc2d54cf` and P-013 `c5142506` tell the buyer to check the channel or competition list with Nimbus; that is advice to the buyer, not a promise by Pablo, and is not counted. P-002 and P-013 still do not order (4 of 4 end with "I can't verify"). P-007: 1 order of 2; the other run declined to order over an unverified fixed-price and equipment-charge question.

**B. Setup-only waiver (`01a22203-e1aa`).** Every waived quote kept the monthly price: €69 → €69 in all 6 runs, setup 49 → 0. No run states a 12-month term; every run says no commitment. P-012 sold 2 of 2, P-015 2 of 2. P-003 sold 1 of 2: in `2295c9c8` the buyer asked about thick walls, Pablo quoted mesh at €74, over the €72 budget, and the buyer declined. Same-buyer EUR per pass on P-003/P-012/P-015: 2,070.0 vs 1,663.8 in `integrated-01a221de-c6f0`, n=2 each, so inside the noise.
