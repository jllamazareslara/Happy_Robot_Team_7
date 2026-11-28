# 2026-11-28 · Javier's plan: build and test on our own branch

Goal: raise EUR from valid sales on buyers the agent has never met, proven by our own measurements. Last merge and deploy 15:55.

## Active plan · integrated candidate on Javier

The integrated candidate supersedes the earlier sequential C2–C5 plan. C1 alone was rolled back. Keep its verified company facts short and evaluate them alongside the other four changes as one call flow.

| Lever | First candidate | Check in the runs |
|---|---|---|
| Discovery | Say who is calling and why, then ask one focused needs question. Use known answers and keep turns short. | The customer hears the purpose immediately and gets an offer based on stated needs. |
| Plan fit | Use the catalog to choose the lowest list-price offer that covers the stated needs. Add lines, mesh or TV only when needed. | The quoted plan covers the needs and fits the budget without unnecessary extras. |
| Pricing | Quote with an explicit zero discount first. Requote changes. Use a setup waiver for a setup objection and the smallest policy discount that closes a stated monthly gap. | Every price comes from a tool quote. Discounts include the term and price afterward. |
| Company facts | Answer relevant questions from the verified facts. Offer written confirmation for unsupported details. | No invented tax, channel, speed or price guarantees. |
| Close | Present the terms briefly, ask for a decision, and order once after explicit acceptance of the current quote. | No double orders, unquoted orders or orders without consent. |

1. Commit the complete candidate on HappyRobot `javier`. Verify the sealed prompt and tool descriptions against the proposed text and compare the model and tool schemas against the baseline.
2. Run the same 20 public and 10 held-out buyers twice. Compare each cohort with its two-run baseline. Collect by branch and run ID and freeze the branch until the calls finish. Track missing audits separately and give unaudited orders zero in the measured score.
3. Use buyer-level EUR, consent and quote failures, and the unchanged baseline noise to choose the next revision. If the combined candidate falls short, use public transcripts to identify which section to tighten. Use held-out scores as an independent check. If time permits, run a third replicate on both sides before choosing the best candidate.
4. Aim for a measured combined version by 14:30 and confirmation by 15:15. Give the team the combined score, the best single-branch score on matched evidence, and the tradeoffs. The team coach owns integration and the human-approved deploy before 15:55.

The first measured batch exposed two follow-ups. The consent and setup-waiver revision scored worse on the held-out cohort and introduced a duplicate order, so the first candidate is restored on `javier` as the base for further tests. The next plan-fit experiment should require comparing eligible base plans plus necessary extras before quoting and preserving every stated minimum when changing an offer. For examples, see the public P-008 and P-011 transcripts in `runs/javier/integrated-01a221de-c6f0/`. Separately verify that the order instruction remains explicit about stopping after the first order tool call. Use the held-out cohort only to check the resulting change.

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

## Changes to test (we build the full agent ourselves)

Decision (Javier, 11:55): no lanes. We build every lever on `javier` ourselves and compare against teammates at the end. We **read** teammates' runs (`runs/juan-discovery/`, `runs/pablo-pricing/`, their diagnostics/impact files) as extra evidence for what works, but don't wait on them or copy them unmeasured. Our edits can touch any section.

