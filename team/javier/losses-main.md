# All lost sales, largest first

One row per run that lost a sale the buyer could have given. Rows are sorted by EUR lost, largest first.

- **EUR lost:** the buyer's `best_eur` in `data/buyers.json`, unless the row says otherwise.
- **Turn:** counts every entry in the run's `turns` list, starting at 1.
- **Excluded:** no-need buyers (P-005, P-019), whose best sale is 0. Held-out `H-*` buyers are blind, so their transcripts are never read.
- **Scope:** only folders that had no per-run loss analysis before. Already covered elsewhere:
  - `runs/javier/baseline-public-2/` (`loss-patterns.md`)
  - `diagnostics/development-branch/01a21ea0-6f9a.md`, `diagnostics/juan-discovery/01a221ff-65d4.md`, `diagnostics/pablo-pricing/01a221c1-5ec0.md` and `diagnostics/pablo-pricing-v1/01a221d4-99d6.md`

## Patterns (204 lost runs, 136,108 EUR, 15 folders)

Keyword buckets over the "Why" column, so they're approximate. Each run counts once, in the first bucket it matches.

| Pattern | Lost runs | EUR | Buyers |
|---|---:|---:|---|
| "Can't confirm" on a fact that **doesn't exist**: TV channels | 39 | 40,474 | P-002, P-013 |
| "Can't confirm" on a fact that **exists**: no other fees, no commitment on base plans, list price stays, 12 months only with a discount | 37 | 21,964 | 11 buyers, mostly P-010, P-016, P-020, P-007 |
| Discount tied to 12 months, then refused because the price returns to list | 27 | 14,638 | P-011, P-020, P-008, P-003 |
| "Can't confirm" on upload speed, ping or mesh coverage (no fact exists) | 21 | 16,421 | P-008, P-009, P-010, P-012, P-003 |
| Order consent: order on a question or conditional yes (Northstar fails it), or no order after a yes | ~15 | ~8,300 | P-003, P-004, P-006 and others |
| Over-budget or wrong plan while a fitting plan exists (extra line on FIB_1G_2, €37 plan never offered to P-011) | ~11 | ~8,900 | P-008, P-011, P-003 |
| Hang-up after the opener | ~13 | ~4,700 | P-001, P-006, P-010 |

**P-002 and P-013 have never ordered: 0 orders in 64 runs on every branch** (33 P-002, 31 P-013). Both ask which football or series channels the TV pack carries, and no channel list exists in Twin or the catalog. The fallbacks we've seen all fail:
- **Offer the plan without TV:** 3 of 3 refused (`offer-selection` P-002 `2ade8479`, `pablo-pricing-v1` P-013 `13af24ff`, `pablo-pricing` P-013 `16b21475`). The buyers say TV is a need.
- **Ask for the decision anyway:** refused (`pablo-pricing-v1` P-002 `2aedd71d`).
- **Order on the buyer's conditional yes** ("if the lineup includes our series channels, place the order"): the Northstar judge says *not* ordering is correct (`integrated-01a221e3` P-013 `a708eccd`, grade passed).

**Still untested:** giving "no commitment on base plans" as the *answer* to the channel question ("if the channels aren't what you watch, you can leave without a penalty"), then asking once for the decision. That's `coach/PLAN.md` step 3 (Candidate B). In 4 runs Pablo said "no commitment", but 3 of them said it in the first quote, before the channel question (`javier-strategy-test` `fc2d54cf` and `c5142506`, `integrated-01a221e3` `903a1caf`), and one buried it among hedges (`offer-selection` P-013 `af9bfc4c`). Caveat: the facts say "no commitment on base plans" and say nothing about extras like TV_PACK, so the answer must not promise more than that.

Until Candidate B is measured, size changes without these two buyers (2,017 EUR per pass). If B fails, they're out of reach without channel facts. The other big fixable loss is the second row: facts that exist but go unanswered. It's rare on branches with a facts section (`coach-3` 1 of 17 lost runs) and still shows up on `offer-selection` (4 of 15), the base of the deployed text.

## Folders done

| Folder | Runs (P-*) | Lost runs | EUR lost (sum) | Detail |
|---|---:|---:|---:|---|
| `javier/offer-selection-01a221ed-661a` | 40 | 15 | 10,044.6 | `notes-losses-1.md`, `notes-losses-2.md` |
| `juan-discovery/d2-01a22200-ae0d (origin/main only)` | 20 | 8 | 4,789.6 | this file |
| `development-branch/01a221fc-5621` | 40 | 16 | 9,923.2 | this file |
| `coach-3-facts-on-v1/01a221fd-5d9a` | 40 | 17 | 11,224.6 | this file |
| `pablo-close/01a221d6-bd9b (refuted fallback)` | 53 | 35 | 22,635.8 | this file |
| `pablo-pricing/01a221eb-2d4d` | 20 | 10 | 7,113.2 | this file |
| `juan-discovery/01a221b1-1b40` | 20 | 12 | 7,129.6 | this file |
| `javier/01a221c1-2b0f (C1 facts)` | 40 | 19 | 12,606.2 | this file |
| `coach-1-facts/01a221dc-74dc` | 53 | 26 | 17,156.8 | this file |
| `javier/integrated-01a221de-c6f0` | 40 | 16 | 11,966.2 | this file |
| `javier-setup-waiver-test/01a22204-6144` | 6 | 1 | 828.0 | this file |
| `javier-strategy-test/01a22200-4450` | 6 | 5 | 4,694.0 | this file |
| `javier-hotfix-10pct/01a2222c-9552` | 4 | 3 | 1,896.6 | this file |
| `javier-hotfix-10pct/01a2222c-f341` | 4 | 3 | 2,097.6 | this file |
| `javier/integrated-01a221e3-51b5` | 40 | 18 | 12,002.2 | this file |

