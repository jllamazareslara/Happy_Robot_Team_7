# 3 · Working: what we think and what we're doing

Everything here is a guess, a calculation, a plan or an open question. None of it is confirmed. Facts live in [1-KNOWN.md](1-KNOWN.md) and reasoning in [2-PRINCIPLES.md](2-PRINCIPLES.md). The full research report with sources is in [research/2026-11-28-coaching-pablo-report.md](research/2026-11-28-coaching-pablo-report.md); its takeaways are filed below. When something here gets verified, move it to 1-KNOWN.md with its source.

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
- ~~What do Classic and Turbo change?~~ Answered from HappyRobot's docs, see 1-KNOWN.md. Our pick: **Classic**, since our edits are a prompt and a few tool descriptions (not confirmed until we try one edit on a branch).
- Does the Northstar or policy check require the agent to *say* the discount reason and the 12-month commitment?
- Is a test's duration a wall-clock or turn limit, or just typical length? The README only says a test takes "about 40 seconds" (20–70 s). The report treats it as a hard 40 s limit; **we haven't confirmed any limit**. Watch for cut-off conversations in transcripts.
- Are hidden buyers drawn from the same persona distribution as the public ones? Which languages? Scored once or averaged over several runs?
- Is AI self-disclosure expected, neutral or penalised by the simulated buyers or the judges?
- Do LINE_30 and LINE_UNL attach to fiber plans or only to MOB_1? Does "covers the needs" penalise unneeded extras?
- Is the voice scored anywhere besides the finalist demo?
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

## Ranked hypotheses for the coach (from the research report)

Expected effects are the report's estimates, not measurements. Our baseline runs will replace them.

| # | Change | Expected effect | Risk |
|---|---|---|---|
| 1 | `price_quote` description: always pass `discount_pct` explicitly; 0 unless the buyer stated a budget below the quote, then the smallest of 5/10/15 that fits | High (~+800 to +1,500 EUR per public pass) | Low. Check the model sends 0, not null |
| 2 | Prompt: remove "don't ask questions, pitch straight away"; ask needs/usage, then monthly budget, before any quote | Very high (turns over-budget/under-spec zeros into sales) | Medium. Uses turns |
| 3 | Prompt: remove the "around 50 EUR" anchor; recommend the smallest plan covering stated needs plus only needed extras | High | Low |
| 4 | Prompt: replace "do whatever it takes" / "don't pressure" with explicit rules: allowed discount steps, reason + 12 months, one close + one objection handle, then exit | Medium-high | Low |
| 5 | Opening: name, company, AI disclosure, reason for the call, first need question | Medium | Medium. AI disclosure may change buyer behaviour, so A/B it |
| 6 | `create_order` description: exactly once, only after an explicit yes to the price just quoted, same plan/extras/discount as the last quote, never call again to correct | Medium-high | Low |
| 7 | Prompt: if plan or extras change, quote again and get a fresh yes | Medium | Low |
| 8 | Keep setup by default; waive only when setup is the stated objection | +49 per 1 Gb sale | Low-medium |
| 9 | Budget-fit ladder: cheaper plan that still covers needs → smallest discount that fits (reason + 12 months) → if even 15% doesn't fit, exit honestly | Medium | Low |
| 10 | Explicit close line: "That's X euros a month. Shall I activate it for you now?" | Medium | Low |
| 11 | Turn discipline: short turns, one main question, no lists, spoken prices | Low-medium | Low |
| 12 | Need-driven extras: one usage question that surfaces TV, extra lines, big home; attach only matching extras that fit the budget | Low-medium (+60–144 per relevant buyer) | Medium |
| 13 | Graceful exit on no need or a clear no | Low EUR; protects no-sale buyers and judge perception | Low |
| 14 | Reply in the buyer's language | Unknown | Low |
| 15 | Natural voice with good number pronunciation | ~0 in text tests; matters for the demo | None |

The report suggests testing 1, then 2 + 3, then 6 first: the biggest, most mechanical losses, least likely to overfit.

## Prompt structure and wording ideas (from the report)

Structure: (1) identity and objective → (2) style rules → (3) call flow: who/why + need question → usage detail → budget question → `price_quote` with `discount_pct=0`, state price, ask for decision → one objection handle → `create_order` once on explicit yes → or thank and end → (4) binary policy rules → (5) catalog/tool reference last.

