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

## Update 11:30 · Javier's branch ready
**Goal:** Javier improves the agent on his own HappyRobot branch, following the team process in `WORKFLOW.md`, `CLAUDE.md` and `BOARD.md` (teammates added these, plus `scripts/score.py`, `scripts/sync.sh`, `/watch`, agents and the baseline diagnosis).

**Done**
- Docs split into `docs/1-KNOWN.md`, `2-PRINCIPLES.md`, `3-WORKING.md`, `BUYERS.md`, `research/`. All on `main`.
- Baseline (teammates): 4886 EUR per pass, 8 of 20 valid sales. See `diagnostics/development-branch/01a21ea0-6f9a.md`.
- Classic authoring session opened: `f96c9be5-af1a-43e0-9fbd-eb7d5ee83cba` (expires 2026-11-29 10:24 UTC; a new chat should start its own Classic session).
- HappyRobot branch **`javier-facts`** created from `development-branch`: id `01a221af-da0e-76d0-81aa-446c747f02e7`. Recorded in `team/javier/journal.md`, synced (`bb0d5be`).

**In progress:** nothing half-done.

**Next steps**
1. Update `BOARD.md` is the steward's job; only check that it shows Javier on `javier-facts`.
2. Write the hypothesis in `team/javier/journal.md`: Pattern 1 (agent can't answer commitment / price lock after 12 months / taxes / TV channel questions, ~4156 EUR). Lever: add the company-docs facts to the prompt (no buyer details).
3. Read the live prompt (`get_node_schema` on prompt node `01a21e9c-5a29-7c7f-bf82-a0da31f74cde` with branchId of javier-facts), edit with `update_prompt` / `update_node_config` (Classic, pass the session id), `commit_branch`.
4. Run the 20 buyers twice on `javier-facts`, then `/loop 5m /watch javier javier-facts`.
5. Held-out buyers: user is getting 8–10 variants from another assistant built on `docs/BUYERS.md`; add them with `create_adversarial_test` on `javier-facts`.
6. Merge into `development-branch` is a team decision (ask the human).

**Gotchas found**
- Team rule: push straight to `main` with `scripts/sync.sh`; no GitHub branches. The GitHub branch `javi` I created earlier is unused. Ask the user before deleting it.
- Branch naming in HappyRobot: `javier-<topic>`.
- Write only in the paths `WORKFLOW.md` lists (`team/javier/`, `docs/`).
