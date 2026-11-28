# 2026-11-28 · Javier's plan: build and test on our own branch

Goal: raise EUR from valid sales on buyers the agent has never met, proven by our own measurements. Last merge and deploy 15:55.

## Branches

| Where | Name | Id / ref | Forked from |
|---|---|---|---|
| HappyRobot | `javier` | `01a221b9-a592-7f31-83ce-c39ceb87cb9f` | `development-branch` head `01a21e9c-5b81` |
| GitHub | `javier` | `origin/javier` | `main` @ `38c12c5` |

- `javier-facts` (`01a221af-…`) stays as-is, unused. `javi` on GitHub is stale and unused.
- Juan is on `juan-discovery` (Pattern 2: asking questions before pitching). We stay off discovery to avoid overlap.
- **Team-rule deviation:** `WORKFLOW.md` says push to `main` via `scripts/sync.sh`. On our branch we push with `git push origin javier`. `/watch` step 9 calls `sync.sh`, which pushes `HEAD:main`. Run from our branch, it would put our commits on `main`. So we either run `/watch` from a `main` checkout, or add a branch argument to `sync.sh` (needs the team's OK, since it's a shared script).

## The loop (one change at a time)

1. Write the hypothesis in `team/javier/journal.md`.
2. Edit the prompt or tool descriptions on HappyRobot `javier`, then `commit_branch`.
3. Run 20 public buyers × 2, plus held-out buyers × 2, on `javier`.
4. Collect, then `scripts/score.py runs/javier/<new> runs/development-branch/<base>` for a paired comparison.
5. **Keep** if mean EUR per pass rises above noise (more than one buyer flipping by chance) and no buyer that used to sell stops selling in both runs. Otherwise revert (`revert_commit`) and log why.
6. Push the repo notes to `origin/javier`.

## Build steps (ours to build)

| # | What | Done when |
|---|---|---|
| B1 | **Held-out buyers:** 10 own adversarial tests on HappyRobot `javier`, written from the generalisable patterns in `docs/BUYERS.md` (not copies of public buyers). Types: budget below the obvious plan, setup-fee objector, discount fisher, mobile-only, family needing extra lines, big house (MESH), TV watcher, "send me an email" deferrer, polite no-need, commitment-worrier | 10 tests exist on `javier`, each run once on the baseline |
| B2 | **Held-out scoring:** `team/javier/heldout.json` in the same format as `data/buyers.json`, plus a `--buyers <file>` flag for `score.py` (small change to a shared script, told to the team) | `score.py --buyers team/javier/heldout.json runs/javier/<c>` prints a scorecard |
| B3 | **Batch runner:** a checklist the session follows to start N runs per test on a branch and wait for them (MCP only, no new dependencies) | One command or instruction runs 30 tests × 2 |
| B4 | **Baseline on held-out:** held-out buyers × 2 on the untouched agent | Baseline EUR per pass for held-out recorded in the journal |

## Changes to test (ranked by EUR at stake, one commit each)

| # | Change (lever) | Targets | At stake |
|---|---|---|---|
| C1 | **Facts + "when you don't know":** prompt section with company-docs facts (no commitment on base plans; 12 months only with a discount; discount lasts 12 months, then list price; free portability; no other fees; install in 48 h; TV_PACK = sports and movies). If asked something not covered: say so, offer written confirmation or a callback, and still ask for the decision | P-001, 010, 016, 020 (+ 002, 013 partly) | ~4,156 |
| C2 | **Pricing discipline (tool descriptions):** `price_quote`: always pass `discount_pct` (0 unless a discount is justified, since empty means 15%); `create_order`: only after an explicit yes, with the exact `final_monthly_fee` of the last quote | P-018 (no quote), P-011, P-020, P-003 over-discounting | ~1,100 + margin on every sale |
| C3 | **Close:** after the quote, ask for the decision in one line ("That's X a month. Shall I activate it now?") | buyers marked "ask" | medium |
| C4 | **Right-fit plan:** never sell lines or speed nobody asked for; extras only on a stated need | P-008, P-003, P-015 | ~900 |

C3 and C4 brush against Juan's discovery work. Check `BOARD.md` before starting them.

## Timeline

| By | Done |
|---|---|
| 12:15 | B1 + B2, held-out baseline started |
| 12:45 | C1 committed, measured (2 runs per buyer), keep or revert |
| 13:30 | C2 measured |
| 14:15 | C3 measured |
| 15:00 | C4 measured, or stop if no time |
| 15:15 | Present the best stack to the team. Merge + deploy is a team decision (PR into `development-branch`, deploy, `CHANGELOG.md`) |
| 15:55 | Last deploy |

## Guardrails

- Change only the prompt, initial message and tool descriptions. Never tool names or parameters, the model, the 20 public tests or `zz-scorer-public-…`.
- No public buyer names, budgets or details in the prompt. Nothing that games the simulated buyer.
- Facts come only from `company_docs`. If a fact isn't there (e.g. taxes, channel lists), the agent says it will confirm in writing, and never invents an answer.
