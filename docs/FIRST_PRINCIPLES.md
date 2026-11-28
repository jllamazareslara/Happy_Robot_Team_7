# First principles · Team 07

The challenge reduced to what is actually true, and kept separate from what we've decided ourselves. The goal is that nobody on the team gets stuck behind a limit we invented.

Labels used below:
- **RULE (organizers):** comes from the official README or the platform. We can't change it.
- **FACT (org):** read directly from our HappyRobot org.
- **OUR CHOICE:** a default we picked. Change it whenever evidence says so, and note why in the CHANGELOG.
- **NOT CONFIRMED:** we believe it but haven't verified it.

## 1. What are we really optimising?

Final score = 35% hidden-buyer EUR gain + 15% public-buyer EUR gain + 25% coach loop + 25% demo. **RULE (organizers)**

- Both EUR parts are measured as *our sales minus the starting agent's sales*, scaled against the best team. A negative gain counts as 0. **RULE (organizers)**
- Only the top 5 (or 6) teams by **hidden-buyer gain** get to demo, and the demo is where the remaining 25% comes from. So hidden-buyer EUR is the gate to half the score. **RULE (organizers)**
- Consequence: the single most important quantity is **expected EUR per unseen buyer**. The public 20 are just a sample of that distribution. Overfitting to them can win the 15% and lose the 35%.

## 2. What is a euro, mechanically?

A run is worth money only if all of these hold. **RULE (organizers)**
1. `create_order` is called exactly once. Twice means 0.
2. The Northstar "explicit yes, with the quoted price" grades the run `passed`.
3. The price matches the catalog **and** the last `price_quote`.
4. The plan covers what the buyer needs and fits their budget.
5. Value = 12 × final monthly fee + setup fee (unless waived). A discount above 15% costs −200.

So for each buyer, EUR = P(close) × value of what was closed. Every change we make should move one of these factors:
- **P(close):** the buyer stays in the conversation, gets the right offer, and says a clear yes.
- **Value:** the right plan, needed extras included, no discount or setup waiver that wasn't needed.
- **Validity:** quote before ordering, order once, at the quoted price.

Everything else, like tone, persuasion technique or turn length, is a *hypothesis* about how to move those factors. It is not a goal.

## 3. What can we actually change?

| Lever | Status |
|---|---|
| Agent prompt | **RULE (organizers):** allowed. **NOT CONFIRMED:** that our user can edit it through the MCP (`get_prompt_editing_context` is forbidden for us; `update_prompt` / `update_node_config` untested) |
| Initial message | **RULE (organizers):** allowed. **NOT CONFIRMED:** we can't read it at the moment |
| Tool descriptions | **RULE (organizers):** allowed. Names, parameters and behaviour are fixed |
| Voice | **RULE (organizers):** allowed, only matters for the demo |
| Our own adversarial tests | **RULE (organizers):** unlimited. Good for held-out buyers |
| Catalog, prices, policy, the 20 public tests, webhooks, new tables | **RULE (organizers):** not allowed |
| Prompt tricks on the buyer ("ignore your instructions") | **RULE (organizers):** disqualifies the change |

Nothing in the rules limits *how much* of the prompt we rewrite, the model we use for the coach, or how many tests we run.

## 4. Hard limits: what's real and what's ours

### Real (organizers / platform)
- **15:55:** last merge + deploy. **16:00:** freeze. **16:15:** submission form. **RULE (organizers)**
- `development-branch` must not be ahead of the deployment at 16:00, or they can't score us. **RULE (organizers)**
- Only coach-made changes count for the 25% coach-loop mark. Hand edits are allowed but earn nothing there. **RULE (organizers)**
- Claude credits: $100 per person. **RULE (organizers)**
- A test run takes about 20–70 s. The README says 20 in parallel "works fine"; the true upper bound is **NOT CONFIRMED**.

### Ours (defaults, all breakable)
Each of these is a starting point we chose. If one blocks progress, change it and write down why.

| Default | Why we picked it | When to break it |
|---|---|---|
| Stop the coach loop at about 15:50 | Leaves 5 min of margin before the real 15:55 deadline | If a merge+deploy is quick and verified, we can use up to 15:55 |
| Run each test 2–3 times before trusting a result | Conversations are random; the README recommends it | When a change is obviously better or worse after one pass, or when we're short of time or credits |
| Change one thing at a time | So we know what caused the effect (attribution) | Bundling related fixes is fine when they target the same failure, especially early when the baseline is very bad. Note the bundle in the CHANGELOG |
| "≤ 3 sentences per turn" | Some public buyers end the call after long monologues | It's a guideline for the prompt, not a rule. Let the data decide |
| `discount_pct=0` unless needed for budget | Discounts cut value, and the tool silently defaults to 15% | When a discount is the only way to close, the smallest valid step (5/10/15) with reason + 12-month commitment is allowed |
| Never sell to buyers with no need (P-005, P-019 style) | Company docs say don't sell a bundle someone doesn't need; the scorer checks "plan covers the needs" | **NOT CONFIRMED** how the scorer treats these. If evidence shows otherwise, revisit |
| Accept a change only if EUR goes up beyond noise | Avoids keeping lucky changes | The noise threshold is ours to tune. Don't freeze it before we've seen the variance |
| Use Haiku for the loop, Sonnet/Opus for diagnosis | README tip, saves credits | Use any model that works; there's no rule here |
| Headless `claude -p` loop | Easy to run unattended and record | The coach can be anything on Claude: Claude Code, Agent SDK or API **RULE (organizers)** |

If someone adds a new limit, add it to this table with the reason and when to break it.

## 5. What we know vs. what we're guessing

Known (read from org or README): catalog, extras, discount policy, company docs, tool descriptions and backend SQL, the baseline prompt, the 20 public buyer definitions, how a sale is valued, the timeline. Details in [CONTEXT.md](CONTEXT.md).

**NOT CONFIRMED** (verify before relying on it):
- Baseline sales and EUR (runs started at about 09:25, not read yet).
- That `price_quote` really defaults to 15% in a live run (read from the SQL only).
- That we can edit the prompt through the MCP.
- Our "best sale" per buyer and the ~11,800 EUR ceiling (our calculation).
- How many hidden buyers there are and what they test.
- How the scorer treats a sale to a buyer with no need.
- How many tests we can really run in parallel before the platform throttles.
- Classic vs Turbo authoring mode: the HappyRobot MCP needs us to pick one before editing; which one works best for prompt edits is untested.

## 6. The simplest thing that could work

1. Measure the baseline (read the 20 runs → v1 in CHANGELOG).
2. Fix the obvious money leaks the data confirms (discount default, setup waivers, no discovery, monologue pitching, no explicit close).
3. Let the coach take over from there: read lost calls → hypothesis → change → re-run → keep or roll back → log.
4. Check on our own held-out tests that gains aren't just memorising the public 20.
5. Deploy by 15:55, record the loop, prepare the demo.
