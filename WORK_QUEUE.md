# WORK QUEUE — what gets done next in Mochiichao Diamond, in order

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** the ordered queue. Stabilization first, new features after. Take the top unblocked item; do not skip down the list. · **Set up:** 2026-12-04

Every item says **why**, the **proof** that counts as done, and its **status**. An item is only done when its proof exists and was checked.

---

## 1. Refresh HANDOFF.md to match live main

- **Why:** `HANDOFF.md` is the pickup doc every agent reads first, and it is dated 2026-11-22. It says the last push was 2026-11-20, but `main` moved on 2026-11-27 (PR #431, PULL-IN-FIRST LAW, head `2f544714…`). Its in-progress PR list (#47, #48, #49, #51, #52) does not match the live open-PR list headed by #429, #428, #312, #58, #57, #56. An agent picking up from HANDOFF today starts from a wrong map.
- **Proof:** `HANDOFF.md` updated in a normal PR: correct head/date, correct open-PR list, Regions 3–5 and the law PRs recorded as landed, next step stated. Add-only edits to the stale lines, no section silently dropped.
- **Status:** Not started.

## 2. Triage all 14 open PRs, in a recorded order

- **Why:** GitHub reports 14 open PRs and 0 open issues. The verified top of the list spans three families that need different calls: (a) rule docs — #429 pre-made parts first (2026-11-20) and #428 sourcing (2026-11-19), both based on older main `76adf22d…`; note PR #431 already merged a pull-in-first law on 2026-11-27, so #429 needs a content check for overlap before anyone merges it; (b) orchestrator work — #312 Tier 2 pre-flight (base `064498c6…`, very old); (c) the teardown programme — #58 ledger, #57 Skyrim, #56 BW2, and per HANDOFF the staging pair #47/#48 (composition order 1 of 2, then 2 of 2), #49 battle-payoff records, #51 Shadow of War, #52 Spore. Rules and staging work sitting in open PRs do not help `main`.
- **Proof:** The full 14-PR list enumerated, and each PR has a recorded verdict — merge, refresh-then-merge, rework (with the named fix), or close with a reason — checked against current `main` for conflicts and against the deletion guard. Staging PRs keep their stated composition order unless the boss changes it. The boss decides merge-vs-close where a PR carries his own rule words.
- **Status:** Not started. First step is enumerating the full list — this inventory verified only the top of it.

## 3. Prove CI green on current main

- **Why:** This repo has real CI (see `PIPELINES.md`): `ci-budgets` (typecheck, unit tests, map + dialogue validation, build, bundle budget), `ci-playwright` (e2e gates), and `no-deletion-guard`, plus a `voice-render-mochiichao` workflow. The ci-budgets file itself records past pain: typecheck OOM'd at 2 GB and 4 GB heap on PRs #407–#410, so the workflow now gives Node 6 GB. Nobody has proven, on the record in these docs, that all workflows are green on current `main` head `2f544714…`.
- **Proof:** Workflow runs on current `main` (or on the PR that closes this item) with ci-budgets, ci-playwright, and no-deletion-guard green, linked in the closing PR — or a named, exact failure recorded here with the unblock step.
- **Status:** Not started. CI state today is honestly **unknown**, not green — check runs were not read in this inventory.

## 4. Replace the AI Studio boilerplate README with a real front door

- **Why:** The root `README.md` (550 bytes) is still the generic AI Studio template ("Run and deploy your AI Studio app", a `GEMINI_API_KEY` in `.env.local`). It says nothing about Diamond, Crystal, canon, or how this repo is worked. `WORKSHOP.md` is the control room inside; a short README is the front door outside.
- **Proof:** `README.md` on `main`: what Diamond is (2D line, per `CANON.md`), how to run it (`npm run dev`, port 3000), how to build and test, and links to `HANDOFF.md`, `WORKSHOP.md`, `CANON.md`, and `AGENTS.md`. Nothing in it that the linked files contradict. This is a rewrite of an existing file, so it goes through its own PR with the change named plainly — it is not part of any add-only docs PR.
- **Status:** Not started.

## 5. Full-tree inventory + committed checksum manifest for big assets

- **Why:** The boss's rule is that big binaries are tracked by checksum manifest. This repo is about 970 MB, with large sprite/source folders (`sprite-art/`, `sprites-bake/`, `pokebw2/`, `pokefirered-leafgreen/`, `pokeheartgold/`, `public/`, `show/`). No committed checksum manifest was found at the repo root in this inventory, and no full-tree count (files + bytes by folder) is recorded in the docs read. The DISC-TO-REPO rule already requires size + SHA verification before any disc cleanup — a committed manifest is what makes that check repeatable.
- **Proof:** A full clone counted (files + bytes, by folder), and a SHA-256 manifest for the large asset folders committed in the repo, with the count reconciled in `WORKSHOP.md`.
- **Status:** Not started.

## 6. Branch triage: 50+ branches

- **Why:** The first page of the branch list alone returned 50 branches — many `feature/gapfill-*` slices from 2026-10-30/31, staging branches, `docs/*` rule branches (two of which are the still-open #428/#429), and teardown branches. Some of that is finished work that never landed, some is dead weight, and nobody can tell which is which from the branch names alone. Long-lived branches are how drift and keep-both-sides rescue merges happen.
- **Proof:** Every branch on the full list has a recorded verdict — landed (PR number), still active (owner + claim), or safe to delete under the No-Data-Loss rules (backup + boss approval, never silent). No branch is deleted as part of the triage paperwork itself.
- **Status:** Not started. Exact branch total is **unknown** (first page only was read).

## 7. Sort the loose root files

- **Why:** The root carries loose files next to the game: `divs.txt`, `parseJSX.js`, `metadata.json`. They may be live tooling, scratch, or leftovers — the inventory did not establish which. Root scratch invites agents to edit the wrong file.
- **Proof:** Each file named in `WORKSHOP.md` §2 as live (with its job) or moved to its proper folder in a normal PR (a move, not a silent delete; the boss confirms any that look like scratch). `metadata.json` and `.gitmodules` stay put until their role is confirmed.
- **Status:** Not started.

## 8. Continue the game work — only after 1–6 are moving

- **Why:** The game work itself, per `HANDOFF.md` and `CANON.md`: M1 is the face (M1 ONLY directive), Regions wiring continues from the 2026-11-13 state (R5-047 Mythar wired, 77/136, parity 124/130), staging PRs land in composition order, battle-payoff records meet their bar (audit + spec + in-game proof), and good Diamond additions get ported into Crystal one at a time. All of it under the sanitize rule and the full production bar HANDOFF states. These build on a current handoff, a triaged PR list, and proven CI — so they come after stabilization, per the boss's rule.
- **Proof:** Per item: the acceptance terms in its own PR or plan file, shown working — and for anything visual, in-game proof the checker actually looked at.
- **Status:** In progress in the repo's own lanes (last game-code merge: PR #427, 2026-11-13). Sequenced behind items 1–6 for any new lane.

## 9. Land this workshop set

- **Why:** This document and its six companions only help if they are in the repo, on `main`, where agents actually read.
- **Proof:** `WORKSHOP.md`, `BOARD.md`, `WORK_QUEUE.md`, `PIPELINES.md`, `TOOLCHAIN.md`, `AGENT_WORKFLOW.md`, `INDUSTRY_STANDARD.md` present at repo root on `main`, via branch → PR → merge, no deletions.
- **Status:** In progress (drafted 2026-12-04; the `BOARD.md` claim row is already written).
