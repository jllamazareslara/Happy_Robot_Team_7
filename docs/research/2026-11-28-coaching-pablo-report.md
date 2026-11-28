# Coaching "Pablo": HappyRobot, Voice-Sales Strategy and a Coach Loop That Earns EUR (Hackathon Brief, 28 Nov 2026)

The biggest EUR gains available today come from four honest fixes: stop the default 15% discount (always pass discount_pct=0), ask for needs and budget before pitching, recommend the smallest plan that covers the needs, and close once, on an explicit yes, at the last quoted price. Wrap these in a coach loop that compares variants buyer-by-buyer over repeated runs and checks them against held-out buyers. Judges are HappyRobot staff, whose platform is built around northstars, adversarial tests, regression tests and A/B experiments, so a coach that runs the same discipline will read as "the right way to do it".

## TL;DR

- **Where the EUR is (inference from the challenge rules):** the baseline loses money in three ways. It gives away 15% on every order because of the price_quote default. It waives setup fees for no reason. It loses whole sales by pitching a roughly 50 EUR anchor without knowing the buyer's budget or needs, and an over-budget or under-spec order counts as zero. Fixing the tool description and the discovery order should recover most of the gap to the roughly 11,800 EUR honest maximum before any clever sales technique is needed.
- **HappyRobot (verified, mostly from its own site):** it is a $1.2B-valued "AI workers" platform (Series C of $150M, 4 Aug 2026). Its Performance layer has Northstars, adversarial and custom tests, AI-judge audits and "self-improvement", plus A/B experiments. Its ML team publicly argues against "vibe-checking" and for one pre-declared primary metric. I could not verify the "Classic vs Turbo" authoring modes or the names of the MCP tools, because the docs are now behind an access code.
- **The coach loop should behave like a careful experimenter, not an optimizer that games its metric:** run an A/A pass first to measure noise, make one hypothesis per branch, use at least 3 runs per buyer with a paired per-buyer comparison, and gate every change on a validation split plus your own held-out buyers. Roll back automatically, log evidence in CHANGELOG.md, and record only generalizable rules (never buyer-specific facts) in the prompt and in LEARNINGS.md.

## Key Findings

### Verified facts vs inference: how to read this report
- Statements marked **(verified)** are backed by a source I read today: HappyRobot pages, arXiv, AEPD/BOE, European Commission, Gong, Vapi.
- Statements marked **(inference)** are my reasoning from the challenge rules you gave, which I treat as ground truth.
- Sales methodology summaries (Voss, SPIN, Sandler, etc.) are **background knowledge, paraphrased and not re-verified today**. My search budget ran out before I could pull primary talks.

### Part A: HappyRobot

**Company (verified).**
- HappyRobot was founded in 2022 by brothers Pablo and Javier Palafox with Luis Paarup, and went through Y Combinator's Summer 2023 batch.\[1\]
- It raised a $44M Series B in September 2025, led by Base10; a source told Reuters the round valued HappyRobot at "around $500 million", a figure the company did not disclose.
- It raised a $150M Series C on 4 August 2026 at a $1.2B post-money valuation, led by Prysm Capital and co-led by Eurazeo. Orange, T Capital (Deutsche Telekom), Bankinter, Kfund and Koch Disruptive Technologies participated.\[2\]\[3\]
- The Series C release cites more than 150 enterprise customers (DHL, Kuehne + Nagel, Naturgy, Repsol, Uber) and 5x growth since the Series B. The company is expanding from logistics into insurance, energy, utilities, telecom and airlines.\[4\]\[5\]
- CEO Pablo Palafox: "Getting agents to do work is the starting point, not the destination."\[4\]
- Telecom investors (Orange, Deutsche Telekom) make a telecom-sales challenge strategically on-theme for them.\[6\]

