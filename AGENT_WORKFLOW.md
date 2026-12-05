# AGENT WORKFLOW — how agents work in Mochiichao Diamond

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** the working method for any agent doing a job in this repo. It pulls this repo's own laws together in one place — it does not replace them. The binding texts are `AGENTS.md`, `CANON.md`, `HANDOFF.md`, `docs/NO-DATA-LOSS-RULES.md`, and the Agent Commons at `show/production/agent-commons/`. · **Set up:** 2026-12-04

---

## 1. Before you touch anything

1. Read `HANDOFF.md` first — it is the pickup doc — then check its claims against the live open-PR list (HANDOFF is dated 2026-11-22 and is stale in places; see `WORKSHOP.md` §1).
2. Read `M1-OWNER-DIRECTIVE.md`, `CANON.md`, and `GAME-BIBLE.md`, then `WORKLOG.md` (HANDOFF §7's own order).
3. Read `AGENTS.md` — all of it. The Anti-Clobber Laws, Checkpoint System, Pull-Everything-Then-Swap, Disc-to-Repo, and Agent Commons rules are standing law, not background reading.
4. Read `show/production/agent-commons/CLAIMS.md` **before starting** (AGENTS.md, standing 2026-10-28). If your task or files are already claimed, coordinate in `TAG-TEAM.md` instead of duplicating. Lanes are assignments, never property.
5. Read `WORKSHOP.md`, register your claim (Agent Commons first, summary row in `BOARD.md`), and take the job from `WORK_QUEUE.md` (top unblocked item) or the job the boss named. Resume from the stated next step — never restart, never re-derive finished work.

## 2. The shape of every job

**Feature branch + PR for everything.** Never push to `main` directly. The repo's own rule (`HANDOFF.md` §4): "Branch → PR → merge, always. Add-only, zero-conflict PRs, no force pushes."

1. **Branch** from current `main`. Name it for the job.
2. **Checkpoint first** (Checkpoint System, `AGENTS.md` / `docs/checkpoint-system.md`): save and log as you build, every version with its own dated file, logs appended never rewritten. Never overwrite a version already shown to the boss.
3. **Build in small, finished steps.** Land work in the repo as it completes — no temp storage, ever (no-temp-storage law). Nothing lives only in `/tmp` or a scratch folder.
4. **Pull in first, pre-made parts first.** Never hand-build what already exists and works: pull in complete existing work first (PULL-IN-FIRST LAW, merged PR #431), and use existing parts/kits before building anything new. Spend the work on the parts that are actually new.
5. **Hold the sanitize and canon rules while you build:** no cries, no literal dialogue, no logos, no images go in; proprietary material never enters this public repo (private mirror only, per DISC-TO-REPO); Diamond stays the 2D line and is never merged into or renamed as Crystal (`CANON.md`).
6. **Run the gates for your lane** (see `PIPELINES.md`): `npm run lint` (typecheck) → `npm run test:all` → `npm run validate:maps` → `npm run validate:dialogue` → `npm run build` → `npm run check:budgets`, plus `npm run test:e2e:gates` when your work touches the gated flows.
7. **Open the PR** with: what changed, what existing work you pulled in or searched first, the gate results, and proof for anything visual (in-game proof you actually looked at — HANDOFF's bar for wired regions and battle payoffs).
8. **Merge it yourself when — and only when — all of these are true:** GitHub says the PR merges cleanly, CI is green, and the deletion list is empty (or the boss added the `approved-deletion` label). A red, conflicting, or lossy PR stays open with a comment naming the blocker.
9. **After merge:** close your claim (Agent Commons + `BOARD.md`) with the state you left, update `HANDOFF.md` in the same PR if the state of the game changed, and keep `WORKLOG.md` current (append, never rewrite).

## 3. Secrets and safety checks before every push

- **Credentials never get committed.** `.env` / `.env.local` are git-ignored; only `.env.example` (placeholders) is committed. An agent never writes a secret value into a file, a doc, a PR, or a chat report. Names of secrets may be written; values may not.
- **Deletion check before every commit and every merge.** Read `git status` and the diff stat. Every deleted file must be one your task meant to delete. A deletion you cannot explain is a hard stop: do not commit, do not push, report what you found. (Anti-Clobber Laws, `AGENTS.md` — written after a 54,456-file wipe in a sister repo. The `no-deletion-guard` workflow enforces the same rule on PRs. Checkpoint files are never deleted; a PR that deletes one is blocked until the boss approves it.)
- **Disc-to-repo confirmation:** a file counts as "in the repo" only when it is present on the remote **and** its PR is merged, verified by an API check (size + SHA match). A local commit or push receipt is not confirmation. Disc cleanup is allowed only for files verified that way; a file that exists only on disc is never deleted.
- **"Owner-approved" means his own words** (`CANON.md` rule 5): a commit, PR, or doc may say the owner approved something only when it quotes what he actually said. If it can't quote him, it doesn't ship.

## 4. Tree and history discipline

- **Own the tree.** Never `git add -A` or `git commit -a` in a working tree you did not fully populate yourself. Before committing, verify the tree is complete: file counts match the remote branch you branched from (your task's own additions aside). In a ~970 MB repo, an incomplete clone is a deletion waiting to happen.
- **No sparse or partial checkouts for commits.** A commit made from a tree that cannot see the whole repo silently deletes what it cannot see. If the trees do not match, stop.
- **No history rewriting.** No force-push, no rebase/amend of pushed work, no branch or asset deletion without a backup and the boss's approval (`docs/NO-DATA-LOSS-RULES.md`). Push incrementally.
- **Conflicts: keep both sides.** If keeping both sides is impossible, stop and name the conflict — do not pick a winner silently, and do not overwrite another lane's work (anti-clobber / no-data-loss).

## 5. How to report to the boss

- **Plain, simple words.** Lead with what he can see: what changed in the game, what to open, what happens next. Keep code and file talk to the minority, and translate it when it is needed.
- **Proof, not process.** "Done" means there is evidence: a PR link, gate output, in-game proof actually viewed. Never claim a visual result you did not look at.
- **Failures first and honestly.** If something is blocked, name the exact blocker, the exact error, and the one step that unblocks it.
- **Log your workflow.** What you did, the tools and settings, and the file paths — in `WORKLOG.md`, the Agent Commons, and your PR. The next agent resumes from your log, not from zero.
- **Report counts with percentages** where the DISC-TO-REPO rule asks for them (in-repo / needs-owner-input / still-owed). If a file's repo status is uncertain, keep it and report it.
