# BOARD — who is working on what in Mochiichao Diamond right now

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** the claim board at the repo root. · **Set up:** 2026-12-04

---

## This board does not replace the Agent Commons

This repo already has a claim system, and it is the binding one: the **Agent Commons** at `show/production/agent-commons/` (`CLAIMS.md`, `TAG-TEAM.md`), pulled in from `mhvnsnt/agent-ops` + western-heart + cape-jones. `AGENTS.md` (2026-10-28, standing) orders every agent to read `show/production/agent-commons/CLAIMS.md` before starting work and to register work there.

This root `BOARD.md` is the short, visible summary that points there. **If the two ever disagree, the Agent Commons CLAIMS.md wins** until the boss says otherwise. Do not start a second, competing claim system.

## The rules

1. **Look before you start.** Read `show/production/agent-commons/CLAIMS.md` first, then this board, then recent commits on the area you are about to touch and the open PR list. If your task or files are already claimed, coordinate in `show/production/agent-commons/TAG-TEAM.md` instead of duplicating.
2. **Claim before you edit.** Register your work on the Agent Commons CLAIMS.md (in your first work PR, per `AGENTS.md`), and add one summary row to Active Claims below: today's date, your agent/session name, the exact files or area, and one plain sentence on what you are doing.
3. **Branch → PR → merge.** All work lands through a feature branch and a PR (see `AGENT_WORKFLOW.md`). Never push to `main` directly.
4. **Close your claim when you stop**, finished or not, and say the state you left behind (checks green/red, PR number, what is still open). A stale claim with no commits is free for the next agent to take over — note the takeover in the row.
5. **Deletions are named, never silent.** Before every commit and every merge, read the deletion list. Every deleted file must be one your task meant to delete. The `no-deletion-guard` CI workflow fails any PR that deletes files unless the boss adds the `approved-deletion` label. Full text: Anti-Clobber Laws at the top of `AGENTS.md`, and `docs/NO-DATA-LOSS-RULES.md`.
6. **No sparse or partial checkouts for commits.** A commit made from a tree that cannot see the whole repo silently deletes what it cannot see. In a ~970 MB repo this risk is real. Verify your tree matches the branch before you commit. If the trees do not match, stop.
7. **Do not touch another lane's work.** Never delete or overwrite work another agent left in progress. If it blocks you, say so on the board and in your report.

## Active claims

| Date | Agent | Files / area | Doing what | State left behind |
| --- | --- | --- | --- | --- |
| 2026-12-04 | Muse (boss's main session) | Docs only: `WORKSHOP.md`, `BOARD.md`, `WORK_QUEUE.md`, `PIPELINES.md`, `TOOLCHAIN.md`, `AGENT_WORKFLOW.md`, `INDUSTRY_STANDARD.md` (new files, repo root) | Setting up the workshop/studio document set for this repo, matched to its real state | Game files untouched by this change; no deletions |

## Standing ownership (until triage says otherwise)

| Area | State | Note |
| --- | --- | --- |
| Open PRs (14 reported by GitHub, 2026-12-04) | **Unclaimed — needs a triage owner** | Verified at the top of the list: #429 pre-made parts rule, #428 sourcing rule, #312 orchestrator Tier 2 pre-flight, #58 teardown-top10 ledger, #57 Skyrim place/marquee, #56 BW2 Habitat List. `HANDOFF.md` also names staging PRs #47/#48 (composition order 1 then 2), #49 battle-payoff records, #51/#52 teardown — confirm which are still open in the full list before acting |
| Agent Commons (`show/production/agent-commons/`) | The repo's own coordination system | Owner system per `AGENTS.md`; keep it current, do not bypass it with this board |
| Issues | None open | Issue list verified empty on 2026-12-04 |

## Recently closed

| Date | What happened |
| --- | --- |
| 2026-11-27 | PR #431 merged — PULL-IN-FIRST LAW added to agent docs; current `main` head `2f544714…` |
| 2026-11-22 | PR #430 merged — `HANDOFF.md` pickup doc landed |
| 2026-11-13 | PR #427 merged — Regions 3–5 NPC wiring, R5-047 Mythar wired (77/136, parity 124/130) |
