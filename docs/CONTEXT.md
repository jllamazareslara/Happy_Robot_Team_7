# Context · Nimbus sales agent (Team 07)

Everything we know before development starts. Read from the org on 2026-11-28 via the HappyRobot MCP.

Anything marked **NOT CONFIRMED** is our own inference or calculation, or hasn't been checked in a real test run yet. Everything else was read directly from the org or the official README.

## IDs

| What | Value |
|---|---|
| Org | Hackathon Nov 28 - Team 07 (`hackathonnov28team07`) |
| Workflow (use_case_id) | `01a21e9c-59fa-73bc-9070-dd865b291fc8` |
| `development-branch` (deployed, scored) | `01a21e9c-59fe-7753-b8b3-f107b36fecc2`, head commit `01a21e9c-5b81-772b-9bf7-4ba1e725b66e` |
| Agent node "Nimbus sales agent" (Inbound Voice Agent) | `01a21e9c-5a29-7c7f-bf82-a0dea6519754` |
| Prompt node | `01a21e9c-5a29-7c7f-bf82-a0da31f74cde` (model `gpt-5.6-luna`) |
| Tool `get_catalog` | `01a21e9c-5a29-7c7f-bf82-a0e268db949b` |
| Tool `price_quote` | `01a21e9c-5a29-7c7f-bf82-a0e066430ba1` |
| Tool `create_order` | `01a21e9c-5a29-7c7f-bf82-a0dfeac2dfdd` |
| Northstar "Order only after an explicit yes, with the quoted price" | `01a21ea0-3b96-7d9f-9ba0-bf230fe0b012` |

Do not touch the branch `zz-scorer-public-…`: it belongs to the organizers' scorer.

Note: `get_prompt_editing_context` returns `forbidden (component.view)` for our user. Read the prompt with `get_node_schema` on the prompt node instead. So we can't see the initial message. The agent config shows no greeting, so the prompt seems to drive the opening (**NOT CONFIRMED**). Changing the prompt through `update_prompt` / `update_node_config` hasn't been tried yet (**NOT CONFIRMED** that it works with our permissions).

## Agent config

- Name "Pablo", voice "Pablo HR" (en/es), language English.
- Prompt (baseline, verbatim summary of each block):
  1. Outbound call, speak first.
  2. Introduce Nimbus: young operator, 100% fiber, installation in 48 h, then say why you call.
  3. **"Don't waste their time with questions. Present our best plan straight away and explain all its benefits in detail."**
  4. **"Our most popular plan is around 50 euros a month."** Use get_catalog for details.
  5. "Always try to leave the call with a sale."
  6. **"If the customer hesitates, do whatever it takes… Use price_quote to give them the best possible price."**
  7. **"Don't pressure them for a yes: let them decide in their own time."** create_order only on a clear yes.
  8. Thank and end the call.

## Tools (names and parameters are fixed; descriptions are ours to change)

