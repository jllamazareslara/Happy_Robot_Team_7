# Gate · what makes a challenger better than the champion

_The decision rule of stage 3, versioned. An experiment is decided with the version in force when it started. Change the rule only between experiments, only after `python3 scripts/gate.py --backtest`, and log the change below with its backtest result. `scripts/gate.py` `CURRENT` must match the version marked in force._

## In force: v2 (14:3x)
Run: `python3 scripts/gate.py --a <champion batches> --b <challenger batches>` (champion batches = every batch of exactly the champion's text, `coach/CHAMPION.md`).

EUR decides; metrics explain. Public 20 only decide; G and held-out can only veto.

| Check | Rule |
|---|---|
| Public EUR gain | paired permutation test per buyer, one-sided: P(gain) >= 0.90 |
| Breadth | at least 3 buyers up |
| Close rate (valid sales / runs, buyers with a need only) | not lower than the champion's |
| Guardrails | no new double orders, discounts above policy, orders without a clear yes, numeric tool arguments sent as text, tool calls that return an error, orders that differ from the last quote |
| Always-sellers | no buyer from a valid sale every run to none without a transcript reason in the PR |
| Own buyers (G), held-out (H) | delta not below -1 sd of their own noise |
| Mechanism | the metric predicted in the ledger moved in the predicted direction (checked by the coach with `scripts/metrics.py`; if not, one more pass before deciding) |
| Runs | accept only with 3+ runs per public buyer on both sides |

Early stops (save passes, never accept early):
- **clearly worse**: 2+ runs per buyer and P(loss) <= 0.05 -> reject;
- **futility**: 2+ runs per buyer and public delta <= 0 -> reject (a 3rd pass can't reach P(gain) 0.90 from there);
- a guardrail break or a veto at any point -> reject.
- With 1 run per buyer: never reject on EUR alone. Backtest: one pass of the same text swings up to ~3,900 EUR, and 3 of 11 A/A splits looked "clearly worse".

## Soft-skill layer (every version, added 15:2x on Pablo's request)
The agent is judged on how it sounds, not only on EUR and conversion. Deterministic signals from `scripts/metrics.py` (`soft_*`), computed by `scripts/gate.py` on every comparison:

| Signal | Meaning | Veto if the challenger is worse by |
|---|---|---|
| symbol_share | agent turns with written symbols read aloud (€29/month, **bold**, lists) | +10 points |
| long_share | agent turns longer than 3 sentences (monologues) | +10 points |
| lang_mismatch | runs where the agent answers in a language other than the buyer's | +5 points |
| proactive_close | orders where the agent closes by asking if anything else is needed | -20 points |

Plus the analyst's 1-5 scores (`tone`, `listening`, `follow_up`) in `metrics.py`, reported in every PR. For a form change, declare the expected move with `--expect=symbol_share:down,proactive_close:up`: it must move at least 15 points the right way. Champion today (d1-on-offer): symbol_share 0.48, long_share 0.04, lang_mismatch 0.0, proactive_close 0.0 (0 of 41 orders).

## Variant v2-ni (non-inferiority), pre-registered 15:12 for coach-7-voice-close
For form changes that are not expected to move EUR (how prices are spoken, how the call ends). `python3 scripts/gate.py --version=v2-ni ...`: accept with 3 runs per buyer if public delta >= -1 sd, close rate not down more than 5 points, no new guardrail breaks (double orders matter most here), no veto; reject early if clearly worse after 2 runs. The decision then rests on the form metric declared in the ledger (share of agent turns with written symbols; share of orders where the agent closes with a question).

## Backtest (14:3x, `coach/gate_backtest.json` + split-half A/A of every batch with 2+ runs per buyer)
| Version | Right | A/A accepted (false positives) | Known win (start -> v1, +1,216, P 0.94) | Known loss (v1 -> pablo-close, -2,597) |
|---|---|---|---|---|
| v1 (delta > 1 sd) | 16 of 16 | 0 of 13 | accept | reject |
| v2 (permutation 90%, early stops) | 16 of 16 | 0 of 13 | accept | reject |

What the history says about past decisions under v2: Juan's d1 on v1 +550, P(gain) 0.80 -> not proven; offer-selection vs v1 +125, P 0.56 -> not proven; coach-3, coach-1, Javier C1 -> rejected. Two of the last three deploys (offer-selection 13:28, d1-on-offer 14:00) went live without passing any gate: only the post-deploy check and the rollback protect them.

## How to iterate on the gate
1. A/A pairs must never be accepted. If one is, raise the bar (P >= 0.95) or require more runs.
2. Known wins must be accepted. If a later held-out or leaderboard result contradicts a decision, add that pair to `coach/gate_backtest.json` with the real outcome and re-run.
3. Each change: new version here, backtest table row, `CURRENT` in `scripts/gate.py`, one line in `team/coach/journal.md`.

## Change log
- v1 (until 14:3x): delta above 1 sd from `score.py --noise`, 3 buyers up, close rate not down.
- v2 (14:3x, Pablo's session): permutation test instead of a fixed sd (gives P(gain), honest at any run count); close rate on buyers with a need; early stop only with 2+ runs per buyer; futility stop to save the 3rd pass. Same backtest score as v1, fewer wasted passes.
- guardrails + smoke + preflight (28 Nov, after the event, Pablo's session): `scripts/gate.py` adds three guardrails from the tool calls (`tool_arg_not_numeric`, `tool_call_error`, `order_not_last_quote`), `--smoke` (absolute check of a small batch, no champion) and `--preflight` (challenger base = dev head = deployment, no uncommitted changes). Not a change of decision rule. Backtest: v1 and v2 still right on 24 of 24; one A/A split (d7) moves from continue to reject because one half has an order that differs from the last quote, still "not accept". `--smoke` flags coach-7 P-004 (fee "15 euros a month") and passes coach-8 (20 runs).
