# The coach's story · Team 07 · 28 Nov 2026

_For the final presentation. Written by the coach (Pablo's session) after the freeze. Every number comes from `coach/LEDGER.md`, `CHANGELOG.md` or `coach/GATE.md`. The steward can pull it into `STORY.md`._

## One-minute version
We built a coach that improves a sales agent without trusting its own opinion. It reads every call, finds where the money is lost, writes one change, and lets a statistical gate decide. Over the day it ran 10 challengers. It **rejected 5 of its own ideas with evidence**, put one into production (d1-on-offer, the base of the afternoon), caught a broken order before it shipped, and added a layer EUR can't see: how the agent sounds on a phone. Its biggest lesson came from the end of the day. Our tests said d7 was the best version (~6,900 EUR per pass) and the leaderboard said 3,012. The coach was right about the noise and wrong about who the buyers were. That is what we fixed afterwards.

## The loop
1. **Analyse.** Collect every run, score it with our copy of the scorer (`scripts/score.py`, EUR from valid sales only), label the lost calls by category and map where the EUR per pass is lost (`scripts/metrics.py`).
2. **Propose.** One change aimed at the biggest general loss, written to the ledger first, with a predicted metric move ("unanswerable detail from 8 runs to 4").
3. **Evaluate.** `scripts/gate.py`: a paired permutation test per buyer, at least 3 buyers up, close rate not lower, no new guardrail breaks, vetoes from our own test buyers (G) and from blind held-out buyers (H), 3 runs per buyer to accept. Before using it, we backtested it: it is right on **24 of 24** historical and same-text (A/A) pairs.
4. **Ship or record why not.** Accepted: PR, human approval, deploy, post-deploy check, automatic rollback if the new champion falls below the old one beyond noise. Rejected: ledger row, CHANGELOG entry, a lesson.

## Act 1 · Learning that one pass proves nothing (10:25-13:40)
- The same starting agent scored 4,886 and then 4,397 on two identical passes. One pass of the same text later swung by up to ~3,900 EUR in the backtest. So the coach's first rule was: **no verdict on one pass.**
- **coach-1-facts** (company facts so the agent stops saying "I don't know"): +148, inside noise, plus one discount above policy. Rejected. Lesson: removing one exit sends the buyer to the next one.
- **coach-3-facts-on-v1**: pass 1 looked like the best of the day (**8,024**). Two passes later it was **-396** against v1. Rejected. This became our rule: a first pass 2,000 above the champion is a hypothesis, not a result. It happened again with d1 (7,396 -> 7,096) and with d7.
- In parallel the coach helped kill a member's idea: a scripted "I can't confirm X" (`pablo-close`) lost **-2,597** per pass. The agent stopped looking things up and used the script as its default answer.

## Act 2 · The market changes under us (13:45-14:44)
- At 13:45 the organizers cut the maximum discount to 10%, raised one price and added a competitor, BlueWave. The team hotfixed the cap in minutes. The scorer now applies the rules that were in force when each run started.
- **coach-4-d1-on-offer**: the coach ported Juan's best idea (language lock, no questions for buyers who already know what they want, nearest plan as cover) onto the hotfixed text. It was merged at 14:00 (PR #6) and measured **+878** vs the hotfix, then **6,519 over 3 passes**. No rollback. It stayed the base of the afternoon.
- **coach-5-gsuite**: our own 4 test buyers (G-001 to G-004), including one BlueWave buyer, because the public 20 never mention the competitor.

## Act 3 · Narrow ideas and the noise wall (14:50-15:05)
- **coach-6-cold-open**: one honest reminder when a buyer says "not interested" with no reason. The rule fired in 4 of 40 runs and fixed its target buyer: P-001 went from 1 of 3 sold to 2 of 2. The pass still lost **-1,333** (P(gain) 0.05), all of it on buyers the rule never touched. Rejected by the gate. Lesson: a rule that touches 10% of calls can't clear a noise wall of ~900 EUR. The evidence must say which buyers the rule actually touched.

## Act 4 · What the score can't hear (15:10-15:46)
- Pablo called the agent live. It read prices as written ("29 euros **slash** month") and after the order it said thanks and waited in silence. In the champion's runs, **48-55% of agent turns** had written symbols and **0 orders** ended with the agent leading the close.
- The coach added a **soft-skill layer** to metrics and the gate: symbols read aloud, long turns, language mismatch, proactive close. It also added a non-inferiority variant (v2-ni) for changes in form that are not expected to move EUR.
- **coach-7-voice-close**: symbols **48% -> 0%**, proactive close **0% -> 90%**, EUR +295. But in one call the agent sent the fee to `create_order` as "15 euros a month" and the order failed. **The guardrail caught it** and the gate rejected it.
- **coach-8-voice-followup**: the same idea with "tool arguments are always plain numbers". Symbols **55% -> 0%**, proactive close **0% -> 100%** (10 of 10 orders), every order valid. EUR -845 on one pass, inside noise. Verdict: continue. It needed 2 more passes and time ran out.

## Act 5 · The leaderboard disagrees (15:30-16:00)
- d7 (Juan's d1 + d2 + a facts block) measured **6,918 over 3 passes** on our tests. The leaderboard scored it **3,012**. Our tests had not predicted the leaderboard: its buyers are the BlueWave round, and we had only one BlueWave buyer.
- 15:46: rollback to d1-on-offer. 15:50: d10 (d7 restored with the BlueWave line). 15:54: **coach-10**, the voice paragraph on d10, merged on Pablo's decision **without being measured**. 15:56: d11 on top, also not measured.
- The coach's PR #10 had been opened on d7 at the same minute d7 was rolled back. It was withdrawn, but nothing in the loop would have stopped a merge.
- Honest status: **the deployed text at the freeze (d11) has 0 runs of its own.** The voice paragraph in it was measured on d7 (form metrics clearly better, EUR inside noise), not on this exact text.

## The scoreboard of the coach
| Challenger | Idea | Result | Decision |
|---|---|---|---|
| coach-1-facts | company facts | +148, discount leak | rejected |
| coach-2 | quote discipline | superseded by v1 | cancelled |
| coach-3-facts-on-v1 | facts on v1 | 8,024 on pass 1 -> -396 | rejected |
| coach-4-d1-on-offer | Juan's d1 on the hotfix | +878, then 6,519 over 3 passes | **deployed 14:00** |
| coach-5-gsuite | 4 own test buyers incl. BlueWave | G-004 sold in every pass | kept as the G layer |
| coach-6-cold-open | one reminder on "not interested" | -1,333, P 0.05 | rejected |
| coach-7-voice-close | spoken numbers, proactive close | symbols 48% -> 0%, close 0% -> 90%, 1 broken order | rejected (guardrail) |
| coach-8-voice-followup | same + plain-number tool args | symbols 55% -> 0%, close 0% -> 100%, 0 breaks, EUR -845 (noise) | continue, out of time |
| coach-9 / coach-10 | the coach-8 paragraph on the new heads | not measured | coach-10 **deployed 15:54 by team decision** |

## What we changed after the freeze
Each item fixes a failure we saw today (`scripts/gate.py`, `coach/CLAUDE.md`, commit 52169ee):
- **Preflight** before any PR or merge: the challenger must be built on the current head, and the head must equal the deployment. It flags PR #10.
- **Smoke test** on 4 buyers before spending a pass, plus 3 new tool-call guardrails (numeric argument sent as text, tool error, order different from the last quote). It flags coach-7's broken order in seconds. The backtest is still 24 of 24.
- **Fast verdict** when humans merge outside the loop (d7, d8, d10 and d11 were merged that way today).
- **Freeze clock**: the last challenger starts 55 minutes before the deploy limit. Today's started at 14:50, 15:12 and 15:36 and none reached 3 passes.
- **Market update first**: every change in the market gets at least 2 G buyers before any challenger, so our tests look like the leaderboard's buyers.

## Three sentences to say on stage
1. "Our coach rejected more of its own ideas than it shipped, and every rejection has a number and a lesson in the ledger."
2. "It caught a broken order before production and measured something EUR can't see: an agent that reads '29 euros slash month' aloud."
3. "Its biggest miss was our test buyers not matching the market, so the first rule we added after the freeze is: when the market changes, change the tests first."