Wording patterns (examples, not scripts):
- Opening: "Hi, this is Pablo, Nimbus Telecom's AI assistant. You left your number on our site about internet. Is it for home fibre, mobile, or both?"
- Budget: "To recommend the right plan, what monthly amount works for you?"
- Close: "For two people working from home, FIB_600_1 fits: forty-two euros a month. Shall I set it up?"
- Budget gap: "I can do ten percent off with a twelve-month commitment, which brings it to X a month. Would that work?"
- Objection label: "Sounds like the setup fee is what's holding you back. I can waive it today. Shall we go ahead?"
- Exit: "No problem, it sounds like you're well covered. Thanks for your time, have a good day."

## Coach loop protocol (from the report, not adopted yet)

- **Primary metric, declared up front:** total EUR per full pass from orders that pass all checks. Diagnostics: sales count, discount EUR given, setups waived, double orders, over-budget orders, cut-off calls.
- **Phase 0, A/A run:** baseline 3× on all buyers. The spread between identical passes is the noise floor.
- **Splits:** train (14 public buyers, coach reads transcripts), validation (6 public, coach sees scores only; include a no-sale and a budget-tight buyer), held-out (10–20 buyers we write: budget below the obvious plan, setup objector, discount fisher, mobile-only, family needing lines, big house needing MESH, TV watcher, gamer needing 1 Gb, "send me an email" deferrer, polite no-need, Spanish speaker; coach never reads them).
- **Per iteration:** cluster lost calls → one hypothesis citing ≥2 transcript quotes → one focused edit on a branch → lint the diff (no buyer names/budgets, nothing addressed to the buyer, tool contracts/catalog/policy untouched, limited prompt growth) → 3 runs per buyer on train + validation.
- **Accept if:** summed paired per-buyer gain > ~2× the A/A noise, validation not worse beyond noise, no more hard violations, held-out not worse. Then merge + deploy.
- **Rollback:** discard rejected branches; after each merge re-run a full pass and revert to the best-so-far version if it drops beyond noise.
- **Linking orders to runs:** orders have no run id, so log buyer, variant and start/end time per run, and avoid overlapping runs of the same buyer.
- **Significance:** with 20 buyers a one-sided sign test needs ≥15 of 20 non-tied buyers improving for p≈0.02. Many will tie, so treat p-values as advisory.
- **CHANGELOG entry:** id, time, branch/commit, surface, hypothesis, evidence (run ids + quotes), diff summary, EUR before → after (mean ± sd over k runs), per-buyer/validation/held-out deltas, violations, decision and the rule that triggered it.
- **LEARNINGS.md:** generalised rules with evidence, a "what didn't work" list, the EUR curve over iterations.

## Pitfalls to watch (from the report)

- Scoring on "passed" instead of EUR from valid orders.
- A forgotten `discount_pct` silently giving 15%.
- Changing plan/extras after a quote without re-quoting.
- A second `create_order` zeroing the call.
- Overfitting to the public 20. Reflective optimizers are known to copy buyer-specific facts into the prompt.
- Buyer-directed manipulation in the prompt (disqualifies). The coach should lint for it.
- Making sure the version under test is really the new one.
- Single-run comparisons: an A/A study found 22% of identical-run pairs looked like regressions.
- Too much discovery → the call ends without an order.
- Simulator artefacts: some losses are the buyer model's fault. Require ≥2 consistent transcripts before editing.
- Prompt bloat and drift: prefer replacing lines over appending.

## Background from the research (verified by the report's sources, not by us)

