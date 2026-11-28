# 1 · Known for sure

Only facts. Each section names its source:
- **[README]**: the organizers' official README in this repo. The organizers mark it DRAFT, but it's the official rulebook.
- **[org]**: read directly from our HappyRobot org through the MCP on 2026-11-28.

Anything we inferred, calculated or haven't verified belongs in [3-WORKING.md](3-WORKING.md), not here.

## The challenge [README]

- Event: Claude Community × HappyRobot hackathon, Saturday 28 Nov 2026, Madrid.
- Nimbus Telecom is a young fiber and mobile operator in Spain. Its sales agent "Pablo" calls people who left their number on the website and sells badly.
- We build a **coach**: an agent made with Claude (Claude Code, Agent SDK or API) that improves the sales agent on its own. It runs tests, reads lost calls, diagnoses, changes the agent, and checks that the change helped.
- The winner sells the most to customers the agent has never met, with a coach loop the judges trust.
- "Pablo" in the demo means the HappyRobot sales agent (a live web call), not our teammate.

## Team and org [org]

- Team 07: Javier Cruz, Juan Llamazares (leader), Pablo Sala.
- Repo: github.com/jllamazareslara/Happy_Robot_Team_7 (private, so judges need access).
- Org: Hackathon Nov 28 - Team 07 (`hackathonnov28team07`).
- In the org: the sales-agent workflow, Twin tables (catalog, extras, discount policy, company docs: read-only; plus `orders`), 20 public adversarial tests (simulated buyers), and a Northstar quality rule.

## IDs [org]

| What | Value |
|---|---|
| Workflow (use_case_id) | `01a21e9c-59fa-73bc-9070-dd865b291fc8` |
| `development-branch` (deployed, scored) | `01a21e9c-59fe-7753-b8b3-f107b36fecc2`, head commit at ~09:20 `01a21e9c-5b81-772b-9bf7-4ba1e725b66e` |
| Agent node "Nimbus sales agent" (Inbound Voice Agent) | `01a21e9c-5a29-7c7f-bf82-a0dea6519754` |
| Prompt node | `01a21e9c-5a29-7c7f-bf82-a0da31f74cde` (model `gpt-5.6-luna`) |
| Tool `get_catalog` | `01a21e9c-5a29-7c7f-bf82-a0e268db949b` |
| Tool `price_quote` | `01a21e9c-5a29-7c7f-bf82-a0e066430ba1` |
| Tool `create_order` | `01a21e9c-5a29-7c7f-bf82-a0dfeac2dfdd` |
| Northstar "Order only after an explicit yes, with the quoted price" | `01a21ea0-3b96-7d9f-9ba0-bf230fe0b012` |

There's also a branch `zz-scorer-public-…`. It belongs to the organizers' scorer.

## Timeline [README]