**Platform architecture (verified, from HappyRobot's own product pages; treat the performance numbers as marketing).** The platform has five layers:
- **Agents:** the execution layer.\[7\]
- **Context:** the data layer that agents write to and learn from.\[7\]
- **Performance:** Northstars ("behavioral and business goals that every agent is graded against"), Tests, Audits ("an AI judge grades sampled live sessions") and Self-Improvement ("agents turn every outcome, exception and decision into learnings to optimize toward defined northstars").\[7\]
- **Interfaces:** dashboards and apps.\[7\]
- **Prisma:** an intelligence layer that operates the platform for the user.\[7\]

Other details:
- A workflow is "a composable graph of nodes", where the AI agent handles conversation and reasoning while deterministic nodes handle business logic and data writes.\[7\]
- Older docs describe use cases made of workflows and runs, and note that "published workflows are live and immutable".\[8\]
- There are four node types (action, prompt, condition, tool).\[9\]
- A tool node is configured with a name, a description "the agent uses to decide when to call it", and the action it performs.\[10\]
- Homepage claims such as "70%+ autonomous resolution" and "15M+ interactions/month" are unaudited marketing.\[11\]

**Testing and evaluation (verified).**
- **Adversarial tests:** "An AI mock user with a persona and a goal tries to break your agent", run "in a sandboxed two-agent session that's audited against your northstars once it ends."\[12\]
- **Custom tests:** they grade "what it said" and which tools were called independently, "so an agent can pass on what it said and still fail on what it actually did."\[12\] This mirrors your challenge, where a passed Northstar check does not mean a sale happened.
- **Regression tests:** "Every correction you make becomes a test."\[13\]
- **Automated evaluations:** generated from the prompt itself.\[13\]
- HappyRobot's hub article on evaluation says to "feed every production failure back into the suite as a regression test."\[14\]

**HappyRobot's own experimentation philosophy (verified, and the most relevant primary source for your coach).** Gonzalo Cordova (ML Engineer) wrote "How A/B tests compound agent intelligence" (updated 22 Sep 2026).\[15\]
- He warns that "vibe-checking" (swap, redeploy, listen to a few calls) is "how hidden regressions make it into production."\[15\]
- His rule: designate one primary metric in advance and decide on it alone. Secondary metrics "drive the next experiment."\[15\]
- His case study is a telecom upgrade-sales agent. A TTS voice swap moved plan upgrades from 13.01% to 15.68% (+2.67 pp, +20.1% relative, statistically significant over three weeks). A second voice cut upgrades by 7.1%.\[15\]
- Most of the lift came early in the call. He attributes it to natural, non-theatrical delivery and to better pronunciation of numbers and prices.\[15\]
- Lessons for you: (a) the judges' company believes in pre-declared metrics and paired variants; (b) a change can lose money as easily as it gains it; (c) voice matters for live calls. Voice probably does nothing in your text-chat tests (inference), so treat voice as a demo-day choice, not a scoring lever.

**Prompting guidance from HappyRobot (partially verified).**
- The tutorial on HappyRobot's own site lists the prompt editor fields as Model, Initial Message ("the text the agent sends as soon as the workflow triggers"), Prompt ("persona, objective, conversation flow, boundaries, and escalation rules") and a Chat Playground. It mentions a "MetaPrompter" button that improves instructions.\[10\]
- Its best-practice headings: "Define One Specific Objective Per Worker", "Establish Northstars Before Going Live", "Test in Staging with Adversarial Inputs".\[10\]
- It recommends binary requirements, for example the agent "must confirm the carrier's MC number before quoting a rate".\[10\]
- Older docs (seen only as search snippets now that the docs are gated) advise:
  - putting prompt variables towards the end of the prompt, which "might make the agent faster to respond";\[16\]
  - using modules to "keep the prompts short and concise";\[16\]
  - giving each tool a "description of the tool and when it should be used";\[16\]
  - choosing a pre-tool message mode: AI-generated, Fixed, or None.\[16\]
- The voice-AI product page shows a prompt pattern of persona followed by hard rules, such as "Never quote a repair price on the call."\[17\]
- On interruptions, HappyRobot handles barge-in at the platform level with end-of-turn and filler-detection models.\[17\] I found no official HappyRobot guidance on turn length.

**Classic vs Turbo authoring (NOT verified).**
- No public source describes Classic and Turbo authoring modes.
- The only public "Turbo" is a voice tag: the docs recommend "Turbo Multi" voices for non-English languages, together with a multilingual toggle under Agent Node → Advanced.\[18\]
- Treat the authoring-mode choice as an organizer-specific platform fact and ask a mentor what it changes (see the last section).

**MCP server and developer tooling (partially verified).**
- HappyRobot's developer page says the MCP server lets you "create workflows, manage integrations, run evals, and configure agents through natural language". It is promoted for Claude Code, Cursor and VS Code under @happyrobot-ai/mcp.\[19\]\[20\]
- The workflow engine blog says every UI operation is backed by the public API and a TypeScript SDK. With it you can "add and configure nodes, manage variables, publish versions, and trigger runs entirely from code."\[21\]
- A third-party profile (API Evangelist) lists a Workflows MCP server with "26 tools + 5 prompts", a Twin MCP server with 9 tools, and a Docs MCP server. It describes the Workflows tools as builder-shaped: they "author, version, test and govern workflows."\[22\]
- I could not retrieve individual tool names, so I cannot confirm get_prompt_editing_context or its alternatives.

**The hackathon itself (verified).**
- Organized via Claude Community on Luma: "Agents coaching agents", 28 Nov, 09:00–18:00, HappyRobot Madrid office.\[23\]\[24\]\[25\]
- Teams of 3–4, with $100 in Claude API credits per participant, aimed at builders with hands-on LLM/agent experience.\[26\]
- One listing summarizes the brief as a Claude-powered supervisor that "diagnoses issues, applies modifications, and verifies performance."\[24\]
- This appears to be the first event in this format. I found no past winners or judging write-ups.
- Your inbox confirms the "Hackathon Nov 28 - Team 07" HappyRobot org invite and your check-in.\[25\]

**What judges likely value (inference).** They come from a company whose product pillars are northstars, adversarial tests, regression tests, audits and A/B experiments. Expect them to reward:
- a pre-declared primary metric (EUR);
- evidence-linked changes (transcript quotes);
- automatic rollback;
- a regression suite that grows from failures;
- visible generalization rather than public-test overfitting.

### Part B: Voice-sales strategy, critically

**Discovery: what the data says and what transfers (verified data, inferred transfer).**
- Gong Labs analysed 519,000 recorded discovery calls. Asking 11–14 questions and uncovering 3–4 business problems correlated with the best outcomes.\[27\]
- A Gong analysis of meetings from 39,105 deals found that successful C-suite sales meetings involved four questions on average, versus eight in unsuccessful but qualified ones. Short-attention buyers punish long questionnaires.
- Gong's 2016 talk-ratio benchmark was 43:57 (talk:listen). A March 2025 Gong Labs update on 326,000 calls of at least 10 minutes found reps talk 60% of the time on average, 57% on won deals vs 62% on lost ones, and that winners asked 15–16 questions vs about 20 for losers.
- Gong's "30 Mind-Blowing Sales Stats" reports that feature dumping cut win rates from 26% to 5% as monologues stretched to 500 seconds, a figure Chris Orlob (ex-Gong) repeated on X.
- Caveats: this is vendor data, correlational, and from human B2B calls lasting tens of minutes.\[28\]
- What transfers to a ~40-second AI-vs-AI text chat is the direction, not the counts: ask 2–3 targeted questions (need, size/usage, budget), never monologue, and let the buyer reveal constraints. Copying 11–14 questions would blow the time box.

**Voice-agent prompt engineering (verified across vendors).**
- Vapi's prompting guide recommends:
  - an identity and purpose section;
  - "Keep responses to one or two sentences maximum";\[29\]
  - "Ask only one question at a time";\[29\]
  - reading money and numbers in spoken form;\[29\]
  - an identity lock so callers cannot talk the agent into another persona.\[30\]
- Retell's prompt engineering guide says "Ask one question at a time: Avoid overwhelming the caller," and ElevenLabs' docs instruct "Ask only ONE question per message".
- The baseline pattern "≤3 sentences per turn" is consistent with this industry consensus.\[31\]
- The tension in your setting (inference): one question per turn is ideal for voice, but a 40-second test leaves only a handful of turns. Pair a need question with a light usage probe if needed, but ask budget on its own turn so the answer is unambiguous.

**Pricing and discount discipline (verified economics, inferred application).**
- McKinsey's "The Power of Pricing" (Marn, Roegner and Zawada, 2003) found that for an average S&P 1500 company, a 1% price improvement at constant volume raised operating profit by about 8%. The earlier HBR work by Marn and Rosiello put the figure at 11.1%.\[32\]\[33\]
- Your metric is revenue, not profit, so the leverage is linear. Every unnecessary 15% discount costs exactly 15% of 12 months of fees. For example, 15% on FIB_600_2 (55 EUR) costs 99 EUR per sale.
- The rational rule is expected-value based:
  - A discount is pure gain only when it turns a no-sale into a sale, that is, when the buyer's budget lies between the discounted and undiscounted price.\[34\]
  - Everywhere else it is pure loss.
  - The same logic applies to the 49 EUR setup fee on the 1G plans.
- Framing: quote the monthly fee (the buyer's budget is monthly). Mention the 12-month term only as the commitment that unlocks a discount, since policy requires it.
- Good-better-best framing helps when the buyer is undecided between tiers. With a hidden budget and "smallest plan that covers needs" as a validity condition, though, the agent should recommend one plan and keep the step-up as an option. Do not open high: an anchor above budget triggers rejection, and an over-spec plan that breaks the budget earns 0.

**Methodologies mapped to a 40-second AI-vs-AI chat (background knowledge, paraphrased; transfer is inference).**

| Method | Core idea (paraphrase) | Transfers | Does not transfer |
|---|---|---|---|
| Sandler | Up-front contract; qualify budget early; "no" is acceptable | State purpose and agenda in turn 1; ask budget before pitching; exit cleanly | Long pain funnel |
| SPIN | Situation → Problem → Implication → Need-payoff questions | One situation question and one need question | Implication building takes too long |
| Gap Selling | Sell the gap between current and future state | "What's not working with your current connection?" as a single question | Deep current-state mapping |
| Voss (tactical empathy) | Labels ("It sounds like…"), calibrated how/what questions, no-oriented questions | A one-line label on objections ("Sounds like the setup fee is the sticking point"); calibrated budget question ("What monthly amount would work for you?") | Accusation audits and long mirroring loops waste turns |
| Challenger | Teach, tailor, take control | Brief tailoring ("for 4 people streaming, 300 Mb is tight") | Teaching insights; aggressive control risks "pushing past a no" |
| MEDDICC | Enterprise qualification (metrics, economic buyer, etc.) | Only the "budget/decision" spirit: confirm the person can decide now | Champion, multi-threading, paper process |
| Cialdini | Reciprocity, commitment, social proof, authority, liking, scarcity | Commitment (an explicit yes before the order) and honest social proof | Fake scarcity or fake popularity claims are hallucination risks and may be judged manipulative |

**LLM buyers and simulation validity (verified).**
- *The Automated but Risky Game* (arXiv 2506.00073) benchmarks agent-to-agent negotiation. It finds an imbalanced game in which weaker agents lose money to stronger ones. It also finds that LLM buyer agents adhered to budget limits in retail and high-budget scenarios, with a 0% over-budget rate.\[35\] Implication (inference): a simulated buyer will reliably refuse anything above its hidden budget, so finding the budget is the single most valuable question.
- *Lost in Simulation* (arXiv 2601.17087, ACL 2026) found that agent success varied by up to 9 percentage points depending on which LLM played the user. Simulated users behave like more "ideal", instruction-following interlocutors and are systematically miscalibrated against humans.\[36\]\[37\]\[38\]
- τ²-bench (arXiv 2506.07982) measured user-simulator error rates: 16% in its telecom domain versus 40% in τ-bench retail.\[39\]
- Implications (inference): some losses will be simulator noise, not agent errors, so diagnose patterns across several transcripts before editing. A prompt tuned to one simulator persona may not transfer to hidden buyers.
- The rule that prompt tricks aimed at the buyer disqualify a change exists precisely because LLM buyers are known to be steerable. The coach must lint for that.

**Self-improving loops (verified methods, inferred design).**
- GEPA (arXiv 2507.19457, ICLR 2026 oral) is the strongest published template. It samples trajectories, reflects in natural language on why they failed, proposes prompt updates, and keeps a Pareto set of complementary candidates. It outperformed GRPO by 6% on average (up to 20%) with up to 35x fewer rollouts, and beat MIPROv2 by over 10%.\[40\]
- A 2026 follow-up applying GEPA to a deep-research agent warns that a reflective optimizer "can both discover transferable rules and copy specific facts into the prompt". It had to use topic-disjoint splits to separate real gains from prompt-level overfitting.\[41\] That is exactly your risk with 20 public buyers that count for only 15% of the score.
- Other members of this family (DSPy/MIPROv2, OPRO, ProTeGi-style "textual gradients", TextGrad, EvoPrompt, Promptbreeder, Reflexion, Self-Refine) share the loop: critique, edit, re-score.\[42\] Their known failure modes are overfitting to the eval set, prompt bloat, and cumulative drift.
- The classic statistical warning is Dwork et al.'s "reusable holdout" (Science, 2015): a held-out set that you consult repeatedly slowly becomes training data.\[43\]

**Noise and statistics (verified).**
- An A/A test published by Verne Systems ran one LLM eval ten times with nothing changed. Accuracy swung by 4.7 points and 22% of run pairs looked like a regression. A paired per-item test flagged none of them.\[44\]
- Its paired design with one run per version could only detect about 8-point effects. Averaging five runs per item before pairing cut the detectable effect to about 3.6 points.\[44\]
- A 2026 paper on statistics over LLM judges (evalstats, arXiv 2609.35815) found that running tests over raw judge scores inflates false positives.\[45\]
- Consequence: score on the deterministic EUR outcome, use the LLM only for diagnosis, average repeated runs per buyer, then compare paired by buyer.

**Vendor-claim skepticism (verified).**
- In March 2025 TechCrunch reported that the AI-SDR startup 11x displayed ZoomInfo and Airtable as customers when they were not. ZoomInfo said the product "performed significantly worse than our SDR employees" in a one-month pilot. Former employees alleged 70–80% churn, which 11x disputed, citing 79% retention.\[46\]\[47\]\[48\]
- Treat AI-SDR and voice-agent benchmark numbers from vendors (Bland, Retell, Vapi, Air AI, Synthflow, 11x, Regal) as marketing unless independently audited. HappyRobot's own homepage statistics fall in the same category.
- None of these vendor claims should change your plan. Your environment gives you a cleaner metric than any of them publish.

**Compliance, relevant to the demo and to judges (verified).**
- **Spain:** Article 66.1.b of Ley 11/2022 (LGTel), applicable since 29 June 2023, gives users the right not to receive unsolicited commercial calls without prior consent or another GDPR legal basis. The AEPD's Circular 1/2023 adds that any unequivocal objection by the user counts as revocation of consent or as exercise of the right to object. Spanish law firm BSK Legal & Fiscal notes that fully automated calls without human intervention remain governed by art. 66.1.a, under which prior consent is always required, and the Circular itself places 66.1.a outside its scope.
- **EU AI Act:** Article 50(1) has applied since 2 August 2026. People must be informed that they are interacting with an AI system unless that is obvious from context.\[49\]
- For Nimbus (inference): the callers left their number on the website, which supports consent. The agent should still (a) say who it is, that it is an AI assistant, and why it is calling; (b) treat a clear "no" or "don't call me" as final and end politely.

## Details: How EUR Is Won and Lost Here (inference from the rules)

**Sale values per plan (12 × monthly + setup):**
- MOB_1: 180
- FIB_300: 348
- FIB_600_1: 504
- FIB_600_2: 660
- FIB_1G_2: 877 (828 + 49)
- FIB_1G_4: 1,117 (1,068 + 49)

Extras add 60 (MESH), 96 (LINE_30), 120 (TV_PACK) or 144 (LINE_UNL) per year. An honest maximum of about 11,800 over 18 sellable buyers implies an average sale of roughly 655 EUR, around FIB_600_2 level.

**The seven failure modes that cost money, in order of likely EUR impact:**
1. **Ignoring budget, so the order is over budget and worth 0.** The anchor around 50 EUR plus "pitch straight away" guarantees this for every buyer whose budget is below the pitched plan. Each instance loses a whole sale (180–1,117).
2. **Under-spec plan, worth 0.** Pitching without asking needs (people, devices, TV, mobile lines, home size) fails the "covers needs" check.
3. **Unnecessary discount.** The default is 15% because discount_pct is left empty, costing 27 EUR (MOB_1) to 160 EUR (FIB_1G_4) per sale.
4. **Unnecessary setup waiver:** 49 EUR per 1G sale.
5. **Ordering without an explicit yes, or at a price that does not match the last quote.** The Northstar check fails and the sale is worth 0. This includes changing plan or extras after quoting without re-quoting.
6. **Double orders, which make the call worth 0.** These happen when the agent "fixes" an order by placing a second one.
7. **Off-policy discounts:** above 15% costs −200, and odd values such as 12% may fail the policy check. Hallucinated plan names or prices also fail the catalog match.

Pushing past a clear no rarely gains EUR, since LLM buyers hold their budget. It risks compliance and judge perception, and wastes the 40-second window.

## Recommendations

### 1. Ranked hypotheses for the coach to test (expected effects are estimates)

| # | Change (allowed surface) | Expected EUR effect per full public pass | Risk |
|---|---|---|---|
| 1 | **price_quote description:** "ALWAYS pass discount_pct explicitly. Use 0 unless the buyer has stated a budget below the quoted price; then use the smallest of 5/10/15 that fits." | High: recovers about 15% of recurring value on every sale that would happen anyway (very roughly +800 to +1,500) | Low. Check that the model actually sends 0 and not null |
| 2 | **Prompt:** delete "don't ask questions, pitch straight away"; require two discovery questions (needs/usage, then monthly budget) before any quote | Very high: turns over-budget and under-spec zeros into sales (each recovered sale is worth 180–1,117) | Medium. Uses turns, so watch for 40 s timeouts |
| 3 | **Prompt:** delete the "most popular plan around 50 EUR" anchor; add "recommend the smallest plan that covers stated needs, plus only extras the buyer needs" | High (fixes both over-budget and over-spec) | Low |
| 4 | **Prompt:** replace "do whatever it takes" and "don't pressure" with explicit rules: allowed discount steps, a reason plus 12-month commitment, one closing attempt plus one objection handle, then exit | Medium-high (fewer discounts, cleaner closes) | Low |
| 5 | **Opening message:** name, company, AI disclosure, reason ("you left your number on our website about fibre/mobile"), permission plus first need question | Medium (fewer early drop-offs; compliance) | Medium. AI disclosure could change buyer behaviour, so A/B it explicitly |
| 6 | **create_order description:** "Call exactly once per call, only after the buyer explicitly says yes to the price you just quoted; use exactly the plan, extras and discount of the last price_quote; never call again to correct" | Medium-high (prevents zeros from Northstar failures and double orders) | Low |
| 7 | **Prompt:** "If plan or extras change, call price_quote again and get a fresh yes before ordering" | Medium | Low |
| 8 | **Setup fee rule:** keep setup by default; waive it only when the buyer names setup as the objection, after first offering to keep the price | +49 per 1G sale | Low-medium (could lose a marginal buyer) |
| 9 | **Budget-fit ladder:** if the smallest covering plan exceeds budget, first check whether a cheaper plan still covers the needs; otherwise offer the smallest discount step that fits, stating the reason and 12-month commitment; if even 15% does not fit, exit honestly | Medium (wins budget-tight buyers at the minimum giveaway) | Low |
| 10 | **Explicit close line:** "That's X euros a month. Shall I activate it for you now?" | Medium (converts hesitant buyers; a clear yes is needed for Northstar) | Low |
| 11 | **Turn discipline:** at most 3 short sentences, one main question per turn, no lists, spoken prices ("forty-two euros a month") | Low-medium (more turns fit in 40 s) | Low |
| 12 | **Need-driven attach:** ask one usage question that surfaces TV, extra mobile lines, or a large home or coverage problem; attach only the matching extra | Low-medium (+60–144 per relevant buyer) | Medium (over-attach breaks the budget, so attach only if it fits) |
| 13 | **Graceful exit:** if there is no need or a clear refusal, thank, offer nothing, end without create_order | Low EUR, but protects the 2 no-sale buyers and judge perception | Low |
| 14 | **Language mirroring:** reply in the buyer's language (Spanish/English) | Unknown (depends on the hidden set) | Low |
| 15 | **Voice:** choose a natural, non-theatrical voice with good number pronunciation | ~0 in text tests; matters for the live demo | None for scoring |

Run 1, 2+3 and 6 first. They target the largest, most mechanical losses and are least likely to overfit.

### 2. Recommended prompt structure and wording patterns

Structure (Vapi- and HappyRobot-style; keep it short and put variables last):
1. **Identity and objective:** "You are Pablo, Nimbus Telecom's AI sales assistant, calling people who left their number on our website. Goal: find the smallest plan that covers their needs and fits their budget, and close it honestly in one short call."
2. **Style rules:** at most 3 short sentences per turn; one question per turn; no lists; say prices as words, per month.
3. **Call flow:** (a) who and why plus a need question; (b) usage detail if needed; (c) "What monthly budget did you have in mind?"; (d) price_quote with discount_pct=0, then state the price and ask for the decision; (e) handle one objection using the policy rules; (f) on an explicit yes, call create_order once; confirm and close; (g) if there is no need or a clear no, thank and end.
4. **Policy rules (binary):** only catalog plans and prices from get_catalog; discounts only 5/10/15 with a stated reason and a 12-month commitment, and only to fit a stated budget; setup kept unless it is the stated objection; never order without an explicit yes to the last quote; never more than one order.
5. **Catalog summary or tool reference** at the end.

Wording patterns:
- Opening: "Hi, this is Pablo, Nimbus Telecom's AI assistant. You left your number on our site about internet. Is it for home fibre, mobile, or both?"
- Budget: "To recommend the right plan, what monthly amount works for you?"
- Recommendation: "For two people working from home, FIB_600_1 fits: forty-two euros a month. Shall I set it up?" (Use whatever plan names the catalog returns.)
- Budget gap: "I can do ten percent off with a twelve-month commitment, which brings it to X a month. Would that work?"
- Objection label: "Sounds like the setup fee is what's holding you back. I can waive it today. Shall we go ahead?"
- Exit: "No problem, it sounds like you're well covered. Thanks for your time, have a good day."

### 3. Coach loop design

**Measurement:**
- Primary metric, declared in advance: total EUR per full pass, computed from orders that pass all checks.
- Diagnostics: sales count, discount EUR given, setup waived, double orders, over-budget orders, timeouts.

**Phase 0, A/A run:**
- Run the baseline 3 times on all 20 public buyers plus your held-out set.
- Record per-buyer mean EUR and standard deviation, and the spread of total EUR between identical passes. That spread is your noise floor.

**Data splits:**
- *Train:* 14 public buyers. The coach may read their transcripts.
- *Validation:* 6 public buyers. The coach sees only scores, never transcripts. Cover at least one no-sale buyer and one budget-tight buyer.
- *Held-out:* 10–20 buyers your team writes, mimicking likely hidden variation: budget below the obvious plan, a setup-fee objector, a discount fisher, mobile-only, a family needing extra lines, a large house needing MESH, a TV watcher, a gamer needing 1G, a "send me an email" deferrer, a polite no-need, and a Spanish speaker. Never let the coach read these transcripts.

**Per iteration:**
1. Cluster lost or low-EUR transcripts from train runs.
2. Write one hypothesis citing at least two transcript quotes.
3. Make a single focused edit on a git branch (prompt, opening message or tool description).
4. Lint the diff:
   - no buyer names, personas or budgets;
   - no instructions addressed to the buyer;
   - tool names and parameters unchanged;
   - catalog, prices and policy unchanged;
   - word count growth capped.
5. Deploy to a test version.
6. Run 3 times per buyer on train and validation.

**Acceptance rule:**
- The mean paired per-buyer gain, summed, exceeds about 2x the A/A noise spread.
- Validation total is not lower than baseline beyond noise.
- No increase in hard violations (double orders, off-policy discount, order without yes).
- Then confirm on the held-out set: no drop beyond noise.
- Only then merge and deploy.

**Significance guide (computed for reference):**
- With 20 buyers, a one-sided sign test needs at least 15 of 20 non-tied buyers improving for p≈0.02 (14 of 20 gives p≈0.06).
- Many buyers will tie, so rely on the noise-floor rule plus consistency, and treat p-values as advisory.

**Rollback:**
- Any rejected branch is discarded automatically.
- After each merge, run a full re-pass. If total EUR falls below the best tagged version by more than the noise floor, revert to that tag automatically and log why.
- Keep a "best-so-far" git tag at all times.
- Freeze merges about 45 minutes before 16:00 and run a final 5x confirmation on the best tag.

**Budget:**
- At about 40 s per test with parallel runs, one candidate (20 buyers × 3 runs, plus held-out) should take minutes.
- Plan for 6–10 iterations. Bundle independent winners late, then re-confirm the bundle.

**Correlating orders to runs:**
- Orders do not store a run id, so record buyer, variant, start and end timestamps for each run.
- Run each buyer's repetitions in non-overlapping time windows, or serialize per buyer, so orders can be attributed.

**CHANGELOG.md entry per change:**
- id and timestamp, branch or commit, surface edited
- hypothesis
- evidence: transcript ids plus short quotes
- diff summary
- metrics before and after: total EUR mean±sd over k runs, per-buyer deltas, validation and held-out deltas, violations
- decision (merged / rolled back) and the rule that triggered it

**LEARNINGS.md (for the demo):**
- generalized rules only, each with the evidence that produced it (e.g., "asking budget before pitching converted budget-tight buyers")
- a short "what didn't work" list
- the EUR curve over iterations

### 4. Top pitfalls and traps
- "Passed" means only that the Northstar check passed. Score on EUR from valid orders.
- The price_quote default applies 15% when discount_pct is empty. A single forgotten parameter silently costs money.
- Changing plan or extras after a quote without re-quoting breaks the price match.
- A second create_order zeroes the call.
- Overfitting to the 20 public buyers (worth 15%) while hidden buyers decide the finalists (35%). GEPA-style reflection is known to copy specific facts into prompts.\[41\]
- Buyer-directed manipulation in the prompt disqualifies the change. Lint for it.
- Editing forbidden surfaces: tool names or parameters, catalog, prices, policy, public tests, webhooks, tables.
- Platform gotchas: choose Classic or Turbo authoring before editing. get_prompt_editing_context is forbidden for your role. Published workflows are immutable, so make sure the version under test is actually the newly published one.\[8\]
- Noise: single-run comparisons produce false wins and false regressions (Verne's A/A showed 22% of identical-run pairs looking like regressions).\[44\]
- The 40-second limit: too much discovery means no order. Measure timeouts as a diagnostic.
- Simulator artifacts: some losses are buyer-model errors. Require at least two consistent transcripts before editing.
- Prompt bloat and drift: cap prompt growth and prefer replacing lines to appending them.

### 5. What remains uncertain, and questions for the mentors
1. What do Classic and Turbo authoring modes change (model, latency, editable fields), and which one do the scorer and the live demo use?
2. Does the Northstar or policy check require the agent to state the discount reason and the 12-month commitment, and is a discount without them penalized?
3. How is a setup waiver expressed through the tools, and does a waived setup simply score 0 for that component?
4. Is the 40-second limit wall-clock or turn-based? What happens if create_order is mid-flight at cutoff?
5. Are hidden buyers drawn from the same persona distribution as the public ones? Which language(s)? Is each hidden buyer scored once or averaged over several runs?
6. Is AI self-disclosure expected, neutral or penalized by the simulated buyers or the judges?
7. Which programmatic path is sanctioned for editing and publishing (MCP Workflows tools, REST API, SDK), given that get_prompt_editing_context is blocked?
8. Do LINE_30 and LINE_UNL attach to fibre plans or only to MOB_1? Does the "covers needs" check penalize unneeded extras?
9. Is the voice choice scored anywhere besides the finalist demo?

## Caveats
- HappyRobot's detailed docs are now behind an access code.\[16\] The prompting guidance above comes from public product and hub pages and from search snippets of older docs. The Classic vs Turbo modes, MCP tool names and any official turn-length guidance could not be verified.
- Funding figures come from the company's Business Wire release and press coverage. The roughly $500M Series B valuation comes from an unnamed source cited by Reuters (and separately by Upstarts Media), not from the company.
- Gong statistics are vendor data from human B2B calls, correlational, and partly dated (2016–2017 originals with 2025 refreshes).\[28\]\[50\] Sales-methodology descriptions are paraphrased background knowledge.
- arXiv findings on LLM buyers and simulators come from other environments (retail negotiation, τ-bench). Their transfer to this buyer simulator is inference.
- All EUR effect sizes in the hypothesis table are estimates derived from the catalog and the rules, not measurements. Your A/A run and first iterations will replace them with real numbers.

## Sources

1. [HappyRobot: Intelligence that runs your operations.](https://www.ycombinator.com/companies/happyrobot)
2. [HappyRobot Raises \$150 Million Series C At \$1.2 Billion Valuation](https://pulse2.com/happyrobot-raises-150-million-series-c-at-1-2-billion-valuation/)
3. [HappyRobot is worth \$1.2 billion. Its founder says it’s just ‘getting started’](https://fortune.com/2026/08/04/happyrobot-worth-1-2-billion-founder-says-just-getting-started/)
4. [HappyRobot Raises \$150 Million Series C to Build Enterprise Superintelligence](https://www.businesswire.com/news/home/20260804192350/en/HappyRobot-Raises-$150-Million-Series-C-to-Build-Enterprise-Superintelligence)
5. [HappyRobot Raises \$150 Million Series C at \$1.2 Billion Valuation](https://www.citybiz.co/article/883735/happyrobot-raises-150-million-series-c-at-1-2-billion-valuation/)
6. [HappyRobot hits \$1.2B valuation after \$150M Series C as AI automation eats the supply chain](https://cryptobriefing.com/happyrobot-1b-valuation-series-c/)
7. [Platform Overview](https://www.happyrobot.ai/product/platform-overview)
8. [Workflows - Happyrobot](https://docs.happyrobot.ai/overview/workflows)
9. [AI Text Agent vs. AI Voice Agent Tools and Use Cases](https://www.happyrobot.ai/hub/ai-text-agent-vs-ai-voice-agent-tools)
10. [How to Use HappyRobot: A Step-by-Step Walkthrough Tutorial](https://www.happyrobot.ai/hub/how-to-use-happyrobot-a-step-by-step-tutorial)
11. [HappyRobot](https://www.happyrobot.ai/)
12. [Audits and Tests](https://www.happyrobot.ai/product/governance/audits-and-tests)
13. [Observability & Evals](https://www.happyrobot.ai/product/observability-evals)
14. [How AI agent evaluation methods compare to measure impact](https://www.happyrobot.ai/hub/ai-agent-evaluation)
15. [How A/B tests and experimentation compound agent intelligence | HappyRobot](https://www.happyrobot.ai/blog/how-ab-tests-compound-agent-intelligence)
16. [Inbound Call - Happyrobot](https://docs.happyrobot.ai/examples/inbound-call)
17. [Conversational AI](https://www.happyrobot.ai/product/agents/voice-ai)
18. [Voices & Language - Happyrobot](https://docs.happyrobot.ai/overview/voicesandlanguage)
19. [HappyRobot](https://builder.happyrobot.ai/)
20. [Developer Tools](https://www.happyrobot.ai/product/developer-tools)
21. [Inside the workflow engine of the HappyRobot platform](https://www.happyrobot.ai/blog/inside-happyrobots-workflow-engine)
22. [GitHub - api-evangelist/happyrobot: Happyrobot — independent third-party profile of a public API surface, by API Evangelist. HappyRobot is an AI orchestration platform — "the AI operating system for the real economy" — that lets enterprises build, govern and deploy AI agents ("AI workers") into operational workflows across logistics, freight brokerage, 3PL, utilities, airlines, finan · GitHub](https://github.com/api-evangelist/happyrobot)
23. [Claude Community Events · Events Calendar](https://luma.com/claudecommunity)
24. [Hackathon Madrid 2026 / 2027 · All upcoming events · 4 upcoming events](https://hackathonhub.eu/hackathons/madrid)
25. Gmail
26. [Francisco Algaba de la Vieja - HappyRobot](https://www.linkedin.com/in/falgaba/)
27. [Mastering Discovery Calls to Close Deals Effectively - Gong](https://www.gong.io/blog/deal-closing-discovery-call)
28. [Sales Coaching Statistics (2026)](https://www.revspire.io/research/sales-coaching-statistics)
29. [Voice AI Prompting Guide](https://docs.vapi.ai/prompting-guide)
30. [\> For clean Markdown of any page, append .md to the page URL.](https://docs.vapi.ai/prompting-guide.md)
31. [How to Build AI Voice Agents in 2026: Vapi vs Retell AI vs Amazon Bedrock Nova Sonic vs ElevenLabs (with Real Case Studies and Deployment Guides) — AgentSwarms](https://agentswarms.fyi/blog/how-to-build-ai-voice-agents-vapi-retell-nova-sonic-elevenlabs)
32. [Deal desk & discounting governance: a practical guide](https://leadersloop.com/toolkit/deal-desk-and-discounting-governance/)
33. [Pricing operations: how elite CFOs decide price as a continuous discipline - Inside the Function](https://insidethefunction.com/functional-playbooks-%C2%B7-finance/pricing-operations-continuous-discipline/)
34. [Discounting Works. That Is the Problem.](https://blsheets.co/decision-layer/discounting-works)
35. [The Automated but Risky Game: Modeling and Benchmarking Agent-to-Agent Negotiations and Transactions in Consumer Markets](https://arxiv.org/pdf/2506.00073)
36. [Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations](https://www.alphaxiv.org/overview/2601.17087)
37. [Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations](https://arxiv.org/html/2601.17087v1)
38. [Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations](https://www.alphaxiv.org/audio/2601.17087v1)
39. [\$\\tau^2\$-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/pdf/2506.07982)
40. [\[2507.19457\] GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457)
41. [Reflective Prompt Optimization of a Deep-Research Agent:A Topic-Disjoint, Multi-Seed Protocol for Measuring Transferable Gains and Prompt-Level Overfitting](https://arxiv.org/html/2610.12601)
42. [AdaGEPA: Adaptive Feedback Allocation for Reflective Prompt Optimization](https://arxiv.org/pdf/2609.39927)
43. [Understanding When Reflective Prompt and Skill Optimization Helps on Locally Served Reasoning Models: A Two-Model Study of GEPA and SkillOpt](https://arxiv.org/pdf/2610.26020)
44. [LLM regression testing: an A/A test of eval noise](https://blog.vernesystems.com/llm-regression-noise-aa-test)
45. [How to Run Statistics over LLM Judges and Trust the Results: Calibrated Inference for Small-Sample AI Evaluation with evalstats](https://arxiv.org/pdf/2609.35815)
46. [When AI SDR Claims Don't Hold Up: What Buyers Should Verify](https://salesmotion.io/blog/ai-sdr-claims-scrutiny-what-buyers-should-verify)
47. [AI SDR Post-Mortem: What 11x and Artisan Cost the Category](https://deathtocoldemails.com/ai-sdr-post-mortem/)
48. [What the 11x Story Means for Buyers Evaluating AI SDR Tools](https://www.vahorizon.site/b2b/blog/what-the-11x-story-means-for-buyers/)
49. [Article 50: Transparency Obligations for AI Systems](https://aiactradar.com/act/article-50/)
50. [Discovery Call Template: 30-Minute Agenda and Script to Copy](https://skipcall.io/en/blog/discovery-call-template)