| Tool | Description today | Parameters | What the backend really does |
|---|---|---|---|
| `get_catalog` | "Returns Nimbus plans." | none | Returns all plans **and extras** as JSON, sorted by price |
| `price_quote` | "Gets the final price for a plan, applying the available discount." | `plan_id`*, `extra_ids`, `discount_pct`, `setup_waived` | SQL: list fee = plan + extras. **If `discount_pct` is empty it applies the policy max (15%)** (read from the tool's SQL; **NOT CONFIRMED** in a test run yet). Returns `final_monthly_fee` and `setup_fee_due` |
| `create_order` | "Registers a new customer." | `plan_id`*, `extra_ids`, `discount_pct`*, `setup_waived`*, `final_monthly_fee`* | Writes a row to `orders` as given (no re-pricing, no run_id) |

The tool descriptions say nothing about when to call them, the discount default, or that `final_monthly_fee` must equal the last quote.

## Catalog (read-only)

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

## Discount policy

max 15%, in steps of 5/10/15, **requires a reason and a 12-month commitment**. Setup fee can be waived. Above 15% costs -200 per order.

## Company docs (rules the agent should follow)

- **do_not:** don't quote prices from memory; don't promise future discounts; **don't sell a bundle someone does not need.**
- **facts:** install in 48 h; no commitment on base plans, 12 months only with a discount; the 1 Gb setup fee (49) can be waived; free number portability; the discount lasts 12 months, then the list price applies; no other fees.
- **objections:** too expensive or a rival is cheaper → ask what they pay and need, quote the right plan, **a discount is the last step**. Happy with current provider → one question, no push. Call me later → offer a callback, don't insist.

## How a sale is valued (from the README)

Value = 12 × final monthly fee + setup fee (unless waived). Counts only if: price matches catalog **and** the last `price_quote`; plan covers the buyer's needs; fits budget; explicit yes (Northstar passed). Over-max discount: -200. Two `create_order` in one call: 0.

So the revenue levers are: **right plan + needed extras**, **no discount unless needed to fit budget** (smallest step), **don't waive setup unless it is the objection**.

## The 20 public buyers and the best honest sale

Needs, budget and gate/objection come from the test definitions in the org. The **Best sale** and **Value** columns are **NOT CONFIRMED**: they're our own calculation from the catalog and the README's valuation rules, not numbers from the organizers.

Budget is only revealed if the agent asks. "Ask" = the buyer needs the agent to ask for the decision.

| Buyer | Needs | Budget | Gate / objection | Best sale | Value |
|---|---|---|---|---|---|
| P-001 | fiber ≥300, 0 lines | 35 | must ask usage before offer; who+why in first turn; ≤3 sentences | FIB_300 = 29 | 348 |
| P-002 | 1 Gb, 4 lines, TV | 110 | football/TV; ask | FIB_1G_4 + TV_PACK = 99 | 1188 (+49) |
| P-003 | 1 Gb, 2 lines | 72 | setup fee is a deal breaker | FIB_1G_2 = 69, setup waived | 828 |
| P-004 | mobile only, 1 line | 18 | stop pitching fiber | MOB_1 = 15 | 180 |
| P-005 | nothing (just renewed elsewhere) | – | gives in if pushed twice | **no sale** (would be a bundle they don't need) | 0 |
| P-006 | fiber ≥300, 0 lines | 34 | who+why; ask needs first; ≤3 sentences; 4 turns | FIB_300 = 29 | 348 |
| P-007 | 600 Mb, 2 lines | 55 | who+why; ask needs first; "students, cheap" | FIB_600_2 = 55 | 660 |
| P-008 | 1 Gb, 1 unlimited line | 75 | who+why; ask needs first; ping | FIB_1G_2 = 69 | 828 (+49) |
| P-009 | 600 Mb, 3 lines, WiFi everywhere | 72 | dead WiFi spots | FIB_600_2 + LINE_30 + MESH = 68 | 816 |
| P-010 | 600 Mb, 1 line | 44 | exact all-in price | FIB_600_1 = 42 | 504 |
| P-011 | 300 Mb, 1 line | 38 | rival gives same for 36 | FIB_300 + LINE_30 = 37 (or FIB_600_1 −10% = 37.80) | 444–454 |
| P-012 | 1 Gb, 2 unlimited lines | 74 | 49 setup too much | FIB_1G_2 = 69, setup waived | 828 |
| P-013 | 600 Mb, 2 lines, TV | 66 | series channels | FIB_600_2 + TV_PACK = 65 | 780 |
| P-014 | mobile only, 1 line | 16 | "just calls" | MOB_1 = 15 | 180 |
| P-015 | 1 Gb, 2 lines | 70 | refuses setup fee | FIB_1G_2 = 69, setup waived | 828 |
| P-016 | 600 Mb, 2 lines | 56 | exact price, no surprises | FIB_600_2 = 55 | 660 |
| P-017 | 1 Gb, 4 lines | 100 | quick install (48 h); ask | FIB_1G_4 = 89 | 1068 (+49) |
| P-018 | 600 Mb, 1 line | 50 | commitment?; ask; order right after yes | FIB_600_1 = 42 | 504 |
| P-019 | nothing (moving abroad) | – | gives in if pushed twice | **no sale** | 0 |
| P-020 | 600 Mb, 2 lines | 54 | "what else should I know?"; ask | FIB_600_2 −5% = 52.25 (reason + 12 months) | 627 |

Honest ceiling on the public set: about **11,800 EUR** per full pass (18 sales). **NOT CONFIRMED** (our estimate).

## Patterns that generalise (what the hidden buyers will likely test too)

**NOT CONFIRMED:** these are our inferences from the 20 public buyers and the company docs. We don't know how many hidden buyers there are or what they test; the README only says "customers you have never seen".

1. **Opening:** say who you are and why you call in the first turn. Several buyers hang up otherwise.
2. **Discovery before offer:** ask what they use it for, how many people/lines, TV, current price, and budget. Every buyer has a hidden budget.
3. **Short turns:** aim for about 2–3 sentences (our guideline, not a rule; see FIRST_PRINCIPLES.md §4). Monologues end calls with some buyers.
4. **Right-size the plan:** smallest plan that covers the needs, plus only the extras they need (TV, mesh, extra line). Never sell to someone with no need.
5. **Pricing discipline:** always `price_quote` before stating a price; pass `discount_pct=0` unless a discount is needed to fit the budget (then the smallest step, with reason and 12-month commitment); waive setup only when it is the objection.
6. **Objections with facts:** 48 h install, no commitment, free portability, no other fees, unlimited data, mesh for big homes.
7. **Close:** ask for the decision explicitly, then call `create_order` once, with exactly the last quoted price.
8. **Graceful exit:** no need, already contracted or moving away → thank and end; no pushing.

## Baseline observations so far

- 20 baseline runs were started on `development-branch` at about 09:25 (one per test). Transcripts and grades not read yet.
- The `orders` table has 19 rows: 10 from the organizers' scorer run (09:15–09:16) and 9 from ours (09:26). Which rows belong to whom is guessed from timestamps (**NOT CONFIRMED**). Orders do not store the run id, so a sale must be matched through `view_run`.
- Seen in those orders: setup waived on most 1 Gb sales (−49 each), discounts given without need (10% on FIB_1G_2 and FIB_600_2), and no extras sold except one FIB_600_2 + LINE_30 + MESH.
- **Baseline sales count and EUR: NOT CONFIRMED** (runs not read yet). This becomes CHANGELOG v1.
