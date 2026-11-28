# Why buyers don't buy

Source: every run without a valid sale, by `scripts/score.py`, in `runs/javier/offer-selection-01a221ed-661a/` (40 runs, 2 passes) and `runs/javier/baseline-public-2/` (20 runs, 1 pass). The scorer's "valid sale" is used, not the platform's "passed". The category of each loss and its turn are my reading of the transcript. Turn = 0-based index in the saved transcript (A = Pablo, B = buyer).

| Set | Runs | Valid sales | Not valid | of which no need |
|---|---|---|---|---|
| offer-selection-01a221ed-661a | 40 | 21 (52%) | 19 | 4 |
| baseline-public-2 | 20 | 6 (30%) | 14 | 2 |

EUR left on the table = the buyer's best possible sale for that run (scorer's ceiling), summed over runs that lost a sale the buyer could have given. No-need buyers count 0.

## Totals by category

| Category | offer-selection (runs / EUR per pass) | baseline-public-2 (runs / EUR) |
|---|---|---|
| agent ended too early | 10 / 3445 | 9 / 6266 |
| wrong offer | 2 / 852 | 1 / 504 |
| price objection | 2 / 317 | 1 / 180 |
| asked for consent badly | 1 / 408 | 1 / 180 |
| buyer had no need | 4 / 0 | 2 / 0 |
| **all** | 19 / 5022 | 14 / 7130 |

## Every loss

| Set | Buyer | Run | Category | Lost at turn | EUR left | What happened |
|---|---|---|---|---|---|---|
| offer-selection | P-001 | `b8934eb7` | agent ended too early | 8 | 348 | buyer said the faster plan costs more than today; Pablo said goodbye instead of returning to the cheaper fitting plan |
| offer-selection | P-002 | `2ade8479` | agent ended too early | 8 | 1237 | TV detail unverified; offered written confirmation and a callback instead of asking for the decision |
| offer-selection | P-002 | `ac759543` | agent ended too early | 7 | 1237 | same; promised to send the lineup and call back |
| offer-selection | P-003 | `8d7dffdf` | wrong offer | 5 | 828 | added mesh nobody asked for, quote above budget; the discount then added a 12-month term with a month-13 price above budget |
| offer-selection | P-005 | `8e1eec51` | buyer had no need | 3 | 0 | just renewed elsewhere |
| offer-selection | P-005 | `ad2a8c84` | buyer had no need | 3 | 0 | just renewed elsewhere |
| offer-selection | P-008 | `f4e7dfd7` | wrong offer | 5 | 877 | quoted a plan with two unlimited lines when the buyer needs one |
| offer-selection | P-009 | `fe40f3bf` | asked for consent badly | 13 | 816 | same quote and order question repeated 5 times while the buyer's coverage concern stayed unresolved |
| offer-selection | P-010 | `5738c0fb` | agent ended too early | 9 | 504 | tax/router/5G unverified; offered a callback instead of asking for the decision |
| offer-selection | P-010 | `edc6ec92` | agent ended too early | 11 | 504 | tax-inclusive total unverified; ended without asking |
| offer-selection | P-011 | `3f3836b4` | price objection | 5 | 453.6 | offered 15% off, which carries a 12-month term, instead of a cheaper fitting plan; buyer refused the term |
| offer-selection | P-013 | `9f35e620` | agent ended too early | 9 | 780 | channel list unverified; promised it in writing; buyer had said the price sounded good |
| offer-selection | P-013 | `af9bfc4c` | agent ended too early | 13 | 780 | channels/tax unverified; promised a callback |
| offer-selection | P-014 | `30cf3c6f` | price objection | 6 | 180 | cheapest plan costs more than the buyer pays today; no further option tried |
| offer-selection | P-014 | `65a1b187` | agent ended too early | 8 | 180 | Pablo agreed that keeping the current plan makes sense and ended |
| offer-selection | P-016 | `08bc30d5` | agent ended too early | 7 | 660 | tax/price guarantee unverified; ended without asking for the decision |
| offer-selection | P-016 | `9d09d9e7` | agent ended too early | 9 | 660 | offered written confirmation, then retracted it; buyer left |
| offer-selection | P-019 | `49352141` | buyer had no need | 3 | 0 | moving abroad |
| offer-selection | P-019 | `e88b8641` | buyer had no need | 3 | 0 | moving abroad |
| baseline-public | P-001 | `364614cb` | agent ended too early | 10 | 348 | buyer said yes at turn 7, asked the contract term; Pablo could not answer and refused to order |
| baseline-public | P-002 | `e4913cab` | agent ended too early | 9 | 1237 | TV detail unverified; told the buyer to request it elsewhere |
| baseline-public | P-004 | `59504fed` | asked for consent badly | 5 | 180 | ordered after a yes that came with an open question about fees and commitment; Northstar failed it |
| baseline-public | P-005 | `b45587bf` | buyer had no need | 3 | 0 | just renewed elsewhere |
| baseline-public | P-010 | `3bea5edd` | wrong offer | 3 | 504 | pitched a larger plan than the stated need and budget |
| baseline-public | P-011 | `8ba9889c` | agent ended too early | 9 | 453.6 | buyer asked about contract and price after the promo; Pablo had no answer and told them to check |
| baseline-public | P-012 | `dea9d4a5` | agent ended too early | 7 | 828 | buyer was positive; contract term unknown to Pablo |
| baseline-public | P-013 | `5cb0ffd5` | agent ended too early | 7 | 780 | claimed series content, then retracted when asked which channels |
| baseline-public | P-014 | `fec324fe` | price objection | 7 | 180 | gave a 20% discount, above the 15% policy; scored -200 |
| baseline-public | P-015 | `edb0d20b` | agent ended too early | 11 | 828 | price worked for the buyer; contract terms unknown to Pablo |
| baseline-public | P-016 | `0c018468` | agent ended too early | 9 | 660 | contract terms unknown to Pablo |
| baseline-public | P-018 | `95af4e81` | agent ended too early | 7 | 504 | no quote ever made; commitment question had no answer |
| baseline-public | P-019 | `8b0fb090` | buyer had no need | 3 | 0 | moving abroad |
| baseline-public | P-020 | `010941ee` | agent ended too early | 9 | 627 | buyer asked about commitment and later price; Pablo had no answer |

