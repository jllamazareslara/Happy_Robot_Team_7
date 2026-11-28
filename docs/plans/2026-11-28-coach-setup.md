# 2026-11-28 · Coach setup (Team 07)

## Goal
Build a Claude coach that improves the Nimbus sales agent on its own (run tests, read lost calls, change prompt/tool descriptions on a branch, compare, merge+deploy or roll back, log to CHANGELOG.md). Freeze 16:00, last deploy 15:55.

## Done
- HappyRobot MCP added (local scope) and authenticated; `get_connection_info` returns org "Hackathon Nov 28 - Team 07".
- Starter repo cloned here; `origin` = github.com/jllamazareslara/Happy_Robot_Team_7 (private, team leader Juan Llamazares), `upstream` = happyrobot-ai starter. Team repo history merged locally. **Not pushed.**
- All context read and written to `docs/1-KNOWN.md` and `docs/3-WORKING.md`: IDs, prompt, tool descriptions and backend SQL, catalog, extras, discount policy, company docs, Northstar, the 20 buyers with best honest sale (ceiling ~11,800 EUR), generalisable patterns.
- 20 baseline runs started on development-branch ~09:25 (one per test). Results NOT yet read.

## In progress
- Nothing half-edited. User wants context complete before development; next is agreeing the plan.

## Next steps
1. Read baseline run grades: `get_adversarial_test_runs` per test (test IDs in get_adversarial_tests, use branchId of development-branch), then `view_run` on lost ones. Record sales/EUR → CHANGELOG v1.
2. Write `docs/PLAN.md` (ranked work list from docs/3-WORKING.md patterns) and get user OK.
3. Ask team split (user, Juan Llamazares, Pablo Sala).
4. Build coach: `coach/score.py` (uv, tests) deterministic accept/reject; root CLAUDE.md + coach-iteration skill; headless `claude -p` loop, stopping at about 15:50 by default (our margin; the real deadline is 15:55, see docs/3-WORKING.md "Our defaults"); LEARNINGS.md for the demo question.
5. Commit + push only when user asks.

## Gotchas found
- `get_prompt_editing_context` → forbidden (component.view). Read prompt via `get_node_schema` on prompt node `01a21e9c-5a29-7c7f-bf82-a0da31f74cde`. Edit likely via `update_node_config`/`update_prompt` — untested.
- `price_quote` defaults to the 15% max discount when `discount_pct` is empty → biggest silent revenue leak.
- HappyRobot MCP asks for Classic/Turbo authoring mode before any authoring; must ask the user and start an authoring session.
- `query_twin` on `company_docs` required approval (it's read-only; user's instruction covered it).
- `orders` has no run_id; match sales via `view_run`.
- Don't touch branch `zz-scorer-public-…` (organizers').
- Mid-session user pasted notes from another assistant listing "still missing" items; all are answered in docs/1-KNOWN.md (access = MCP, deployed = `create_deployment` from development-branch, repo private OK with judge access per README).

## Git status
Uncommitted: `docs/1-KNOWN.md` and `docs/3-WORKING.md`, this file (plus the local merge commit, unpushed).

## Update 10:40 · user's own research
- User shared a briefing (event pages, scoring, sales-technique research: Gong, Voss, Gap Selling, SPIN, Sandler, Challenger; LLM self-improvement papers). Now folded into `docs/3-WORKING.md`.
- Corrections vs the docs: "Pablo" in the demo criterion is the HappyRobot sales agent (voice web call), NOT teammate Pablo Sala. Most open questions in the briefing (§7) are answered in docs/1-KNOWN.md: outbound telecom sales (Nimbus), access via MCP, buyers = LLM personas run as adversarial tests (text, ~40 s, run in parallel), EUR = 12 × monthly + setup if not waived, deploy = merge to development-branch + create_deployment, editable = prompt, initial message, tool descriptions only.
- Good ideas to keep: strategy library the coach picks from (techniques as hypotheses, not hand edits); held-out synthetic buyers via our own adversarial tests; paired multi-seed comparison with noise threshold; outcome-based (EUR) acceptance, never LLM opinion; coach logs "found without being told" moments for the demo.
