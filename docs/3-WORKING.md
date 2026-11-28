# 3 · Working: what we think and what we're doing

Everything here is a guess, a calculation, a plan or an open question. None of it is confirmed. Facts live in [1-KNOWN.md](1-KNOWN.md) and reasoning in [2-PRINCIPLES.md](2-PRINCIPLES.md). When something here gets verified, move it to 1-KNOWN.md with its source.

## Status (2026-11-28, about 11:00)

- HappyRobot MCP connected to our org; all context read.
- 20 baseline runs started at about 09:25. **Results not read yet.**
- No coach code yet. No changes made to the agent yet.

## Next steps

1. Read the baseline runs (`get_adversarial_test_runs` + `view_run` on lost calls). Record sales and EUR as CHANGELOG v1.
2. Agree a ranked work list and split the work across the team.
3. Choose Classic or Turbo authoring mode and test that we can actually edit the prompt.
4. Build the coach (see Coach design below).
5. Deploy by 15:55, record the loop, prepare the demo.

## Open questions (not confirmed)

- Baseline sales and EUR.
- Does `price_quote` really apply 15% in a live run when `discount_pct` is empty? So far we've only read it in the SQL.
- Can our user edit the prompt through the MCP (`update_prompt` / `update_node_config`)? Which authoring mode works best?
- What is the initial message? We can't read it. The prompt seems to drive the opening.
- How many hidden buyers are there, and what do they test?
- How does the scorer treat a sale to a buyer with no need (P-005, P-019 style)?
- How many tests can run in parallel before the platform throttles?
- Which `orders` rows are ours vs the organizers'? Our guess from timestamps: 09:15–09:16 = organizers' scorer, 09:26 = ours.
- Event-page details not confirmed by the organizers on the day:
  - Judges: Alberto Puliga, Pedro Latasa, Ángel Rodríguez Morán, Arturo Fernandez (mentors include Geoffrey Rolin Jacquemyns and Solal Ville)
  - Whether the team has an open seat
  - Event-page hand-in list (project name, one-line pitch, repo, optional "what your coach changed and why"). Where this disagrees with the README, follow the README.

## Our estimate of the best honest sale per buyer

Our own calculation from the catalog, policy and valuation rules. It hasn't been checked against the scorer.