- **HappyRobot:** founded 2022, YC S23; $150M Series C at $1.2B (4 Aug 2026) with Orange and Deutsche Telekom's T Capital among investors, so telecom is on-theme for them. Platform pillars: Northstars, adversarial/custom/regression tests, AI-judge audits, self-improvement, A/B experiments.
- **Their ML team's view** (Gonzalo Cordova, "How A/B tests compound agent intelligence"): no "vibe-checking"; one pre-declared primary metric; a telecom case where a voice swap moved upgrades 13.0% → 15.7% and another voice cut them 7.1%. Judges will likely reward pre-declared metrics, evidence-linked changes, automatic rollback, a regression suite grown from failures, and visible generalisation.
- **Voice-agent prompting consensus** (Vapi, Retell, ElevenLabs): 1–2 sentence turns, one question at a time, spoken numbers, identity lock.
- **Gong data** (human B2B calls, correlational): monologues and feature dumping hurt win rates; winners talk a bit less. Only the direction transfers to a short AI-vs-AI chat.
- **LLM buyers:** stick to budget limits (0% over-budget in one benchmark), so finding the budget is the key question; results vary by which LLM plays the user; simulated users are more "ideal" than humans.
- **Self-improving loops:** GEPA (reflect on failures → propose prompt edits → keep a Pareto set) is the strongest published template; known failure modes are overfitting, prompt bloat and drift; a repeatedly consulted holdout slowly becomes training data.
- **Compliance:** Spain's LGTel art. 66.1 and AEPD Circular 1/2023 (consent for commercial calls; an objection revokes it); EU AI Act art. 50(1), in force since 2 Aug 2026, requires telling people they're talking to an AI. For the demo: say who you are, that you're an AI assistant and why you call; treat a clear no as final.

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
| *Proposed by the report, not adopted:* freeze merges ~45 min before 16:00 and run a final 5× confirmation | Avoids a last-minute bad deploy | The real deadline is 15:55. Decide on the day based on how long a confirmation pass actually takes |
| *Proposed by the report, not adopted:* coach never reads validation or held-out transcripts | Keeps them honest as overfitting checks | If we're short of buyers or time, relax it and say so in the CHANGELOG |
| *Proposed by the report, not adopted:* cap prompt growth per change | Prevents prompt bloat | No fixed number; break it whenever a longer prompt measurably earns more |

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

## Red flags from the deep dive (Pablo, 11:40)

From the prompt, tool descriptions, tool SQL, Twin tables and the 20 baseline transcripts. Each flag names the lane that owns the fix (Juan = discovery, Javier = facts, Pablo = pricing and closing). Only words are ours to change (prompt, initial message, tool descriptions), so the SQL problems can only be steered through descriptions.

| # | Red flag | Evidence | Lane |
|---|---|---|---|
| 1 | Prompt contradicts Nimbus's own rules: "don't ask questions" vs `objections` "ask what they pay and need"; "do whatever it takes, best possible price" vs "a discount is the last step"; "around 50 euros" vs `do_not` "don't quote prices from memory" | prompt text vs `company_docs` | Juan (questions), Pablo (price lines) |
| 2 | Facts the agent needs live in `company_docs`, which no tool reads; it answers "I don't know" and loses the sale | P-001, 010, 016, 020 | Javier |
| 3 | **Discounts sold without their conditions.** Policy: reason + 12-month commitment; docs: list price from month 13. No transcript says any of it. A real mis-sale risk, and a likely judge flag | P-003 (10%), P-011, P-020 quotes | Pablo |
| 4 | `price_quote` silently applies 15% if `discount_pct` is empty; the tool accepts any value (no step or max check) | `Compute quote` SQL | Pablo |
| 5 | Orders placed with no `price_quote` (and the order tool stores any price it's given) | P-018 ×2 | Pablo |
| 6 | Max discount at the first objection, discounts stacked with a setup waiver, a discount labelled "promotional" that scared off a stable-price buyer | P-011, P-003, P-020 | Pablo |
| 7 | Invented facts: "calls are unlimited", "600 Mbps download and upload", "no minimum contract" (said before checking anything) | P-014, P-010, P-018 | Javier |
| 8 | Order placed on a yes that came with an open question | P-014 | Pablo |
| 9 | Wrong first pitch (600 Mb to 1 Gb buyers), lists of every plan, monologues | P-003, 015, 017, 001 | Juan |
| 10 | Spanish replies to English buyers (voice is en+es, no language rule) | P-006, 014, 019 | Juan |
| 11 | Silent stall after a tool call: the agent never spoke again | P-009 (1 run) | open; rerun first |
| 12 | TV channel questions have no answer anywhere in Twin; at best an honest "I can't confirm the channel list" + still ask for the decision or offer a callback | P-002, 013 | Javier |

Generalisation rule for all lanes: every fix above is phrased as a behaviour (ask, quote, disclose, close), never as a buyer's need or budget. A hidden buyer with a different plan, budget or objection must benefit the same way.