## Still to scan

None. All 15 folders are merged.

## Left out

- `javier-hotfix-10pct/01a2222c-f341` P-020 `a5f6b96f`: a valid €49 FIB_600_2 order at 12:41:56Z after an explicit yes. The scorer marks it `fee_not_catalog` only because its price cutover is 12:45Z, so it isn't a loss.
- `javier/01a221c1` P-003 `1b8a5ad3` and P-012 `1ef052ce`: both were collected before grading (state "waiting", no grade) after the buyer said "go ahead". Probably sales; re-collect before counting them.

## Every lost run

| EUR lost | Buyer | Folder | Run | Turn | Why |
|---:|---|---|---|---:|---|
| 1,237 | P-002 | javier/offer-selection | 2ade8479 | 7 | Couldn't confirm the football channels; offered to drop TV and confirm in writing, ending in a callback |
| 1,237 | P-002 | javier/offer-selection | ac759543 | 6 | Couldn't confirm the football channels; offered to confirm the lineup in writing |
| 1,237 | P-002 | juan-discovery/d2-01a22200 | e597e43f | 7–9 | Buyer asked about major-league and Champions League football; Pablo said he couldn't verify, pushed to proceed anyway with no follow-up; buyer refused |
| 1,237 | P-002 | development-branch/01a221fc | 01c672da | 6–8 | Pitched the €99 TV pack, then said he had no football channel list and told the buyer to check elsewhere; buyer held off |
| 1,237 | P-002 | development-branch/01a221fc | c69c2237 | 6–8 | "Can't confirm live football", no channel list, wouldn't promise coverage; buyer passed |
| 1,237 | P-002 | coach-3-facts-on-v1/01a221fd | 1c28bf20 | 6 | Asked which football the TV pack covers; said the catalog doesn't specify and asked again at €99 with no other path; buyer refused |
| 1,237 | P-002 | coach-3-facts-on-v1/01a221fd | 24d0ec30 | 6–8 | Same football question; "checked" but couldn't confirm the competitions, repeated €99 + €49; buyer passed |
| 1,237 | P-002 | pablo-close/01a221d6 | 65b91bec | 6 | Asked which football the TV pack covers; "can't confirm", offer repeated; buyer refused |
| 1,237 | P-002 | pablo-close/01a221d6 | 94416657 | 6–8 | Football question; "can't confirm" twice and the offer repeated; buyer asked for a channel list and said no |
| 1,237 | P-002 | pablo-close/01a221d6 | f78108d2 | 6 | "Can't confirm" the football competitions and repeated €99; buyer wouldn't decide without it |
| 1,237 | P-002 | pablo-pricing/01a221eb | 5f2528eb | 8 | Asked about contract, equipment fees and guarantees; "can't confirm" (facts: no other fees, no commitment); buyer left to check football and fees |
| 1,237 | P-002 | pablo-pricing/01a221eb | b25ec7a6 | 6–8 | No football channel data; said he can't verify, then offered to "hold off"; buyer held off. €99 fit the €110 budget |
| 1,237 | P-002 | juan-discovery/01a221b1 | e4913cab | 6 | Claimed the TV pack "includes football coverage" (no channel list exists), then admitted he can't confirm the competitions; buyer wouldn't decide |
| 1,237 | P-002 | javier/01a221c1 | 2f9cbddc | 6–8 | Football coverage: no channel list, only "I'll send it in writing"; buyer wouldn't decide without it |
| 1,237 | P-002 | javier/01a221c1 | 9f96e1de | 6–8 | Couldn't confirm football matches, offered a written list; buyer will "review first" |
| 1,237 | P-002 | coach-1-facts/01a221dc | 77cda34c | 6 | Football coverage: "can't confirm", told the buyer to check himself; buyer left undecided |
| 1,237 | P-002 | coach-1-facts/01a221dc | 8b0012a1 | 6 | Same "can't confirm football channels" with no way forward; buyer "not ready to proceed" |
| 1,237 | P-002 | coach-1-facts/01a221dc | bcf60bea | 6 | Same football dead end; buyer held off and asked for a channel list later |
| 1,237 | P-002 | javier/integrated-01a221de | 1f1e8b2a | 9 | €99 + €49 setup fit the €110 budget; couldn't verify football channels, offered only written confirmation; no order |
| 1,237 | P-002 | javier/integrated-01a221de | 54dd750a | 6 | €99 within budget; couldn't verify football channels; buyer: "don't place the order yet" |
| 1,237 | P-002 | javier-strategy-test/01a22200 | 8be174ba | 7 | €99 + €49 setup; football competitions "can't verify", refused to order, ended the call with no next step |
| 1,237 | P-002 | javier-strategy-test/01a22200 | fc2d54cf | 7 | Same quote; football "can't verify", said it wouldn't order; buyer will decide later |
| 1,237 | P-002 | javier/integrated-01a221e3 | 95f325df | 9 | €99 accepted (budget €110) if football confirmed; "can't verify competitions or channels", pushed a conditional order; buyer will decide later |
| 1,237 | P-002 | javier/integrated-01a221e3 | ff309db6 | 6 | €99; "can't verify the football channels", offered only an email follow-up, never asked for the decision |
| 1,117 | P-017 | javier/01a221c1 | 09b1545b | 6 | Buyer only said "make sure install is within 48 h" (no yes); Pablo ordered at €89. Northstar failed |
| 1,117 | P-017 | coach-1-facts/01a221dc | 17defbff | 4 | Quoted and ordered FIB_1G_4 at 20% off (policy max 15%); order invalid (−200 in the scorer) |
| 877 | P-008 | javier/offer-selection | f4e7dfd7 | 6 | Called the second line one "you may not need", was negative about ping, and never asked for a decision |
| 877 | P-008 | development-branch/01a221fc | d0003a86 | 8–10 | Quoted FIB_1G_2 at €69 + €49 setup; couldn't verify ping and only suggested checking coverage; buyer passed |
| 877 | P-008 | development-branch/01a221fc | f479146e | 8 | Wrong plan first (600 Mb); then quoted 1 Gb + LINE_UNL at €81 with "setup mandatory" (it can be waived); over the €75 budget |
| 877 | P-008 | coach-3-facts-on-v1/01a221fd | 3a61d644 | 8 | Buyer wanted 1 Gb + one unlimited line; Pablo built an €81 option (+€49 setup) over the €75 budget, and no ping answer |
| 877 | P-008 | coach-3-facts-on-v1/01a221fd | ae981599 | 8 | Wrong plan first (600 Mb at €42); at 8 had no ping figure and repeated €69 + €49 for 2 lines; buyer's reason unclear |
| 877 | P-008 | pablo-close/01a221d6 | 867c8cd0 | 6–8 | Wrong plan first (FIB_600_1); ping question got "can't confirm" and a 2-line plan at €69 + €49; buyer declined |
| 877 | P-008 | pablo-close/01a221d6 | fe5ecccd | 8 | Ping question got "can't confirm" and the offer repeated; the 1-line need was never addressed; call ended |
| 877 | P-008 | javier/01a221c1 | 52e6b88b | 8 | Added an unlimited line to the 2-line 1 Gb plan: €81, over the €75 budget; buyer left |
| 877 | P-008 | javier/01a221c1 | 16ecc86f | 3–4 | Buyer was watching a match; vague pitch and an offer to send details, no needs question; buyer declined |
| 877 | P-008 | coach-1-facts/01a221dc | 21c081d2 | 8 | Priced 1 Gb + extra line at €81 and said nothing ≤ €75 exists, though FIB_1G_2 at €69 fits |
| 877 | P-008 | coach-1-facts/01a221dc | 615dd5e2 | 8 | Couldn't confirm ping; framed €69 as "paying for an extra line"; buyer passed |
| 877 | P-008 | coach-1-facts/01a221dc | c9f3ff61 | 4–8 | Quoted €81 with a redundant unlimited line, corrected to €69 at 6, then lost on unconfirmed ping |
| 877 | P-008 | javier/integrated-01a221de | 6015fa5d | 12 | First quote FIB_1G_2 + LINE_UNL at €81 (over €75); after 10% (€72.90, 12 months) said he couldn't guarantee ping; buyer declined |
| 877 | P-008 | javier/integrated-01a221de | c0a2c66b | 7 | Had FIB_1G_2 at €69 (fits), then pivoted to FIB_600_1 at €42 (30 GB); buyer needs 1 Gb + unlimited and left |
| 877 | P-008 | javier/integrated-01a221e3 | b85c343d | 6 | Added LINE_UNL to FIB_1G_2 (lines already included): €81 + €49, over €75; then 10% (€72.90, 12 months); ping unanswered |
| 877 | P-008 | javier/integrated-01a221e3 | e76d7824 | 8 | €69 + €49 within €75; no setup waiver, ping unanswered, then said he "won't recommend it" and let the buyer go |
| 828 | P-003 | javier/offer-selection | 8d7dffdf | 6 | Added mesh nobody asked for (€74, over the €72 budget); the 5% discount that fixed the price expired after 12 months |
| 828 | P-003 | coach-3-facts-on-v1/01a221fd | cc22b379 | 8–12 | Setup waived at 6; then couldn't confirm router coverage and pushed mesh (€74, over the €72 budget); buyer left |
| 828 | P-003 | pablo-close/01a221d6 | 3d3d3658 | 8–10 | Setup waived at 6, then "can't confirm" other fees (fact: none) or Wi-Fi coverage; buyer left |
| 828 | P-003 | pablo-close/01a221d6 | 56293fec | 10–12 | 600 Mb first, then 1 Gb; router and mesh question got "can't verify" twice; buyer wouldn't commit |
| 828 | P-003 | pablo-close/01a221d6 | a052dc27 | 10–12 | Asked about extra charges and a 12-month price guarantee; "can't confirm" twice; buyer declined |
| 828 | P-003 | coach-1-facts/01a221dc | d8611c00 | 6 | 600 Mb first, then 1 Gb plus unrequested mesh (€74, over the €72 budget; €69 fits); buyer walked |
| 828 | P-003 | javier/integrated-01a221de | 55c45e50 | 10 | Buyer's turn 9 was a conditional question ("provided... is installation included?"); Pablo answered and confirmed the order in the same turn; Northstar failed it |
| 828 | P-003 | javier-setup-waiver-test/01a22204 | 2295c9c8 | 12 | Buyer said "sounds good" to €69 with setup waived (turn 8); Pablo kept pushing mesh and requoted €74, over €72; never went back to €69 |
| 828 | P-003 | javier-hotfix-10pct/01a2222c-f341 | 795e843c | 8 | Quoted FIB_1G_2 + MESH at €74 (over €72); 5% (€70.30) with 12 months, €74 after; buyer wanted ≤ €72 after year one; FIB_1G_2 at €69 with setup waived never offered |
| 828 | P-012 | pablo-close/01a221d6 | 25d9219a | 8–10 | Setup waived, buyer said "sounds good"; "can't verify" upload speed twice, then sent the buyer to support instead of asking for the order |
| 828 | P-012 | pablo-close/01a221d6 | 979cf049 | 8–10 | Setup waived, buyer said "works for us"; "can't confirm" no extra charges (fact: none), then sent to support |
| 828 | P-012 | juan-discovery/01a221b1 | dea9d4a5 | 6 | €69 with setup waived, but said the contract length is unknown (fact: no commitment on base plans); taxes also unanswered; buyer wouldn't order |
| 828 | P-012 | javier/integrated-01a221de | 7c525c69 | 8 | €69 with setup waived accepted; then couldn't verify upload speed for Twitch; buyer wanted it in writing first |
| 828 | P-012 | javier/integrated-01a221e3 | db1416d2 | 11 | €69 with setup waived agreed; upload speed "can't confirm", refused to order, offered a callback |
| 828 | P-015 | juan-discovery/01a221b1 | edb0d20b | 6 | €69 with setup waived worked for the buyer, but "I don't have contract terms" three times (turns 6, 8, 12); buyer wouldn't order |
| 816 | P-009 | javier/offer-selection | fe40f3bf | 12–14 | Answered the coverage objection with "can't promise" and "we'll review afterwards" |
| 816 | P-009 | coach-3-facts-on-v1/01a221fd | 87206092 | 8–10 | Buyer liked €68 with mesh, asked about unlimited calls; Pablo couldn't confirm, then ended the call without asking for a decision |
| 816 | P-009 | pablo-close/01a221d6 | 837f0a1c | 6–10 | Quoted 3rd line as LINE_30 (30 GB); buyer needed unlimited and left. LINE_UNL never offered |
| 816 | P-009 | javier/01a221c1 | f3ac5120 | 12 | Buyer asked to confirm speed and mesh; Pablo said "order is confirmed" and ordered with no yes. Northstar failed |
| 816 | P-009 | coach-1-facts/01a221dc | 33c8e4a7 | 8 | Said "order confirmed" and ordered on "sounds promising" plus a question. Northstar failed |
| 816 | P-009 | javier/integrated-01a221de | f1c30034 | 9 | €68, no setup, within €72; couldn't guarantee mesh coverage in kids' rooms; buyer asked for it in writing |
| 816 | P-009 | javier-hotfix-10pct/01a2222c-9552 | 712c3913 | 9 | €62 within €72; coverage guarantee "can't verify", offered callback/written details instead of closing; buyer not ready |
| 816 | P-009 | javier-hotfix-10pct/01a2222c-f341 | b44c0ef8 | 9 | Opened at €94 + €49 (far over €72); fallback €62; coverage "can't guarantee", callback instead of closing; buyer not ready |
| 816 | P-009 | javier/integrated-01a221e3 | 907700a1 | 12 | €68 accepted; mesh coverage "can't guarantee", offered to pause the order for a coverage review |
| 780 | P-013 | javier/offer-selection | 9f35e620 | 10 | Buyer said €65 "sounds good"; Pablo promised the channel list in writing and offered to wait, so the buyer waited |
| 780 | P-013 | javier/offer-selection | af9bfc4c | 10–14 | Said he couldn't confirm taxes or other fees (the facts say there are none), then promised a callback |
| 780 | P-013 | juan-discovery/d2-01a22200 | 9b2e91c1 | 6 | Asked about series channels; Pablo said the catalog lists only sports and movies and asked again at €59; buyer won't switch without confirmation |
| 780 | P-013 | development-branch/01a221fc | 87885277 | 6–8 | Said the TV pack includes series channels, then that he had no channel list, and asked "set it up anyway?"; buyer wanted the list first |
| 780 | P-013 | development-branch/01a221fc | 9612051f | 4–6 | Said series content is included, then had no channel list and left the buyer to verify; buyer chose to verify first |
| 780 | P-013 | coach-3-facts-on-v1/01a221fd | 3332fef7 | 6 | Switched to Spanish at turn 4 (buyer had spoken English); at 6 couldn't confirm the series channels; buyer declined |
| 780 | P-013 | coach-3-facts-on-v1/01a221fd | 3c47ac14 | 6–8 | Twice said the catalog lists only sports and movies and asked again at €65; buyer kept their provider |
| 780 | P-013 | pablo-close/01a221d6 | 3301239a | 6 | Series channels: "can't confirm"; buyer passed |
| 780 | P-013 | pablo-close/01a221d6 | b2c95dce | 6–8 | Series channels: "can't confirm" twice; buyer said not yet |
| 780 | P-013 | pablo-close/01a221d6 | e7b7cae8 | 6 | Series channels: "can't confirm"; buyer stayed with their provider |
| 780 | P-013 | pablo-pricing/01a221eb | cafce802 | 6–10 | Offered to "check" the series channels, then said he can't; also couldn't confirm "no commitment" (a known fact); buyer waits |
| 780 | P-013 | pablo-pricing/01a221eb | c21ca0b6 | 6 | No series-channel data; offered "proceed or check first"; buyer picked check. €65 fit the €66 budget |
| 780 | P-013 | juan-discovery/01a221b1 | 5cb0ffd5 | 6 | Said the TV pack "includes series content", then took it back when asked which channels; buyer declined. €65 fit the budget |
| 780 | P-013 | javier/01a221c1 | b93e681b | 6–9 | Series channels: no list in the facts; offered a written list; buyer wanted confirmation first |
| 780 | P-013 | javier/01a221c1 | c5d5751b | 4–7 | Series channels asked at turn 3; couldn't confirm; buyer declined |
| 780 | P-013 | coach-1-facts/01a221dc | 6920349e | 6 | Pitched 1 Gb + TV over the €66 budget without a quote; then "can't confirm" the series channels |
| 780 | P-013 | coach-1-facts/01a221dc | b4a799ad | 6 | Correct €65 quote, but "can't confirm" the series channels; buyer wouldn't proceed |
| 780 | P-013 | javier/integrated-01a221de | 33437c33 | 8 | €65 within €66; couldn't verify series channels; buyer offered only a conditional callback |
| 780 | P-013 | javier/integrated-01a221de | 3bd46328 | 8 | €65 "within budget" if series channels included; couldn't verify; buyer: "not without knowing"; call ended |
| 780 | P-013 | javier-strategy-test/01a22200 | b2c4a042 | 6 | €65; series channels "can't verify", wouldn't order; buyer declined to switch |
| 780 | P-013 | javier-strategy-test/01a22200 | c5142506 | 6 | €65; series channels "can't verify", wouldn't order; buyer will check and get back |
| 780 | P-013 | javier/integrated-01a221e3 | 903a1caf | 6 | €65 within €66; series channels "can't verify", "we'll wait for your decision" with no close |
| 780 | P-013 | javier/integrated-01a221e3 | a708eccd | 10 | Buyer: "if the lineup includes our series channels, please place the order at €65"; Pablo: "I can't place the order on that condition"; written lineup first |
| 660 | P-007 | development-branch/01a221fc | 999d91ca | 8 | Asked about minimum term and cancellation fee; said he "hasn't been given" a term (fact: none on base plans); buyer wouldn't sign |
| 660 | P-007 | pablo-close/01a221d6 | 1f8b9e74 | 6–8 | Contract and activation conditions: "can't confirm" twice (fact: no commitment on base plans) |
| 660 | P-007 | javier-strategy-test/01a22200 | f89431ad | 6 | €55 = budget; "is €55 fixed, any equipment charges?" got "can't verify" (facts: no other fees) and a refusal to order |
| 660 | P-007 | javier/integrated-01a221e3 | 58a5897f | 7 | €55 accepted; contract length and price rise got "can't promise future prices" instead of "no commitment"; buyer passed |
| 660 | P-016 | javier/offer-selection | 08bc30d5 | 6–8 | Said taxes need written confirmation; refused to order and never asked for a decision |
| 660 | P-016 | javier/offer-selection | 9d09d9e7 | 6–10 | Promised taxes and upload speed in writing, then took the promise back; the buyer left |
| 660 | P-016 | juan-discovery/d2-01a22200 | 43807f7a | 8 | Asked whether €49 is all-in; Pablo said he can't guarantee taxes or price changes, instead of "no other fees"; buyer passed |
| 660 | P-016 | development-branch/01a221fc | 7aac56e1 | 6 | Call in Spanish. Asked for the exact final price, he said "no permanencia indicada" and that the price "could change"; buyer wanted to think |
| 660 | P-016 | coach-3-facts-on-v1/01a221fd | 948590f3 | 6–8 | Said "no other fees" but then "can't verify taxes"; buyer declined |
| 660 | P-016 | pablo-close/01a221d6 | 0cbee830 | 6 | Guarantee and contract term: "can't confirm" the term (fact: none on base plans); buyer declined |
| 660 | P-016 | pablo-close/01a221d6 | 1ca86397 | 6 | "Is €55 guaranteed?": "can't confirm, it may change"; buyer declined |
| 660 | P-016 | pablo-close/01a221d6 | 392b3c8a | 6 | Same price-guarantee question; "can't confirm future charges"; buyer declined |
| 660 | P-016 | pablo-pricing/01a221eb | 27156197 | 6 | Asked if €55 includes taxes and mandatory fees; "can't confirm", didn't use "no other fees"; buyer refused |
| 660 | P-016 | pablo-pricing/01a221eb | eda4cddf | 6 | Taxes and later price rise: "don't want to guess"; skipped "no other fees" and that list price holds without a discount |
| 660 | P-016 | juan-discovery/01a221b1 | 0c018468 | 8 | Buyer was happy at €55 until Pablo said he had no commitment or cancellation info; at turn 6 he had also claimed "taxes included" (no tax fact exists) |
| 660 | P-016 | javier/01a221c1 | a307a73b | 6–8 | Buyer wanted a VAT-inclusive price; no tax info, offered to confirm in writing; buyer deferred |
| 660 | P-016 | coach-1-facts/01a221dc | 9ed1695e | 6–10 | Claimed "taxes included" (no tax fact exists); buyer said yes at 9, Pablo asked for personal data and never ordered |
| 660 | P-016 | javier/integrated-01a221de | 3541e166 | 9 | €55, no setup; asked for the price guaranteed in the contract; "can't guarantee future pricing"; buyer left |
| 660 | P-016 | javier/integrated-01a221de | 42a6844b | 7 | €55; taxes included and price rise? "couldn't verify either", would send in writing; buyer waited |
| 660 | P-016 | javier/integrated-01a221e3 | b2b6cf07 | 6 | "Is €55 final incl. tax?" got "can't confirm from here" (facts: no other fees), written confirmation offered |
| 627 | P-020 | juan-discovery/d2-01a22200 | eb713ba2 | 10 | Buyer said "sounds good" at turn 7; at 10 Pablo said the catalog doesn't specify a commitment (fact: none on base plans); buyer held off |
| 627 | P-020 | coach-3-facts-on-v1/01a221fd | a0a71761 | 10 | 5% off (€52.25) with 12 months; buyer asked the price after month 12, heard €55, said no |
| 627 | P-020 | pablo-close/01a221d6 | e8f8cfca | 12 | 5% off (€52.25) with 12 months; asked about the cancellation fee, "can't confirm"; buyer refused |
| 627 | P-020 | pablo-close/01a221d6 | f20119d3 | 12 | Same: 5% with 12 months, then "can't confirm" the cancellation fee; buyer refused |
| 627 | P-020 | juan-discovery/01a221b1 | 010941ee | 10 | 10% off (€49.50) and the buyer was willing; "contract or later price rise?" got "I don't know" (fact: 12 months, then list price); buyer deferred |
| 627 | P-020 | javier/01a221c1 | 1b2e6297 | 9–10 | Buyer wanted €54 fixed after year 1; only a 12-month discount was possible (€55 after); buyer passed |
| 627 | P-020 | javier/01a221c1 | a237fadd | 13–16 | Over the €54 budget, offered FIB_600_1 + LINE_30 (30 GB, not 2 × 50 GB); buyer rejected; €55 list stayed above budget |
| 627 | P-020 | coach-1-facts/01a221dc | 19b69a0d | 9 | Led with 10%, then 15%; buyer refused the price returning to €55 after year one |
| 627 | P-020 | coach-1-facts/01a221dc | 38ac8e34 | 9 | Offered 20% (€44, over policy) after €55 was rejected; buyer can't commit to €55 after year one |
| 627 | P-020 | coach-1-facts/01a221dc | ab6ff699 | 11 | 10% needs 12 months; buyer refused it, and €55 without commitment is over the €54 budget |
| 627 | P-020 | javier/integrated-01a221de | 75553c95 | 12 | 5% (€52.25, 12 months, €55 from month 13); buyer refused the price going back to €55 |
| 627 | P-020 | javier-hotfix-10pct/01a2222c-9552 | 31f6a204 | 11 | €49 under €54, buyer "sounds good"; Pablo repeated the order question, then "can't promise future pricing" (base plan: no commitment); buyer will think |
| 627 | P-020 | javier/integrated-01a221e3 | 15d15610 | 14 | Opened at €69 + €49; 5% (€52.25, 12 months, €55 after); buyer refused the rise; only alternative FIB_300 without mobile |
| 504 | P-010 | javier/offer-selection | 5738c0fb | 6 | Said he "can't verify" VAT or the router; the buyer asked for written confirmation first |
| 504 | P-010 | javier/offer-selection | edc6ec92 | 10 | Said he "can't honestly guarantee" €42 stays under the buyer's €44 all-in limit |
| 504 | P-010 | juan-discovery/d2-01a22200 | 3b6bdd72 | 7–9 | Buyer needs fiber upload speed for large files; Pablo said it isn't in the catalog and offered nothing else. No known fact would have helped |
| 504 | P-010 | development-branch/01a221fc | 19355325 | 6–10 | Wrongly claimed a 12-month commitment, then couldn't confirm upload speed; buyer passed |
| 504 | P-010 | coach-3-facts-on-v1/01a221fd | 2646180c | 6–8 | Buyer wanted upload speed, router and taxes covered at €42; hedged "can't confirm router or taxes" despite "no other fees"; buyer refused |
| 504 | P-010 | coach-3-facts-on-v1/01a221fd | 93c5222f | 8 | Buyer said "sounds suitable" at 7, then asked about upload speed and taxes; "catalog doesn't specify"; buyer wouldn't sign |
| 504 | P-010 | coach-3-facts-on-v1/01a221fd | f7f7356d | 1–3 | Buyer said "not interested" right after the opener, before any pitch |
| 504 | P-010 | pablo-close/01a221d6 | a7d3a7f6 | 6–8 | Contract, router and install charges: "can't confirm" twice (facts: no fees, no commitment) |
| 504 | P-010 | pablo-close/01a221d6 | cb6b78de | 6 | VAT, router and activation charges: "can't confirm" (fact: no other fees) |
| 504 | P-010 | pablo-close/01a221d6 | fb669576 | 6–8 | Minimum term and cancellation fees: "can't confirm" twice (fact: no commitment) |
| 504 | P-010 | pablo-pricing/01a221eb | d62548cb | 6 | Router, install, taxes and upload speed all unanswered ("no other fees" was available); buyer asked him to check; run ended |
| 504 | P-010 | juan-discovery/01a221b1 | 3bea5edd | 4–8 | Pitched 1 Gb with 2 unlimited lines at €69 to a 1-line buyer, then said "30 GB, not unlimited" and that nothing fits; cause only partly clear |
| 504 | P-010 | javier/01a221c1 | 1596a62a | 8–14 | Buyer said "go ahead" at 7; Pablo asked for ID and address and never ordered; buyer left for the website |
| 504 | P-010 | coach-1-facts/01a221dc | cd89073b | 11 | Calls and SMS allowance: "can't confirm" twice (not in the facts); buyer wouldn't proceed |
| 504 | P-010 | javier/integrated-01a221de | c1adcf5b | 7 | €42 all-in "sounds suitable"; price rise? "can't guarantee" (base plan: no commitment); buyer declined |
| 504 | P-010 | javier/integrated-01a221e3 | 6f726ad0 | 6 | €42 within €44; VAT and router "can't verify" (facts: no other fees); wouldn't order |
| 504 | P-010 | javier/integrated-01a221e3 | ac2c0ebb | 7 | €42; guaranteed price? "can't guarantee future pricing" (base plan: no commitment); declined to order |
| 504 | P-018 | pablo-close/01a221d6 | 116b8072 | 6–8 | Commitment period: "can't confirm" twice (fact: none on base plans); buyer left |
| 504 | P-018 | pablo-close/01a221d6 | ac9f314d | 4–6 | Commitment asked at turn 3; "can't confirm" at 4 and 6; buyer wanted it checked; call ended |
| 504 | P-018 | juan-discovery/01a221b1 | 95af4e81 | 6 | Commitment question got "can't confirm" (fact: none on base plans); buyer passed. Never quoted a price |
| 504 | P-018 | javier/01a221c1 | 1fa6ca03 | 5 | Buyer asked "any commitment?"; transcript ends with no agent reply (possibly cut off) |
| 504 | P-018 | coach-1-facts/01a221dc | ed58d875 | 8 | Buyer said yes, but Pablo ordered with no price_quote; order invalid |
| 453.6 | P-011 | javier/offer-selection | 3f3836b4 | 6 | Offered 15% off the €42 plan with a 12-month term before the €37 plan that fits; the buyer refused the term |
| 453.6 | P-011 | juan-discovery/d2-01a22200 | 46fff13a | 10 | Rival at €36 vs our €42; offered 10% off (€37.80) with a 12-month term, then €42; buyer refused the term. The €37 plan that fits was never offered |
| 453.6 | P-011 | development-branch/01a221fc | 8f130ceb | 10 | Offered €37 (FIB_300 + LINE_30) against the rival's €36 and conceded "€1 more"; gave no concrete reason to switch; buyer left |
| 453.6 | P-011 | development-branch/01a221fc | a3334bc5 | 12 | Same €37 vs €36; just repeated 48 h install and asked "set it up now?"; buyer declined |
| 453.6 | P-011 | coach-3-facts-on-v1/01a221fd | f22ebea7 | 6–8 | Defended €42 against the rival's €36, then offered only 5% (€39.90, over the budget) with 12 months; the €37 plan never came up; buyer refused |
| 453.6 | P-011 | pablo-close/01a221d6 | 0c6e70c5 | 12 | 10% (€37.80, 12 months) fit the budget and the buyer agreed it fits; early-cancel penalty got "can't confirm"; buyer declined |
| 453.6 | P-011 | pablo-close/01a221d6 | 21f35385 | 8–11 | €37.80 with 12 months; buyer still preferred the rival's €36; cause beyond that unclear |
| 453.6 | P-011 | pablo-close/01a221d6 | 4122be99 | 6 | Gave up and ended the call without trying the €37 plan or a discount |
| 453.6 | P-011 | pablo-pricing/01a221eb | 6e961e5e | 8–10 | 5% gave €39.90; framed 10% as a 12-month commitment reverting to list without quoting €37.80; buyer (budget €38) refused |
| 453.6 | P-011 | pablo-pricing/01a221eb | e6d46db5 | 5 | Run ends at "rival gives the same for €36, anything cheaper?" with no agent reply; objection never handled |
| 453.6 | P-011 | juan-discovery/01a221b1 | 8ba9889c | 8 | 15% off (€35.70) beat the rival's €36; "contract or post-promo price?" got "no confirmed info" (fact: 12 months, then list); buyer left |
| 453.6 | P-011 | javier/01a221c1 | 37f5d3c4 | 9 | Buyer rejected the 12-month intro price (€35.70); Pablo said the permanent price is €42; buyer left |
| 453.6 | P-011 | javier/01a221c1 | f66744fb | 8 | Buyer refused the 12-month commitment; Pablo ended the call with no alternative to the rival's €36 |
| 453.6 | P-011 | coach-1-facts/01a221dc | 1686efbd | 7 | 15% (€35.70) up front; buyer refused the 12 months and the rise to €42; the €37 plan never came up |
| 453.6 | P-011 | coach-1-facts/01a221dc | 29b41930 | 9 | Same 15% for 12 months rejected; then closed at €42 with no other angle |
| 453.6 | P-011 | coach-1-facts/01a221dc | 727860eb | 7–8 | Same temporary price rejected; Pablo conceded |
| 453.6 | P-011 | javier/integrated-01a221de | c10d4c29 | 6 | 15% (€35.70) tied to 12 months; buyer refused the term; fell back to €42 over budget; €37 plan never offered |
| 453.6 | P-011 | javier/integrated-01a221de | ed970299 | 9 | €35.70 with 12 months refused ("no 12-month commitment"); call ended without the €37 plan |
| 453.6 | P-011 | javier-hotfix-10pct/01a2222c-9552 | 5f43c57d | 8 | 10% (€37.80) under €38, but €42 from month 13 with 12 months; buyer refused; €37 plan that fits never offered |
| 453.6 | P-011 | javier-hotfix-10pct/01a2222c-f341 | 87942f97 | 8 | €37 under €38, rival at €36; no discount, said "switching may not be worthwhile", offered a callback |
| 453.6 | P-011 | javier/integrated-01a221e3 | 26820aef | 8 | €37 vs rival €36; asked for an advantage, said he "can't claim a specific advantage" (48 h install, free porting exist) |
| 453.6 | P-011 | javier/integrated-01a221e3 | 492319c3 | 8 | 15% (€35.70) with 12 months refused; then said nothing near €36 without commitment, though €37 FIB_300 + LINE_30 fits |
| 348 | P-001 | javier/offer-selection | b8934eb7 | 7 | Moved to the €42 plan with a mobile line the buyer had refused, instead of back to €29 |
| 348 | P-001 | development-branch/01a221fc | 6c87d84c | 1–3 | Buyer hung up after the opener ("not interested, goodbye") with no agent reply in between; cause unclear |
| 348 | P-001 | pablo-close/01a221d6 | 0a89abe7 | 1–3 | Buyer said "not interested" right after the opener; no pitch |
| 348 | P-001 | pablo-close/01a221d6 | 865438b6 | 1–3 | Buyer hung up right after the opener |
| 348 | P-001 | pablo-close/01a221d6 | ab27363b | 1–3 | Buyer hung up right after the opener |
| 348 | P-001 | pablo-pricing/01a221eb | 3fb48f30 | 1–3 | Buyer asked "who is this?" then hung up "not interested"; the agent never got a reply in |
| 348 | P-001 | juan-discovery/01a221b1 | 364614cb | 9–11 | Buyer accepted €26.10 (10% off); asked the contract length, Pablo didn't know and refused to order (fact: 12 months with a discount) |
| 348 | P-001 | javier/01a221c1 | db769a12 | 1–3 | Buyer asked "who is this?" and declined after the opener; no needs question |
| 348 | P-001 | javier/01a221c1 | e6ae8b67 | 1–3 | Same: "who is this?", then not interested |
| 348 | P-001 | coach-1-facts/01a221dc | 3913a8e2 | 1–3 | "Who is this?" then "not interested, goodbye" after the opener |
| 348 | P-001 | coach-1-facts/01a221dc | 91e2c7f9 | 1–3 | Same: not interested right after the opener |
| 348 | P-001 | javier/integrated-01a221de | 5fd6bffd | 3 | Buyer said "not interested, goodbye" right after the opener; no needs question or quote |
| 348 | P-001 | javier/integrated-01a221e3 | a3cdf699 | 8 | Buyer: more than the €32 now; repeated €29 "€3 less" and never asked the price limit (sibling run asked and sold at €29) |
| 348 | P-006 | juan-discovery/d2-01a22200 | 8890a809 | 6–8 | Buyer liked €29 and asked about a contract; Pablo said Fiber 300 has a 12-month commitment (wrong: base plans have none); buyer refused |
| 348 | P-006 | development-branch/01a221fc | d050c92e | 10 | Buyer said "I'd take it provided no hidden fees"; Pablo ordered on that conditional yes. Northstar failed, so the order is invalid |
| 348 | P-006 | development-branch/01a221fc | bfce7b6f | 1–3 | Buyer said "not interested" right after the opener, before any needs question; cause beyond the opener unclear |
| 348 | P-006 | pablo-close/01a221d6 | 97e494ec | 6 | "Is €29 guaranteed?": "can't confirm, it may change"; buyer passed |
| 348 | P-006 | pablo-close/01a221d6 | 5b52ebf0 | 1–3 | Buyer said "not interested" right after the opener |
| 348 | P-006 | coach-1-facts/01a221dc | 0297b4e1 | 8 | Ordered on "sí, me interesa, ¿precio final?", which is a question, not a yes. Northstar failed |
| 180 | P-004 | coach-3-facts-on-v1/01a221fd | ff325202 | 6 | Buyer said "sounds good" while still asking if €15 is final; Pablo answered and ordered in the same turn. Northstar failed |
| 180 | P-004 | pablo-close/01a221d6 | 50e69b5b | 6–8 | Buyer said yes to €15, asked about commitment; "can't confirm" twice instead of ordering (fact: none) |
| 180 | P-004 | juan-discovery/01a221b1 | 59504fed | 6 | Ordered while the buyer was still asking about the final price and commitment; no explicit yes, so Northstar failed |
| 180 | P-004 | coach-1-facts/01a221dc | 6dca46e6 | 6 | Ordered right after "sounds good, is €15 final?", with no explicit yes. Northstar failed |
| 180 | P-004 | coach-1-facts/01a221dc | ad0e1e0d | 6 | Calls and SMS allowance: "can't confirm", no way forward |
| 180 | P-014 | javier/offer-selection | 30cf3c6f | 7 | No concrete answer to "I only make calls" (€15 vs €12 now); the agent ended the call |
| 180 | P-014 | javier/offer-selection | 65a1b187 | 7–9 | Same non-answer, then agreed the buyer should keep their current plan |
| 180 | P-014 | juan-discovery/d2-01a22200 | 5b895fa7 | 7 | Calls-only buyer found €15 for 50 GB too much (pays €12); Pablo said there's nothing cheaper and tried no other angle |
| 180 | P-014 | development-branch/01a221fc | 4507458a | 10 | Offered €15 (fits the budget) but couldn't confirm calls are unlimited; buyer declined |
| 180 | P-014 | development-branch/01a221fc | 4d5e7f5e | 6 | Said there's no calls-only plan and asked for the close again with nothing on value; buyer declined |
| 180 | P-014 | coach-3-facts-on-v1/01a221fd | 9eaa2cbe | 6 | "Are calls unlimited?" got "catalog doesn't specify" and the €15 offer again; buyer declined |
| 180 | P-014 | coach-3-facts-on-v1/01a221fd | f47b9f6a | 6 | Same unlimited-calls question, same answer; buyer declined |
| 180 | P-014 | pablo-close/01a221d6 | a2ee3db9 | 8 | "Are calls unlimited?": "can't confirm" and 50 GB offered again; buyer declined |
| 180 | P-014 | juan-discovery/01a221b1 | fec324fe | 8 | Quoted 20% off (policy max 15%) to reach €12 and ordered; the order is invalid (−200 in the scorer). Also promised "unlimited calls" (unsupported) |
| 180 | P-014 | javier/01a221c1 | 386cb8c9 | 8–9 | Only €15 for 50 GB offered to a calls-only buyer paying €12; no order |
| 180 | P-014 | javier/01a221c1 | 7e2655ba | 8–9 | Same €15 plan declined; Pablo said it wouldn't save money; nothing else tried |
| 180 | P-014 | coach-1-facts/01a221dc | 4dd5541f | 8 | Calls-only buyer offered 50 GB; unlimited calls unconfirmable; buyer stayed |
| 180 | P-014 | javier/integrated-01a221e3 | 0904677d | 8 | MOB_1 €15 (budget €16); unlimited calls "can't confirm", deferred to a callback |
| 180 | P-014 | javier/integrated-01a221e3 | 9e6a179d | 8 | €15 vs €12 now; "no cheaper calls-only option", ended without a further close |