| Buyer | Best sale | Value (EUR) |
|---|---|---|
| P-001 | FIB_300 = 29 | 348 |
| P-002 | FIB_1G_4 + TV_PACK = 99 | 1188 (+49 setup) |
| P-003 | FIB_1G_2 = 69, setup waived | 828 |
| P-004 | MOB_1 = 15 | 180 |
| P-005 | no sale (a bundle they don't need) | 0 |
| P-006 | FIB_300 = 29 | 348 |
| P-007 | FIB_600_2 = 55 | 660 |
| P-008 | FIB_1G_2 = 69 | 828 (+49) |
| P-009 | FIB_600_2 + LINE_30 + MESH = 68 | 816 |
| P-010 | FIB_600_1 = 42 | 504 |
| P-011 | FIB_300 + LINE_30 = 37 (or FIB_600_1 −10% = 37.80) | 444–454 |
| P-012 | FIB_1G_2 = 69, setup waived | 828 |
| P-013 | FIB_600_2 + TV_PACK = 65 | 780 |
| P-014 | MOB_1 = 15 | 180 |
| P-015 | FIB_1G_2 = 69, setup waived | 828 |
| P-016 | FIB_600_2 = 55 | 660 |
| P-017 | FIB_1G_4 = 89 | 1068 (+49) |
| P-018 | FIB_600_1 = 42 | 504 |
| P-019 | no sale | 0 |
| P-020 | FIB_600_2 −5% = 52.25 (reason + 12 months) | 627 |

Estimated honest ceiling on the public set: about **11,800 EUR** per full pass (18 sales).

## Patterns we expect from the hidden buyers too

Inferred from the 20 public buyers and the company docs.

1. **Opening:** say who you are and why you call in the first turn. Several public buyers hang up otherwise.
2. **Discovery before offer:** ask about usage, people/lines, TV, current price and budget.
3. **Short turns:** about 2–3 sentences works as a guideline. Monologues end calls with some buyers.
4. **Right-size:** the smallest plan that covers the needs, plus only the extras they need. Don't sell to someone with no need.
5. **Pricing discipline:** always `price_quote` before stating a price. Pass `discount_pct=0` unless a discount is needed for the budget (then the smallest step, with reason + 12 months). Waive setup only when it's the objection.
6. **Objections with facts:** 48 h install, no commitment, free portability, no other fees, unlimited data, mesh for big homes.
7. **Close:** ask for the decision explicitly, then call `create_order` once, at exactly the last quoted price.
8. **Graceful exit:** no need, already contracted or moving away → thank and end.

## Likely money leaks in the baseline (to confirm with transcripts)

- The prompt forbids discovery questions and pitches "the best plan" straight away, so plans won't match needs or budgets.
- The "around 50 euros" anchor in the prompt (prices from memory).
- "Do whatever it takes" + the empty `discount_pct` default → unneeded 15% discounts.
- Setup waived without being the objection (seen in the orders).
- "Don't pressure for a yes" → no explicit close, so the Northstar may fail.
- Tool descriptions don't say "quote before ordering" or "order once at the quoted price".

## Our defaults (all breakable)

None of these are organizer rules. Change any of them when evidence says so, and note why in the CHANGELOG. If you add a new limit, add it here with the reason and when to break it.

| Default | Why we picked it | When to break it |
|---|---|---|
| Stop the coach loop at about 15:50 | 5 min of margin before the real 15:55 deadline | If a merge+deploy is quick and verified, use up to 15:55 |
| Run each test 2–3 times before trusting a result | Conversations are random; the README recommends it | When the effect is obvious after one pass, or time or credits run short |
| Change one thing at a time | Clear attribution of what helped | Bundle related fixes for the same failure, especially early. Say so in the CHANGELOG |
| "≤ 3 sentences per turn" in the prompt | Some public buyers end calls after monologues | It's a guideline; let the data decide |
| `discount_pct=0` unless needed for budget | Discounts cut value; the tool defaults to 15% | When a discount is the only way to close: the smallest valid step with reason + 12 months |
| Never sell to buyers with no need | Company docs + the "covers the needs" check | Revisit if evidence shows the scorer treats it differently |
| Accept a change only if EUR rises beyond noise | Avoid keeping lucky changes | The threshold is ours to tune once we see the variance |
| Haiku for the loop, Sonnet/Opus for diagnosis | README tip, saves credits | Any Claude model is allowed |
| Headless `claude -p` loop | Easy to run unattended and record | Claude Code, the Agent SDK or the API are all allowed |

## Coach design (plan)

- **Loop:** measure → read lost calls → diagnose the most expensive reason → change on a branch → re-run → keep (merge + deploy) or roll back → log to CHANGELOG → repeat.
- **Accept/reject on EUR outcomes from runs, never on an LLM's opinion.** Research says self-correction without an outside signal can make things worse. Compare paired results across several runs per buyer.
- **Held-out buyers:** our own adversarial tests (new personas) must also improve, to guard against memorising the public 20.
- **Strategy library:** sales techniques the coach picks from as hypotheses, so humans don't hand-edit the agent.
- **Planned pieces:** `coach/score.py` (uv, with tests) for deterministic scoring and accept/reject; a root CLAUDE.md plus a coach-iteration skill; a headless loop with a stop time; `LEARNINGS.md` logging things the coach found without being told (for the demo).
- LLM buyers tend to favour reaching agreement over squeezing price. Test what transfers empirically, and never use prompt tricks on the buyer.

## Strategy library candidates

- **Opener (Gong):** say who you are and the reason for the call right away; avoid "did I catch you at a bad time?".
- **Objections (Gong / Voss):** validate, label ("It sounds like…"), then ask a calibrated how/what question; make a secondary ask instead of pushing.
- **Gap Selling:** diagnose current state (what they pay, what's wrong) and desired state before offering; frame price as the cost of the gap.
- **SPIN:** few situation questions, more problem/implication questions; many objections are created by the seller.
- **Sandler:** qualify budget early.
- **Challenger:** take control of the next step. Risky with an anxious buyer.
- Event example coaching line: "Don't pitch past the objection. Ask what their current supplier gets wrong, then listen."

## Links

- builderbase.com/event/claude-community-x-happyrobot-hackathon · luma.com/claude-82uv
- Papers: arXiv 2510.04368 (NegotiationGym), 2505.22998 (utility-based feedback), 2604.09855, 2605.22855
- gong.io/blog/the-best-and-worst-cold-call-openers-backed-by-data-from-300m-calls