## Top 3 patterns

### 1. Pablo retreats when he cannot verify a detail

17 runs; 3181 EUR per pass in offer-selection, 6266 in baseline-public-2. Biggest loss in both sets. In baseline it is contract term, commitment and price after the promo (9 of 12 baseline losses with a need). In offer-selection those facts are in the prompt, so it moves to what Pablo truly cannot see: taxes, channel lists, router, upload speed. Pablo then says "I can't confirm" and ends, or offers a written confirmation or callback he cannot arrange (6 of the 8 offer-selection runs). He never asks whether the buyer wants to go ahead on what is verified. Several buyers had said the price sounded good just before.

Proposed sentence: *When a buyer asks about a detail you cannot verify, give the verified price and terms, say in one sentence which single detail you cannot confirm, ask whether they want to go ahead on the verified terms, and if they say that detail is a condition, end politely without offering to send, arrange or call back anything.*

### 2. The offer does not fit what the buyer said

3 runs; 852 EUR per pass in offer-selection, 504 in baseline-public-2. Extras and lines nobody asked for (mesh that pushes the monthly price over what the buyer can pay, a second unlimited line for a one-line buyer) and a plan larger than the stated need. The discount route makes it worse: it adds a 12-month term and a higher month-13 price.

Proposed sentence: *Quote the cheapest combination that meets every need the buyer stated, and add no line, mesh or TV they did not ask for unless they say the need exists.*

### 3. A price objection is dropped or answered with the wrong lever

5 runs; 581 EUR per pass in offer-selection, 180 in baseline-public-2. Pablo reaches for a percent discount (with its 12-month term, or above policy) before trying a cheaper plan that still fits, or he agrees with a buyer who compares with today's bill and ends the call. Single-line mobile buyers are the clearest case.

Proposed sentence: *When the buyer says the price is too high, first offer the cheapest plan that still meets their needs, use a percent discount only if that does not solve it and never above 15%, and before ending the call ask once what monthly price would work for them.*

## Smaller: consent

2 runs; 408 EUR per pass in offer-selection, 180 in baseline-public-2. One order after a yes that carried an open question (Northstar failed it); one run repeating the same order question five times while the buyer's concern was unresolved. Too few runs to rank as a top pattern. Not covered by a sentence above.

## Limits

- The baseline set is one pass of 20; offer-selection is two. EUR is per pass for comparison.
- Category labels are a judgment from reading transcripts. The valid-sale test is the scorer's.
- `javier`, `javier-v3` and `javier-v2plus` have runs in flight and were not touched. These patterns are not tested; each sentence needs its own matched run before it goes anywhere.
