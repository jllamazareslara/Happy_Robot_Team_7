# Coach ledger · every change tried, and what it did

_Read by stage 2 before proposing anything; written by stage 3 after every decision. One row per experiment, newest at the bottom. A `mechanism` that is `rejected` is blocked: a new proposal on it must cite new evidence (a metric or category that changed since) in its `hypothesis`._

Mechanism tags (reuse them): `quote-discipline`, `discount-ladder`, `company-facts`, `unknown-detail-fallback`, `unknown-detail-reassure`, `discovery-first`, `offer-selection`, `close-ask`, `consent-wording`, `extras-included`, `fit-before-discount`, `short-turns`, `language-lock`.

| # | Time | Branch @ commit | Mechanism | Hypothesis (predicted metric move) | Public delta vs champion (runs/side) | Metric that moved | Own (G) / held-out | Decision | Learned |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12:16 | `javier` C1 | company-facts, unknown-detail-fallback | facts stop exits on unknown questions | -183 (2/2), held-out -248 | - | held-out down | rolled back | facts alone don't sell; consent issues appear |
| 2 | 12:42 | `pablo-close` 01a221d6 | unknown-detail-fallback, consent-wording, fit-before-discount | scripted "can't confirm" keeps the call alive | -2,597 vs v1 (3/3) | agent stopped looking things up | - | rejected | a fallback becomes the default answer; never script "I can't confirm" |
| 3 | 12:43 | `coach-1-facts` 01a221dc | company-facts | unknown_detail runs down | +148 (3/1) | unknown questions answered, sales not | - | rejected | removing one exit moves the buyer to the next |
| 4 | 12:48 | `pablo-pricing-v1` 01a221d4 | quote-discipline, discount-ladder, close-ask | invalid orders to 0, discount leak down | +1,018 on dev (2/2) vs start | 30/30 orders valid, 0 double | held-out 2,553 vs 1,314 (confounded) | merged (PR #1) | quote before order and smallest step work |
| 5 | 13:28 | `javier` -> `javier-deploy` 01a22220 | offer-selection | wrong_offer down | +304 vs v1 (2/3), inside noise -> -143 vs v1 on dev | - | not measured | merged without PR (team) | not proven better; measuring now (PLAN step 1) |
| 6 | 13:30 | `coach-3-facts-on-v1` 01a221fd | company-facts, unknown-detail-fallback | unknown_detail down on top of v1 | -396 (2/2) | close rate 50% -> 48% | - | rejected | buyers who closed on first quote now ask more and leave |
| 7 | 13:40 | `juan-discovery` 01a221ff (d1) | discovery-first, short-turns, language-lock | close rate up | +282 vs v1 (3/2), inside noise | close rate 50% -> 57%, words/turn 32 -> 27 | held-out 4,118 (no A side) | candidate (PLAN step 2) | Phase 1 rewrite helps close rate, not proven in EUR |
| 8 | 14:00 | `coach-4-d1-on-offer` 01a22234-6931 | discovery-first, short-turns, language-lock | close rate up, Spanish drift 0 | no runs of this exact text before deploy (d1 on v1: +550 vs 5-run v1 text, inside noise) | - | none | merged by Juan (PR #6) before measurement; post-deploy check 14:25: +878 vs hotfix (1/1), close rate 45% -> 50%, no rollback | kept: positive but inside noise; more passes needed (pass on dev launched 14:21) |