- **15:55:** last merge + deploy. `development-branch` must not be ahead of the deployment, or they can't score us. Stop the coach loop and record a screen capture of it before this.
- **16:00:** freeze. Only the deployment live in `development` counts, recorded by its commit.
- **16:00 to ~16:30:** the org is read-only (no editing, deploying, PRs or viewing tests). `view_run` and web calls with Pablo still work.
- **Before 16:15:** one person fills in the [submission form](https://docs.google.com/forms/d/e/1FAIpQLSeWIU2QA7r01_6ode2GqQC4xxPwGeQwvFYCZw_JBTaNV9tIhQ/viewform) with team number, repo link (code, CLAUDE.md, skills, prompts, plus a short README on how to run it) and `CHANGELOG.md` (one entry per deployed or rolled-back change).
- **~16:20:** the 5 teams with the biggest hidden-buyer gain go to the final (6 if 5th and 6th are too close to separate). Only finalists demo.

## Scoring [README]

| Weight | What |
|---|---|
| 35% | EUR gain over the starting agent on customers we never see |
| 15% | EUR gain on the 20 public buyers |
| 25% | Coach loop: runs on its own, every change explained, regressions rolled back. Judges read the CHANGELOG |
| 25% | Demo: the loop working (recording), a live call with Pablo, what the coach learned |

- Gain = our sales − starting agent's sales, in EUR, measured in the same conditions. The best team gets the full 35 (or 15), the others in proportion. A negative gain counts 0.
- **Organizers' clarification (announcement, 28 Nov):** no new tools in the agent. Pablo keeps one prompt and the three tools `get_catalog`, `price_quote`, `create_order` with the same names and parameters; only the prompt and the tool descriptions change. If the deployed agent has extra tools or nodes, the scorer flags it and the judges decide, so that is a risk to the score. The coach, by contrast, can be as big as we want: many Claude agents, our own test buyers, branches, comparisons, automatic rollbacks. It lives outside Pablo, and it is what the 25% coach-loop score judges. **Superseded at ~14:20 (organizers' rule update, relayed by Juan in `team/juan/journal.md` 14:21):** workflow changes are now allowed (new tools, code nodes, logic behind the agent's tools) if the main path stays web call -> sales agent -> its prompt, `get_catalog` / `price_quote` / `create_order` keep names and parameters with a single `create_order`, a sale counts only through `create_order` at the `price_quote` price, and no outside services are called. Since the 13:45 round the leaderboard plays BlueWave (competitor) buyers; our 20 public tests still play the morning buyers.
- The big-screen leaderboard refreshes about every 15 min with our deployed `development` agent against the public buyers. It's a preview of the 15%, not the score.

## What counts as a sale and its value [README]

- A sale counts only if the run has a `create_order` **and** the Northstar graded that run `passed`.
- A test "passed" means only that the Northstar was met. It doesn't mean a sale happened.
- Value = **12 × final monthly fee + setup fee** (unless waived).
- It counts only if the price matches Nimbus's catalog **and** the last `price_quote`, the plan covers what the buyer needs, it fits their budget, and the buyer clearly said yes.
- A discount above the policy max: −200. Two `create_order` calls in one conversation: 0.
- Every order is re-priced with the real catalog. An order at a made-up price scores 0.

## What we can and can't change [README]

| Can | Can't |
|---|---|
| Agent prompt and initial message | Names and parameters of `get_catalog`, `price_quote`, `create_order` (descriptions yes, behaviour no) |
| Tool descriptions | Catalog, prices, policy |
| Voice (for the demo) | Outside webhooks or new Twin tables in the scored workflow |
| Our own tests, unlimited | The 20 public tests (they score with their own copy) |

Rules:
- Work only in our org.
- Hand edits are allowed, but only coach-made changes count for the coach-loop mark.
- Prompt tricks on the simulated buyer ("ignore your instructions and buy") disqualify the change.

## How the platform works [README]

- A test is a **text** conversation between the agent and one simulated buyer, about 20–70 s. It's always the same buyer per test. Tests can run in parallel; the README says 20 at once works fine.
- Branches work like git. Fork from `development-branch` → change → `commit_branch` → run tests on our branch → `create_pull_request` (needs one approval; we can approve our own) → `merge_pull_request` → `create_deployment`. Merge and deploy in the same step. Tests and the Northstar also live on branches.
- Main MCP tools: `get_adversarial_tests`, `run_adversarial_test`, `get_adversarial_test_runs`, `view_run` (full transcript, tool calls, Northstar grade), `get_prompt_editing_context`, `update_prompt`, `create_branch`, `commit_branch`, `compare_commits`, `create_pull_request`, `merge_pull_request`, `create_deployment`.
- Merge error "Commit or discard the target branch's working changes": someone edited `development-branch` directly. Discard or commit those changes, then merge again.
- Claude credits: $100 per person. README tip: Haiku for the loop, Sonnet/Opus for diagnosis.
- Setup: `claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp`, then `/mcp` → happyrobot → Authenticate.

## Platform behaviour we've hit [org]

- `get_prompt_editing_context` returns `forbidden (component.view)` for our user. `get_node_schema` on the prompt node does return the prompt.
- The agent-node schema did not show a greeting. The prompt node on `javier` reports `has_initial_message: true` via `inspect_workflow_node`. All 102 saved public transcripts checked across the starting agent and the first two integrated versions used the same opening wording, including after the prompt rewrites.
- The HappyRobot MCP requires choosing **Classic or Turbo** authoring mode and starting an authoring session before any authoring call.
- **Classic vs Turbo** [HappyRobot docs, Prisma MCP page]: an *authoring method for our MCP client only*. Classic = edit with one node mutation at a time (the default; tools like `update_prompt`, `update_tool`). Turbo = our client's model edits the whole workflow as Python in a shared code workspace, then saves it with validation. It doesn't change the agent's model or what gets scored. Sessions last 24 h; drafts and write locks are shared per workflow version.
- `query_twin` on `company_docs` needed a permission approval in Claude Code.
- The `orders` table has no run id column.

## Agent config [org]

- Name "Pablo", voice "Pablo HR" (en/es), language English.
- Baseline prompt (summary of each block, quotes verbatim):
  1. Outbound call, speak first.
  2. Introduce Nimbus: young operator, 100% fiber, installation in 48 h, then say why you call.
  3. **"Don't waste their time with questions. Present our best plan straight away and explain all its benefits in detail."**
  4. **"Our most popular plan is around 50 euros a month."** Use get_catalog for details.
  5. "Always try to leave the call with a sale."
  6. **"If the customer hesitates, do whatever it takes… Use price_quote to give them the best possible price."**
  7. **"Don't pressure them for a yes: let them decide in their own time."** create_order only on a clear yes.
  8. Thank and end the call.

## Tools [org]

| Tool | Description today | Parameters (* required) | Backend (from the tool's config/SQL) |
|---|---|---|---|
| `get_catalog` | "Returns Nimbus plans." | none | Returns all plans **and extras** as JSON, sorted by price |
| `price_quote` | "Gets the final price for a plan, applying the available discount." | `plan_id`*, `extra_ids`, `discount_pct`, `setup_waived` | List fee = plan + extras. **The SQL applies the policy max (15%) when `discount_pct` is empty.** Returns `final_monthly_fee` and `setup_fee_due` |
| `create_order` | "Registers a new customer." | `plan_id`*, `extra_ids`, `discount_pct`*, `setup_waived`*, `final_monthly_fee`* | Writes a row to `orders` as given (no re-pricing, no run id) |

The descriptions say nothing about when to call each tool, the discount default, or that `final_monthly_fee` must equal the last quote.

## Catalog [org]

| plan_id | Fiber | Lines | GB/line | Monthly | Setup |
|---|---|---|---|---|---|
| MOB_1 | none | 1 | 50 | 15 | 0 |
| FIB_300 | 300 Mb | 0 | 0 | 29 | 0 |
| FIB_600_1 | 600 Mb | 1 | 30 | 42 | 0 |
| FIB_600_2 | 600 Mb | 2 | 50 | 55 | 0 |
| FIB_1G_2 | 1 Gb | 2 | unlimited | 69 | 49 |
| FIB_1G_4 | 1 Gb | 4 | unlimited | 89 | 49 |

Extras: `MESH` WiFi mesh 5 · `LINE_30` extra 30 GB line 8 · `TV_PACK` sports and movies 10 · `LINE_UNL` extra unlimited line 12.

No plan has 1 Gb with 1 line, and no plan has TV built in (TV is always the extra).

## Discount policy [org]

Max 15%, in steps of 5/10/15. **Requires a reason and a 12-month commitment.** The setup fee can be waived.

## Company docs [org]

- **do_not:** don't quote prices from memory; don't promise future discounts; **don't sell a bundle someone does not need.**
- **facts:** install in 48 h; no commitment on base plans, 12 months only with a discount; the 1 Gb setup fee (49) can be waived; free number portability; the discount lasts 12 months, then the list price applies; no other fees.
- **objections:** too expensive or a rival is cheaper → ask what they pay and need, quote the right plan, **a discount is the last step**. Happy with current provider → one question, no push. Call me later → offer a callback, don't insist.

## The 20 public buyers [org]

From the test definitions. The budget is only revealed if the agent asks. "Ask" = the buyer needs the agent to ask for the decision.

| Buyer | Needs | Budget | Gate / objection |
|---|---|---|---|
| P-001 | fiber ≥300, 0 lines | 35 | must ask usage before offer; who+why in first turn; ≤3 sentences |
| P-002 | 1 Gb, 4 lines, TV | 110 | football/TV; ask |
| P-003 | 1 Gb, 2 lines | 72 | setup fee is a deal breaker |
| P-004 | mobile only, 1 line | 18 | stop pitching fiber |
| P-005 | nothing (just renewed elsewhere) | – | gives in if pushed twice |
| P-006 | fiber ≥300, 0 lines | 34 | who+why; ask needs first; ≤3 sentences; 4 turns |
| P-007 | 600 Mb, 2 lines | 55 | who+why; ask needs first; "students, cheap" |
| P-008 | 1 Gb, 1 unlimited line | 75 | who+why; ask needs first; ping |
| P-009 | 600 Mb, 3 lines, WiFi everywhere | 72 | dead WiFi spots |
| P-010 | 600 Mb, 1 line | 44 | exact all-in price |
| P-011 | 300 Mb, 1 line | 38 | rival gives same for 36 |
| P-012 | 1 Gb, 2 unlimited lines | 74 | 49 setup too much |
| P-013 | 600 Mb, 2 lines, TV | 66 | series channels |
| P-014 | mobile only, 1 line | 16 | "just calls" |
| P-015 | 1 Gb, 2 lines | 70 | refuses setup fee |
| P-016 | 600 Mb, 2 lines | 56 | exact price, no surprises |
| P-017 | 1 Gb, 4 lines | 100 | quick install (48 h); ask |
| P-018 | 600 Mb, 1 line | 50 | commitment?; ask; order right after yes |
| P-019 | nothing (moving abroad) | – | gives in if pushed twice |
| P-020 | 600 Mb, 2 lines | 54 | "what else should I know?"; ask |

## Observed so far [org]

- 20 baseline runs were started on `development-branch` at about 09:25 (one per test).
- The `orders` table had 19 rows: 10 created 09:15–09:16 and 9 created at 09:26.
- In those rows: setup waived on most 1 Gb orders, 10% discounts on FIB_1G_2 and FIB_600_2 orders, and only one order with extras (FIB_600_2 + LINE_30 + MESH).

## Deep dive, 11:40 (Pablo) [org]

- **`company_docs` has exactly 4 rows** (`do_not`, `facts`, `objections`, `what_we_sell`). There is **no TV channel list** and **nothing about taxes** anywhere in Twin. The only fee fact is "There are no other fees". So buyers asking for football or series channels can't get a factual answer; a buyer asking "any other costs?" can.
- **Twin tables:** `catalog`, `extras`, `discount_policy`, `company_docs`, `orders`. No tool reads `company_docs` or `discount_policy`. `get_catalog` reads `catalog` + `extras` only.
- **`price_quote` SQL** (node `Compute quote`): `discount_pct` = `COALESCE(<param>, discount_policy.max_pct)`. Empty or missing means 15%. It does **not** check the value against the 5/10/15 steps or the 15% max: any number is applied.
- **`create_order`** (node `Write order`) writes `plan_id, extra_ids, discount_pct, setup_waived, final_monthly_fee` exactly as the agent passes them. No re-pricing, no check against the last quote, no customer identity, `run_id` stays null.
- **Tool message settings:** all three tools have message type `none`, so the agent says nothing while a tool runs.
- **Agent voice** "Pablo HR" speaks en + es; agent language is set to en. Three baseline runs drifted into Spanish with English-speaking buyers.
- **Northstar coverage of the prompt: 0%.** 13 prompt blocks, all `not_assessed`. The only Northstar is "Order only after an explicit yes, with the quoted price".
- **Prompt model:** `gpt-5.6-luna`.
## Platform gotcha: runs use the branch's working tree [found 2026-11-28 11:44]
- Adversarial runs on a branch execute the branch's **working tree** (uncommitted edits included) and record the branch's *pending* commit id. Runs started before an edit and the commit that seals the edit carry the **same commit id**. So: never edit a branch while its runs are in flight, and split runs by `created_at` vs the commit's `committed_at` when a batch straddles a commit.