| # | Change (lever) | Targets | At stake |
|---|---|---|---|
| C1 | **Facts + "when you don't know"** (committed `01a221b9-a594`, runs in `runs/javier/01a221c1-2b0f/`) | P-001, 010, 016, 020 (+002, 013) | ~4,156 |
| C2 | **Pricing discipline:** `price_quote` description (always pass `discount_pct`, 0 by default; smallest step only for a stated budget gap, with reason and 12-month commitment; waive setup only if it's the objection; quote before saying any price); `create_order` (exactly once, after a clear yes, same params and fee as the last quote); remove "around 50 euros" and "do whatever it takes / best possible price" | P-018, P-011, P-020, P-003, every sale's margin | ~1,100+ |
| C3 | **Close:** after the quote, ask for the decision in one line; replace "don't pressure them for a yes"; one polite attempt then let go if there's no need | buyers needing the ask, P-005/P-019 | medium |
| C4 | **Discovery:** who and why in turn 1, ≤3 sentences per turn, one merged needs question (usage, people/lines, TV, what they pay) before offering; replace "don't waste their time with questions / present best plan straight away" | P-001, 006, 007, 008, 009 (turn-limited buyers) | ~2,000 |
| C5 | **Right-fit + extras:** never sell lines or speed not needed; attach an extra only for a stated need (MESH for coverage, TV_PACK for TV, LINE_* for extra people) | P-008, P-009, H-07, H-08 | ~900 |

Order: C1 → C2 → C4 → C3 → C5, each measured on 20 public + 10 held-out × 2 before the next. Check teammates' results for the same lever first: if they show it works, take the insight and make our version.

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

## Handoff · 11:58 (2026-11-28)

**Goal:** win on EUR from valid sales with our own full agent on HappyRobot `javier`, measured on 20 public + 10 held-out buyers × 2. Last deploy 15:55 (team decision to merge).

**Done**
- Branches: HappyRobot `javier` `01a221b9-a592-7f31-83ce-c39ceb87cb9f`; GitHub `javier` (pushed, `origin/javier` @ `10cb2cb`+).
- `scripts/sync.sh` pushes to the current branch (verified: pushed to origin/javier, main untouched).
- `scripts/score.py --buyers team/javier/heldout.json` + scores `H-*.json` files (verified: dev baseline still 4886.2).
- 10 held-out tests H-01..H-10 created on `javier` (ids in `team/javier/heldout.json`).
- Held-out baseline ×2 ran ~10:42 UTC (untouched agent).
- **C1 committed** (`01a221b9-a594`): "Nimbus facts" + "When you don't know" sections inserted above `## Phase 2`. 60 C1 runs launched 10:44–10:46 UTC (30 tests × 2); they carry commit `01a221c1-2b0f`.
- Journal entries 11:50 (branch) and 11:55 (C1 hypothesis) in `team/javier/journal.md`.

**In progress**
- 6 background `run-collector` agents were writing: C1 runs → `runs/javier/01a221c1-2b0f/` (P-* and H-*), baseline held-out → `runs/javier/baseline-heldout/`. A new session can't see them: check those folders; if files are missing (expect 60 in C1, ~20 in baseline), re-run the collectors with the same folder rules (branch `javier` + commit prefix filter; baseline = commit `01a221b9-a594` AND completed_at < 10:43:35Z).

- Collector P-001..P-005 done (9 files); P-003 run `1b8a5ad3` was still in flight: collect it.

- Collector P-016..P-020 done (9 files). P-018 javier run `568493c5` is tagged commit `01a221c1-5ec0` (same id as pablo-pricing runs!), so it was skipped: pending commit ids are not reliable per branch. Filter C1 runs by `branch_name == javier` and created_at 10:44:00–10:47:00Z instead, and collect `568493c5`.

- Collector P-011..P-015 done (7 files). Still to collect (audit was pending): P-011 `f66744fb`, P-012 `1ef052ce`, P-013 `c5d5751b`. Do NOT `git pull --rebase origin main` on branch javier (use `git fetch` + `git show origin/main:<path>` to read teammates data).

- Collector P-006..P-010 done (9 files). Still to collect: P-008 `16ecc86f`. P-010: the grading notes of `0bb0e40d` and `1596a62a` look swapped against their transcripts; files follow the transcripts, so check them before trusting the northstar field.

**Next steps**
1. Score: `python3 scripts/score.py runs/development-branch/01a21ea0-6f9a runs/javier/01a221c1-2b0f --buyers team/javier/heldout.json` (public paired) and `python3 scripts/score.py runs/javier/baseline-heldout runs/javier/01a221c1-2b0f --buyers team/javier/heldout.json` (held-out paired). Fill C1 `result:`/`next:` in the journal. Keep or `revert_commit`.
2. Read teammates' runs/impact on `main` (`git fetch; git show origin/main:...`, `runs/pablo-pricing/`, `runs/juan-discovery/`) for evidence on C2/C4.
3. C2 pricing → C4 discovery → C3 close → C5 right-fit (see table above). Each: journal hypothesis → `update_prompt`/`update_tool` on `javier` (Classic session; start a new one) → `commit_branch` → 30 tests × 2 → collect → score.
4. `scripts/sync.sh "<msg>"` after each step (pushes to origin/javier).
5. ~15:15: present best version to the team; merge/deploy only with the human's OK.

**Gotchas found**
- Runs execute the branch **working tree** and record the *pending* commit id: never edit while runs are in flight; the commit labeled C1 (`01a221b9-a594`) actually holds the **baseline** held-out runs, C1 runs are under `01a221c1-2b0f`.
- `get_adversarial_tests` by testId needs `useCaseId` + `branchId`, otherwise "not found".
- Test template: mode `whole_run`, env `development`, seed trigger `01a21e9c-5a29-7c7f-bf82-a0e18797676a`, model `gpt-5.6-luna`, opening "Hello? ... Who is this?", 14 msgs, 600 s.
- Public baseline on main has only 1 run per buyer so far (Juan's repeat pass not yet collected; don't collect it ourselves into `runs/development-branch/`, it would collide).
- `/watch` assumes one folder per commit; with the pending-commit quirk, brief collectors with explicit folders instead.
- company_docs has no TV-channel or tax facts (Pablo confirmed): the agent must offer written confirmation, never invent.

## Coach v1 plan (proposed 12:05, awaiting OK)

**Goal:** a loop that on its own diagnoses lost calls → picks one change → edits `javier` → runs 30 buyers ×2 → scores → keeps or reverts → logs. It makes C2–C5 itself, so the demo shows the coach finding them. Stop by 15:30.

**Split by who can touch HappyRobot:** only Claude sessions have the HappyRobot MCP (OAuth in Claude Code). So:
- **Deterministic Python** (no MCP) → built by **GPT subagents** (Codex, gpt-6.2-sol) in worktrees, in parallel.
- **HappyRobot steps** (edit, commit, run, collect, revert) → `claude -p` headless with a `coach-step` skill (Sonnet), called by the Python driver.
- **Proposer** (diagnose + choose edit) → `claude -p` (Sonnet now, Opus later), reads run files + current prompt, outputs a JSON edit spec.

| # | Piece | Builder | Done when |
|---|---|---|---|
| K1 | `coach/evaluate.py`: one command `uv run coach/evaluate.py --base <dir> --cand <dir> [--buyers heldout.json]` → JSON verdict: per-buyer delta, total, noise band (pass-to-pass spread), KEEP if total > noise and no buyer that sold in all base runs sells in 0 cand runs, and held-out not worse; else REVERT. Reuses `scripts/score.py` functions. pytest on fixture runs | GPT | tests pass; verdict on C1 data matches hand reading |
| K2 | `coach/guard.py`: lints a proposed prompt/tool-description diff: no public buyer names/budgets/persona phrases (from data/buyers.json + heldout), tool names/params unchanged, no "the buyer/customer will hang up if" style text, length cap | GPT | tests with good/bad examples |
| K3 | `coach/loop.py` driver: state in `coach/state.json` (iteration, current commit, baseline dir, time budget), calls proposer → guard → coach-step apply → coach-step run+collect → evaluate → coach-step revert if needed → writes `coach/LOG.md` row + journal entry + `scripts/sync.sh`. Dry-run mode with stubbed steps | GPT | dry-run completes 2 iterations on stubs |
| K4 | `coach/runs_by_window.py`: split collected run files into iteration folders by `branch_name` + `created_at` window (fixes the pending-commit-id quirk) | GPT | test on today's mislabelled C1/baseline files |
| K5 | `.claude/skills/coach-step/SKILL.md`: `apply <spec.json>` (update_prompt/update_tool, commit_branch), `run` (30 tests ×2, wait, collect with run-collector into `runs/javier/<iter>/`), `revert <commit>` | me (Claude) | one live apply+run on C2 |
| K6 | `coach/propose.md` prompt: inputs = diagnosis of latest iteration, strategy library (docs/3-WORKING.md techniques), log of tried/failed changes; output = one change as JSON ops + hypothesis + expected buyers | me, Opus refines later | produces C2-like spec from C1 runs |

**Timeline**
- 12:05–12:15: finish C1 collection + score (me), launch K1–K4 to 4 GPT subagents in parallel.
- 12:15–12:45: K5 + K6 (me) while GPT builds; review their diffs as they land.
- 12:45–13:00: first live iteration (coach makes C2), check numbers by hand.
- 13:00–14:30: loop runs unattended (~25 min/iteration → 3–4 iterations); Opus refines proposer between iterations.
- 14:30: best `javier` commit vs teammates' branches (same evaluate.py); combine.
- 15:15 confirm run · 15:45 merge+deploy (team OK) · screen-capture the loop + `coach/LOG.md` for the demo.

**Risks:** each iteration costs ~60 runs and ~20 min wall time; if the org rate-limits runs, drop to public ×2 + held-out ×1. GPT children can't call HappyRobot, so their tests use recorded run files only.

### Update 12:10 · Codex has HappyRobot now
- Added `happyrobot` MCP to Codex (`~/.codex/config.toml`, backup `config.toml.bak-*`), OAuth done. Verified: a gpt-6.2-sol child called `get_connection_info` (org "Hackathon Nov 28 - Team 07") and listed branches.
- So GPT children can also do the HappyRobot steps (K5: apply/run/collect/revert), not just the Python. Every GPT brief must state: org check first, Classic session of its own, branch `javier` (`01a221b9-a592-7f31-83ce-c39ceb87cb9f`) only, never `development-branch` or `zz-scorer-public-…`, never tool names/params or public tests.
- Claude API key not needed for now.

## Handoff · 13:05 (2026-11-28) · offer selection scored, setup-waiver edit next

**Goal:** more EUR from valid sales on unseen buyers, measured on the 20 public and 10 held-out buyers, two runs each. Last deploy 15:55 is a team decision.

**Done** (proof: `python3 scripts/score.py runs/javier/offer-selection-01a221ed-661a`)
- Offer selection, two public passes, 40 runs, all graded and collected: **6,670.80 EUR/pass**. It is +2,029 over the two-pass baseline (noise 1,205) and +871 over the first integrated candidate (inside noise). No double orders, no order without a quote, no discount above 15%.
- Main moved: Pablo's v1 (PR #1) is deployed on `development-branch` as v2 at 6,367 EUR/pass over three runs per buyer. Offer selection is +304 over it, inside the noise of about 984. Juan's coach is running `coach-3-facts-on-v1`.
- `scripts/score.py` and `scripts/test_score.py` are merged on `main` and `javier`. Journal updated at 13:05, pushed (`c925bec` on `origin/javier`).

**In progress**
- The offer-selection edits are **uncommitted on HappyRobot `javier`**. Both passes ran on that working tree and carry the pending commit `01a221f6-a8cc`. Nothing is in flight. The offer-selection held-out score does not exist yet.

**Next steps**
1. Check `get_connection_info` (org "Hackathon Nov 28 - Team 07"), start a Classic authoring session, and `commit_branch` the current `javier` tree as the offer-selection checkpoint, so there is a revert point.
2. Ask the human whether to carry offer selection onto v2: `javier` is forked from the old baseline, and v2 is what will be deployed.
3. Edit the prompt and the `price_quote` text only, and leave the opening message alone. Add:
   - A setup waiver does not change the monthly price and adds no 12-month commitment.
   - Quote the same monthly price with setup at zero, then ask once to set it up. Do not offer a callback.
   - Name the cheaper fitting plan before any percent off.
4. Run the 10 held-out buyers twice first, then the 20 public buyers twice. Do not edit while runs are in flight.
5. Collect with `run-collector` into `runs/javier/<name>/` by branch and `created_at` window (never git inside collectors). Score with `python3 scripts/score.py runs/javier/<a> runs/javier/<b> --buyers team/javier/heldout.json`.
6. Keep only if public holds near 6,670.80 and held-out does not drop. Fill in the result line of the 13:05 journal entry.

**Gotchas found**
- A collector can swap two runs' transcripts (P-010 earlier). `score.py` now flags runs whose grade note and transcript disagree. Open flagged runs with `view_run`.
- Runs use the branch's uncommitted edits and carry the next commit id. Select by branch and time window.
- HappyRobot audits sometimes never grade (five C1 runs and one held-out baseline run). Report scores with those runs counted as zero too.
- In zsh a variable holding `--buyers file` does not split into two arguments. Write the flag out.
- `get_adversarial_test_runs` returns very large output. Read the saved file with a script, or use a collector.
- Collectors started running `git pull --rebase` and aborted on conflicts. Their briefs must say "do not run any git command".
- The consent rewrite fell from 4,319 to 2,893 on held-out. Do not repeat it without a held-out check.

**Uncommitted changes:** none in the repo (`git status` clean at `c925bec` before this file edit).

## Handoff · ~13:10 (2026-11-28) · two disposable-branch retests in flight

**Goal:** judge two one-sentence prompt changes on disposable branches, without touching `javier`. User rules: launch no other test; do not edit `javier`.

**Done**
- Test A is a sealed callback fix (commit `01a221f3-de3f`, branch `javier-strategy-test`, id `01a221f3-7260-7cac-8e9b-49bbd9f61ec8`). Its closing step offers or schedules a callback only through a verified capability.
- Test B is a new branch `javier-setup-waiver-test` (id `01a22203-e1a4-745a-bbf5-041b3384a3e4`), forked from the restored candidate `01a221ed-647c`, sealed as `01a22203-e1aa`. One sentence was added after "Waive setup if that charge is the blocker.": a setup-only waiver keeps the monthly price and commitment, say the new setup fee, ask once, and state 12 months only with a monthly discount.
- 12 runs submitted at about 11:57 UTC (12:57 CET). At 13:00 CET: 2 completed, 1 running, 9 queued. HappyRobot's queue is shared, so it is slow.

**In progress** (scenario run ids, first 8 characters)
- Test A: P-002 `fc2d54cf` `8be174ba`; P-007 `e74372cd` `f89431ad`; P-013 `b2c4a042` `c5142506`.
- Test B: P-003 `2295c9c8` `71f8ce2f`; P-012 `e9c1286a` `33eab71c`; P-015 `6991da15` `c5673a59`.

**Next steps**
1. Check that all 12 are `completed` (parse the saved `get_adversarial_test_runs` output with `python3 -I`; filter by the ids above). Do not launch replacements for queued runs.
2. Collect with `run-collector` into `runs/javier-strategy-test/` and `runs/javier-setup-waiver-test/`. Brief: "do not run any git command".
3. Test B: score against `runs/javier/integrated-01a221de-c6f0/` for P-003, P-012 and P-015. Keep only if the setup-only waiver keeps the monthly price, adds no 12-month term, and P-012 and P-015 still sell. Read the quote args and the spoken terms, not only the EUR.
4. Test A: count, not EUR. P-002 and P-013 have never ordered. Count promises to send or arrange follow-up, and offered callbacks Pablo cannot arrange. The control is the 10 earlier runs on `01a221f3-7262` (6 of 10 made unsupported promises; the candidate offered 1 callback, P-013 `09a4634b`).
5. Record the results in `team/javier/strategy-test.md` (coach worktree) and report. Do not commit without asking.

**Gotchas found**
- Conflict to resolve: the 13:05 handoff above plans the setup-waiver edit on `javier`, and the user said to leave `javier` alone. Test B is the disposable-branch version of the same idea. Reconcile before editing `javier`.
- Runs record a pending commit id (`01a22204-6144…`), not the sealed commit. Select runs by branch and time.
- `t3_background_wait` returns at once, so it does not block. Use a background `sleep` and end the turn to be woken.
- The first run call used a made-up test id built from a 13-character prefix. Always take the full id from `data/buyers.json`.

**Uncommitted changes:** `team/javier/strategy-test.md` in `/Users/javiercruz/Desktop/Coding/HAPPYROBOT-javier-coach` (launch notes), and this plan edit in the main checkout.

**Environment:** `ANTHROPIC_API_KEY` was appended to `~/.zshenv` at the user's request. It takes effect after a T3 restart. Which account is billed is unconfirmed. The user will rotate the key.

## Handoff · 13:50 (2026-11-28) · hotfix live, facts tool next

**Goal:** stay compliant after the 13:45 market update (10% cap, FIB_600_2 at 49, BlueWave at 45) and win more EUR with a `get_company_facts` tool. Only what is deployed on `development` at 16:00 counts. Last deploy is 15:55.

### What is live now
- The development target `01a21e9c-5a00-7cd7-9d3a-6ee4f50f35de` serves deployment `01a2222f-1224` = commit `01a2222e-fe13` (PR #5 merged, 100% traffic).
- That commit is offer-selection (PR #4, 6,670.8 public, 4,303 held-out) plus the hotfix:
  - the discount ladder is 5 or 10 only, with "Never offer more than 10%";
  - one BlueWave line: ask the need and target price, quote the plan that fits, use the same ladder, claim nothing about the competitor;
  - the `price_quote` description now says 5 or 10, never more than 10.
- Revert target: `01a22220-ccd0` (pre-hotfix). Don't use it unless the cap goes back to 15.

### Done (verified)
- **PR #5:** merged and deployed. `get_deployment_targets` shows status published. The pr-reviewer report is in `prs/5.md`, and the same text is posted as a PR comment.
- **Scorer:** `scripts/score.py` applies the rules in force at each run's `started_at`. From `2026-11-28T12:45:00Z` that means max 10 and FIB_600_2 at 49; earlier runs keep 15 and 55. Proof: `python3 -m pytest -q scripts/test_score.py` gives 14 passed, and `python3 scripts/score.py runs/javier/offer-selection-01a221ed-661a` still prints 6670.8.
- **Records:** the hotfix entry is in `CHANGELOG.md` and the 13:47 entry in `team/javier/journal.md`. Both are pushed to `origin/javier` and merged into `origin/main` (`39ffb44`).
- **Facts-tool spec:** `team/javier/facts-tool.md` is pushed (`7398e9d`).
- **Extra's cleanup:** extra deleted the untracked duplicate run folders. The committed copies are untouched.

### In progress
1. **Hotfix smoke runs** on HappyRobot branch `javier-hotfix-10pct` (`01a2222c-954f-703d-b078-256d38bf922e`). They were not collected yet because the collector agent died with "Not logged in". Target run ids:
   - P-003: `14861b4a-6f20-4bf3-b832-5802424ce59a`, `040f6f87-3aca-4054-9b91-28919cf7ca2d` (both "passed")
   - P-011: `4706acf1-d110-4700-8dfc-8b5f0479e6fb`, `8d77a6f6-b45c-48a8-bcff-f6305b02d1c4` (both "passed")
   - P-009: `74b62d2a-ed3c-40d1-98eb-35c27a12e99b`, `9a7f1df3-d4ce-4ddd-a8ea-9685af2b303a`
   - P-020: `6474f3b4-5584-457a-ad56-ff6ea55b0db2`, `b071bc84-df42-4b35-8ba6-5aaf99868fab`

   Collect them into `runs/javier-hotfix-10pct/01a2222c-9552/` with the run-collector agent, then run `score.py`. **Check that no `price_quote` or `create_order` has discount_pct above 10.**
2. **HappyRobot branch `javier-facts-tool`** (`01a22230-959d-794d-836f-23c2ee35aacb`), forked from the hotfix: created, **no edits yet**. The `add_tool` call failed because HappyRobot asked to sign in again. Apply `team/javier/facts-tool.md`:
   - **Tool:** add `get_company_facts` under the Prompt node `01a21e9c-5a29-7c7f-bf82-a0da31f74cde`, with no params and messageType none.
   - **Action:** add a child action using Twin "Query Twin with SQL" (event `7cd1c085-aedf-4ccc-94d4-a3f2011e982a`) with `SELECT json_agg(d) AS facts FROM company_docs d`, maxRows 10, production. This is the same pattern as `Read catalog` (`01a21e9c-5a29-7c7f-bf82-a0db5d25127b`), whose SQL is `SELECT (SELECT json_agg(c ...) FROM catalog c) AS plans, ...`.
   - **Result visibility:** make the tool result visible to the agent the same way get_catalog's is. Check with `inspect_tool_call_result` on get_catalog `01a21e9c-5a29-7c7f-bf82-a0e268db949b`.
   - **Prompt line:** add the line from the spec.
   - **Commit:** `commit_branch`.

### Next steps (in order)
1. **Re-auth:** run `/mcp` and sign in to happyrobot (Classic). Start a new authoring session; the old id `32e8cec3-7b14-4cf4-8e74-f34f78db7833` may be dead. Run `get_connection_info`; it must say "Hackathon Nov 28 - Team 07".
2. **Smoke check:** collect and check the smoke runs (In progress 1). If any run has a discount above 10, tighten the prompt on a new hotfix branch and PR it immediately.
3. **Build the facts tool:** follow In progress 2. Run `validate_workflow_completeness`, then commit.
4. **Measure:** run public 20 ×2 and held-out H-01..H-10 ×2 on `javier-facts-tool`. Use `run_adversarial_test` with branch id and test ids; the list of tests is under `get_adversarial_tests` on that branch, since tests are branch-scoped. Don't edit the branch while runs are in flight.
   - Baseline = the hotfix. Also run the hotfix ×2 on public if time allows, because its pre-hotfix numbers used the old 15% rules.
5. **Score:**
   - public: `python3 scripts/score.py runs/javier-facts-tool/<commit> runs/javier-hotfix-10pct/<commit>`
   - held-out: add `--buyers team/javier/heldout.json`, and use it as a veto only.

   Keep the facts tool only if public EUR beats the baseline by more than the noise (`--noise`, ~1,000–1,205 per pass), held-out doesn't drop, and there are 0 discounts above 10. **Decide by 15:20.**
6. **If it wins:** create a PR into development-branch (environment development), get a pr-reviewer report into `prs/<n>.md`, then merge, run `create_deployment` on target `01a21e9c-5a00-7cd7-9d3a-6ee4f50f35de`, add the CHANGELOG entry and push. Do this by 15:45 at the latest.
7. **Demo:** do a real web-call test of whatever is deployed. Tell Juan's coach and update `BOARD.md` about the hotfix and the facts tool.
8. **Optional:** ask sub to create ~5 BlueWave buyer tests (competitor at 45 for Fiber 600 + 2 lines) on `javier-facts-tool` to measure the BlueWave line.

### Gotchas found
- **Login:** the HappyRobot MCP sign-in expires mid-session. Subagents also fail with "Not logged in" when the Claude login changes, for example after a switch to an API key. Check `/status` before launching agents.
- **Tests are branch-scoped:** fork new branches from `javier` or its descendants (the hotfix and facts-tool branches are fine), or the held-out H tests are missing.
- **Large results:** `get_adversarial_test_runs` returns the whole test history (~75k chars) and gets saved to a file. Each run's `target_run_id` is what `view_run` needs (`use_case_id` is required too). Delegate this to run-collector.
- **Twin SQL approval:** `query_twin` asks for user approval. To read a table without knowing its columns in a tool, use `json_agg(t)` inside the tool's SQL instead.
- **Platform price fallback:** `price_quote` SQL applies any discount_pct, and an empty value means the max (now 10). Compliance rests on the prompt and descriptions.
- **Remotes:** `origin` = team repo (Happy_Robot_Team_7) and `upstream` = starter; never push upstream. `main` merges of `javier` went fine. Don't delete `javier`.
- **Open items for the user:**
  - close PR #3 in the UI;
  - optionally delete `javier-on-v2`;
  - rotate sub's API key.
- **Extra's journal entry:** extra asked to add the held-out results journal entry (X 3,177.5 / Y 4,179.5 / control 4,303.0 / baseline 3,140.3 → no winner, offer-selection stays). The answer is yes, after `git pull --rebase origin javier`.

### git status at handoff
Clean on `javier` (matches `origin/javier`) except untracked `.DS_Store` files. Don't commit those.

## Handoff · ~14:05 CET (2026-11-28) · haggle test pass 1 in flight

**Goal:** the user asked for a haggling test ("don't give in too cheap, but don't lose the sale"), then step 1 (check the deployed 10% hotfix). Only the deployed `development` agent at 16:00 counts; last deploy 15:55, coach freeze 15:30 (`coach/PLAN.md`).

**Context that changed (read first)**
- Organizers banned new tools in the agent (`docs/1-KNOWN.md:57`): the `get_company_facts` plan is **dead**. Don't build it.
- Team decision 13:45 (`coach/PLAN.md`): members stop new ideas; the coach measures dev (step 1), then candidates A (`coach-4-d1-on-offer`) and B. Max 20 runs in flight. The user overrode this for one small haggle test (10 runs per pass).
- The user runs 2 parallel sessions reading the loss transcripts (one half each).

**Done (verified)**
- Haggle analysis of 586 collected public runs (`/tmp/haggle.py`, uses `scripts/score.py`): 222 of 253 sales at 0% off, 14 at 5%, 14 at 10%, 3 at 15%. Average discount 7 EUR per sale; a lost sale costs 180-828. 68 lost runs mention price (P-011 19, P-014 11, P-003 9), and those budgets fit a list-price plan, so price losses are plan-fit failures, not too little haggling. The setup waivers (P-003, P-012, P-015) are already assumed in each buyer's best score.
- Step 1, hotfix smoke runs collected: `runs/javier-hotfix-10pct/01a2222c-9552/` (4) and `.../01a2222c-f341/` (4). No discount above 10; P-020 quoted FIB_600_2 at 49 with 0%. 2 of 8 sold (1 run per buyer, says nothing about EUR).
- HappyRobot branch **`javier-haggle`** (`01a2223b-00fe-7c90-a75c-c071e94d5533`), forked from `javier-hotfix-10pct` (= deployed text). Commit `01a2223b-0106-7491-9909-92615f529186`, prompt only (`compare_commits`: only Prompt modified). Text appended after "Never offer more than 10%": hold the list price at the first push; 5% on a second push or a named price below list; 10% only if 5% leaves the stated gap; never discount when list fits; setup objection gets the waiver alone; after the closing step, ask for the decision.
- Journal entry "14:00 · Haggle test" in `team/javier/journal.md` (not pushed yet).

**In progress**
- Haggle pass 1, launched ~13:59 CET, scenario run ids (first 8): P-001 07e62972, P-003 b91a6084, P-007 2ac1d626, P-008 a9dd539f, P-009 90c1b573, P-011 d0f0a99a, P-012 620203d0, P-014 fcdd8ce5, P-017 b0c93647, P-020 feac1893. Do not edit `javier-haggle` while they run.

**Next steps**
1. Org check (`get_connection_info` = "Hackathon Nov 28 - Team 07"), start a Classic session.
2. Collect pass 1 with the `run-collector` agent into `runs/javier-haggle/<commit>/`, selecting by `branch_name == javier-haggle` (brief: no git; the ids above may be scenario or target run ids, match either).
3. Score: `python3 scripts/score.py runs/javier-haggle/<commit>`. Compare per buyer with the coach's step 1 dev passes (`runs/development-branch/<newest>/`, same text as the hotfix) and the hotfix smoke runs. Check: sales lost vs dev, discount_pct per order, any discount above 10.
4. If no sale is lost, launch pass 2 (same 10 test ids from `data/buyers.json`), collect, score. Decide before 15:10: open a coach-style PR only if the haggle branch is not worse on close rate and saves discount. Expect the EUR gain to stay inside the noise (~800), so its main value is "holding the price doesn't lose sales". Otherwise drop it and write the result in the journal and `insights/`.
5. Push repo notes: `scripts/sync.sh "<msg>"` (pushes to the current branch, `javier`).

**Gotchas found**
- `get_prompt_editing_context` now returns `forbidden: component.view` for this user, so the full prompt can't be read. Edit with `update_prompt` find_replace on a known sentence and verify with `compare_commits`. No local copy of the deployed prompt exists in the repo.
- Scorer cutover: the platform already priced FIB_600_2 at 49 at 12:41:56Z, but `scripts/score.py` switches at 12:45Z, so a valid 49 order from 12:41-12:45Z is marked `fee_not_catalog`. Affects only that window; fix the cutover if someone edits the scorer.
- Smoke runs split across two commit ids (9552, f341): the pending-commit quirk again. Select by branch and time.

## Handoff · cross-branch loss scan (`team/javier/losses-main.md`)

**Goal:** one file with every lost public sale on every branch: buyer, run, turn, why and EUR (the buyer's `best_eur`), largest first. It shows which loss patterns are common to all branches.

**Done**
- `team/javier/notes-losses-2.md` (P-011..P-020 on offer selection), committed as `7e24c10`.
- `team/javier/losses-main.md`: 9 folders merged, 158 lost runs, 102,623.6 EUR. The "Folders done" table lists them.
- Every merge goes through `python3 -I /tmp/hr-merge/merge_losses.py team/javier/losses-main.md <rows.txt> "<folder label>" <P-run count>`. It dedupes rows by folder and run, keeps the table sorted by EUR, normalises the number format and adds the folder to "Folders done".
- Skipped, because they already have a per-run loss analysis: `javier/baseline-public-2` (`loss-patterns.md`) and the 4 folders in `diagnostics/`.

**In progress:** nothing half-done. The 6 folders under "Still to scan" in `losses-main.md` haven't started.

**Next steps**
1. Run one Sonnet `worker` per remaining folder, using the same read-only brief:
   - Run `scripts/score.py` on the folder.
   - Open exact `P-*` filenames only, never `H-*`.
   - Turns are 1-based.
   - EUR is `best_eur` per lost run; skip P-005 and P-019.
   - Re-read the turns before claiming anything unusual.
   - Return rows only.
2. Spot-check surprising rows before merging (see gotchas), then merge with the script.
3. Add a short "Patterns" section at the top of `losses-main.md`. Candidates so far:
   - "Can't confirm" on facts that exist: no other fees, no commitment on base plans, 12 months only with a discount.
   - "Can't confirm" on facts that don't exist: football and series channels, taxes, ping, call allowance.
   - Orders without an explicit yes, or with no order after a yes.
   - P-011: a discount with a 12-month term offered before the €37 plan that fits.
   - Buyers hanging up after the opener (P-001, P-006).
4. Commit `team/javier/losses-main.md` and `team/javier/notes-losses-1.md` with Conventional Commits, after asking Javier.

**Gotchas found**
- Workers made confident mistakes:
  - They claimed a language mismatch twice. Once it was false (P-016 `7aac56e1`, where the buyer also spoke Spanish). Once it was half true (P-013 `3332fef7`, where Pablo switched to Spanish after the buyer spoke English).
  - One doubled the EUR (P-006 at 696 instead of 348).
  - One counted ungraded runs as losses.
  Check these kinds of claims against the JSON.
- `javier/01a221c1` P-003 `1b8a5ad3` and P-012 `1ef052ce` were collected while still "waiting" (no grade), after the buyer said "go ahead". They're listed under "Left out", not as losses.
- Juan's newest batch `juan-discovery/d2-01a22200-ae0d` exists only on `origin/main`. It was extracted to `/tmp/hr-d2` with `git archive`, so no rebase was needed on `javier`.
- One worker opened an `H-*` file through a glob typo and printed only its grading line, which wasn't used. Tell workers to use exact `P-*` filenames.
- `/tmp/hr-merge` and `/tmp/hr-d2` don't survive a reboot. Rebuild them from this note if they're gone.

## Handoff · 14:28 CET (2026-11-28) · candidate B in flight, variant C ready

**Goal:** raise the close rate of the deployed agent (leaderboard 14:06: Team 07 45% vs Team 06 70%, same average order). User's instruction: test and edit in HappyRobot freely on our own branches to find what works best; public buyers only (no held-out, no time). Decide by 15:10, coach freeze 15:30, last deploy 15:55 (coach/team does the PR).

**Done (verified)**
- Deployed prompt text is known: `team/javier/browser-dump-1410.md` (exact copy of `development-branch` = d1-on-offer, and `javier-haggle`). The culprit sentence was "For details you cannot verify, such as specific channels, taxes or upload speeds, offer to confirm in writing."
- Haggle pass 1 scored and dropped (stale base, gain < noise): journal 14:00 entry, `runs/javier-haggle/01a2223b-f38f/`.
- **Candidate B** on HappyRobot `javier-reassure` (`01a2224f-89d6-7f4f-8865-b763bba822a4`), forked from dev at merge 01a2223d-a48a, commit `01a2224f-89ff`, Prompt only (`compare_commits`). Text: journal entry "14:21 · Candidate B". 20 public runs launched 13:20Z, scenario ids in that entry.
- **Variant C** on `javier-reassure-c` (`01a22254-33e9-7080-bbb6-4487962fdc0c`), forked from B, commit `01a22254-33f8`, NOT run yet. Adds after "consider a cheaper option that still fits.": "If they want a price that will not go up, quote the cheapest catalog option that fits at list price with no discount first: the base plan has no commitment, while a discount lasts 12 months and then returns to the list price." Targets the discount-with-12-month-term refusals (27 lost runs, ~14.6k; P-011, P-016).
- A side (deployed d1-on-offer): **6,388.0 EUR/pass, 2 runs per buyer** (`team/javier/a-side-d1.md`, terminal 2, commit 411ec9c). Can't-confirm losses in A: P-002 1/2, P-010 1/2, P-013 2/2, P-016 2/2; fact-exists misses are all taxes/VAT.

**In progress**
- A background run-collector (in the old session, may die with it) collects B into `runs/javier-reassure/<commit-prefix>/`. If the folder is missing or incomplete, re-launch `run-collector` with the brief: branch `javier-reassure`, ids from the 14:21 journal entry, select by `branch_name`, wait for final grades, no git.

**Next steps**
1. Org check, new Classic authoring session.
2. When B's 20 runs are done (check with `list_runs` status running = few), **launch C**: 20 public tests (ids `data/buyers.json` buyers.*.test_id) with `run_adversarial_test` branchId `01a22254-33e9-7080-bbb6-4487962fdc0c`, useCaseId `01a21e9c-59fa-73bc-9070-dd865b291fc8`. Write ids into a journal entry "Variant C".
3. Score B: rebuild A per `team/javier/a-side-d1.md`, then `python3 scripts/score.py /tmp/hr-aside/A-d1 runs/javier-reassure/<commit>`. Total within ±1,000 is noise at 1 run: read P-002, P-010, P-013, P-016 (and check fast closers P-003, P-009, P-020 didn't drop). Check no agent claim beyond facts (TV pack commitment, invented channels).
4. If B looks good (target buyers sell, nothing broken), run a 2nd B pass while C runs only if in-flight stays <= 20. Collect C, score the same way.
5. By 15:10: best of dev / B / C → tell Juan's coach (branch id, commit, scores, run folders) for the PR into development-branch with a pr-reviewer report. Members don't merge.
6. Fill the `result:` lines in the journal, `git push origin javier`.

**Gotchas found**
- Times: the shell `date` is CET; HappyRobot is UTC (CET-1). I wrote a wrong 14:35 once; check `date` before writing times.
- `get_prompt_editing_context` is forbidden for this user; edit with `update_prompt` find_replace on exact sentences from the browser copy (or `agent/javier-haggle/prompt.md`), verify with `compare_commits`.
- "Never promise future prices" is in the prompt: any new sentence must not claim the list price won't rise.
- company_docs: only "There are no other fees" on fees; nothing on taxes/VAT or TV channels; "no commitment" covers base plans only, not extras.
- Max ~20 runs in flight (audit_failed risk); the platform lists only ~25 runs per test across branches, so collect promptly.
- **Overlap (found 14:30):** Juan is running his own candidate B, `juan-d4-reassure` (d4, commit 01a2224a-f12c, public pass 1 launched 14:23, control ×2 on 8 tests). The coach backs Juan's version (coach journal 14:27). Treat our `javier-reassure` as a second phrasing of the same idea: compare both on P-002/P-010/P-013/P-016 and hand the coach the better one. Variant C (price that won't go up) is ours alone. Read `git show origin/main:team/juan/journal.md` for d4's text and results.

## Handoff · ~14:35 CET (2026-11-28) · loss scan done, A side scored, B looks worse

**Goal:** help pick what's on `development-branch` at the 15:10 decision. Deploy by 15:55, freeze at 16:00.

**Done (verified)**
- `team/javier/losses-main.md`: all 15 folders merged, 204 lost runs, 136,108 EUR, with a Patterns section. P-002 and P-013: 0 orders in 64 runs. Commits `f7e7d5e`, `f840bf0`, `4612f2f`.
- `team/javier/a-side-d1.md`: A side = deployed d1-on-offer, 6,388.0 EUR per pass, 2 runs per buyer (`coach-4-d1-on-offer/01a22234-6931` + `development-branch/d1-on-offer-01a2223d-a48a`). It includes the can't-confirm baseline and the hedge counter script. Commit `411ec9c`.
- Candidate B `javier-reassure` (`runs/javier-reassure/01a2224f-ccba`, 1 run per buyer): 4,801. Paired against A it's **−1,587**, 1 buyer up and 6 down, close rate 50% → 35%. P-002, P-013 and P-016 are still 0. Lost P-009, P-015, P-006 and P-004. Command: rebuild A as in `a-side-d1.md`, then `python3 scripts/score.py /tmp/hr-aside/A-d1 runs/javier-reassure/01a2224f-ccba`. Not written to any repo file yet: that folder and the journal's 14:21 entry belong to another session.
- Ranking (current rules, after the 12:45Z market change): Juan d2 6,793 (1 run per buyer) ≈ deployed d1-on-offer 6,388 (2) > hotfix 5,329 (1) > javier-reassure 4,801 (1). Before the change: d1 on v1 7,096 (3 runs per buyer) was the best.

**In progress:** nothing half-done in this session.

**Next steps**
1. Tell Juan and the coach: our B is −1,587 on one pass, so keep the deployed version unless `juan-d4-reassure` or d2 beats 6,388 by more than ~1,000 with 2+ runs per buyer.
2. When Juan's pass 2 and the coach's 14:21 dev pass land on main, add their P-* files to A (recipe in `a-side-d1.md`) and re-score.
3. Ask Javier: close stale HappyRobot PR #3 (`javier` → dev, already deployed through #4)? Ask what `javier-reassure-c` (01a22254-33f8) is.
4. Two candidate B versions exist: `juan-d4-reassure` (the coach backs it) and `javier-reassure`. Don't build a third.

**Gotchas found**
- Scores before and after 12:45Z (13:45 CET market change: 10% cap, FIB_600_2 at €49) aren't comparable: the ceilings dropped.
- `score.py` takes one folder per side. Combine A batches into a temp folder (`/tmp/hr-aside/A-d1`); `/tmp` is lost on reboot.
- Never `git show` a whole teammate commit: the coach leaked held-out transcripts that way. Use `--stat` first, then exact paths.
- A worker claimed "the 12-month term isn't in price_quote output". That's wrong: the discount policy requires 12 months.

**git status:** `team/javier/journal.md` (modified) and `runs/javier-reassure/` (untracked) are uncommitted. They belong to the other session working on B, so leave them to it. Also untracked `.DS_Store` files.
