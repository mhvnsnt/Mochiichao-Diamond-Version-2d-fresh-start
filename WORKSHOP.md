# WORKSHOP — the control room for Mochiichao Diamond (2D, fresh-start)

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** the front door and control room. Every job in this repo starts here. · **Set up:** 2026-12-04, from a live inventory read the same day.

---

## 1. What this game is

Mochiichao Diamond is the 2D game in the Mochiichao line: LeafGreen/Emerald-style, 2D old-school presentation, with all the story (`CANON.md`, owner law 2026-10-30). It is a living game — not a backup, not a parts shelf.

**This repo is the live Diamond line.** The repo `mhvnsnt/Mochiichao-Diamond-Version-2d--mirror` is a backup / private mirror only — proprietary material goes there under the DISC-TO-REPO rule in `AGENTS.md`, and Diamond work does **not** land there as the live line. The public fork (`Mochiichao-Diamond-Version-2d-public-fork`) is reference-only (per `HANDOFF.md`). Do not confuse the three.

Diamond and Crystal are two games on purpose (`CANON.md`): Diamond (this repo) = 2D old-school line; Crystal (`Mochiichao-Crystal-Version-2d`) = the 2.5D/3D line and the owner's main line. Good additions built here get ported into Crystal one at a time; porting never removes anything from Diamond. `HANDOFF.md` also states the older split in its own words: "Diamond feeds Crystal one way; Crystal keeps everything" — read both files and do not merge or rename the two games.

State of the repo at this writing (verified 2026-12-04):

- Default branch `main`, head commit `2f544714362d992a42947d9c76692859148ce281` (2026-11-27, merge of PR #431, PULL-IN-FIRST LAW). Before that: PR #430 merged `HANDOFF.md` (2026-11-22), and PR #427 merged Regions 3–5 NPC wiring (2026-11-13, R5-047 Mythar wired, 77/136, audit parity 124/130).
- Repo size about 970 MB (GitHub repo size 970,345 KB at inventory). Language: TypeScript.
- Root `README.md` exists but is still the AI Studio boilerplate ("Run and deploy your AI Studio app") — it is not a real front door yet. See `WORK_QUEUE.md`.
- `HANDOFF.md` is dated 2026-11-22 and is **stale in places**: it says the last push was 2026-11-20 (main actually moved 2026-11-27, PR #431) and lists open PRs #47/#48/#49/#51/#52 as the in-progress set — the live open-PR list on 2026-12-04 is headed by #429, #428, #312, #58, #57, #56 (see §4). Refreshing HANDOFF is a queue item.
- Open issues: **0** (verified by the issue list on 2026-12-04). GitHub's combined open count is 14, and that count is open pull requests.
- Branches: at least 50 returned on the first page of the branch list (many `feature/gapfill-*`, `feature/*`, `docs/*`, `teardown/*` and staging branches). The exact total was not counted — treat "50+" as a floor, not a total.

## 2. Where everything lives

| Thing | Place |
|---|---|
| Pickup doc (read first) | `HANDOFF.md` (dated 2026-11-22 — check it against live PRs) |
| Canon (read before touching anything) | `CANON.md`, `GAME-BIBLE.md` (30 KB), `SEQUENCE-PLAN.md` (93 KB) |
| Owner directive | `M1-OWNER-DIRECTIVE.md` — M1 ONLY: M1 is the face, all game work to M1 + Crystal |
| Agent law (binding) | `AGENTS.md` — Anti-Clobber Laws, No-Data-Loss, Checkpoint System, Pull-Everything-Then-Swap, Disc-to-Repo, Agent Commons |
| Working method | `WORKING-METHOD.md` — source material is a construction kit; anything proprietary is replaced with the owner's own original material |
| Existing claim board | `show/production/agent-commons/CLAIMS.md` (the Agent Commons — see `BOARD.md`; this workshop's root board points there, it does not replace it) |
| Work log | `WORKLOG.md` |
| Game source | `src/`, `app/`, `index.html`, `package.json`, `vite.config.ts`, `tsconfig.json`, `playwright.config.ts` |
| Show / production | `show/` |
| Docs | `docs/` (includes `docs/NO-DATA-LOSS-RULES.md`, `docs/checkpoint-system.md`, `docs/pull-and-swap-rule.md`) |
| Staging | `staging/` |
| Sprites / source-game folders | `sprite-art/`, `sprites-bake/`, `pokebw2/`, `pokefirered-leafgreen/`, `pokeheartgold/`, `human-characters/`, `avatar-animations-with-a-background/`, `public/` |
| Tests | `tests/` (unit scaffolding, bundle budgets, Playwright e2e in `tests/e2e/`) |
| Tools | `tools/` |
| Loose root files (do not silently delete) | `divs.txt`, `parseJSX.js`, `metadata.json`, `.gitmodules` |
| CI | `.github/workflows/` — see `PIPELINES.md` |
| This workshop set | `WORKSHOP.md`, `BOARD.md`, `WORK_QUEUE.md`, `PIPELINES.md`, `TOOLCHAIN.md`, `AGENT_WORKFLOW.md`, `INDUSTRY_STANDARD.md` (all new, repo root) |

## 3. Reading order for any new job

1. `HANDOFF.md` — then check its claims against the live open-PR list, because it is dated 2026-11-22.
2. `M1-OWNER-DIRECTIVE.md`, `CANON.md`, `GAME-BIBLE.md` (HANDOFF §7's own order), then `WORKLOG.md`.
3. `AGENTS.md` — the law, including the Agent Commons rule: read `show/production/agent-commons/CLAIMS.md` before starting.
4. This file, then `BOARD.md`, `WORK_QUEUE.md`, `PIPELINES.md`, `TOOLCHAIN.md`.

## 4. Live open pull requests (verified 2026-12-04, top of list)

| PR | Title | Base note |
|---|---|---|
| #429 | Docs: pre-made parts first rule (2026-11-20) | Base is older main `76adf22d…` — needs a freshness check before merge |
| #428 | Docs: sourcing rule (2026-11-19) | Base is older main `76adf22d…` — same freshness note |
| #312 | Orchestrator pre-flight close: Tier 2 prompt gap + quota re-check (2026-11-05) | Base is much older main `064498c6…` |
| #58 | teardown-top10: programme ledger (2026-10-30) | Teardown programme index |
| #57 | teardown-skyrim-se T-K8+T-K10: place record + marquee roster | Additive, per its own body |
| #56 | teardown-bw2 T-B4: Habitat List derivation core | Additive, per its own body |

GitHub reports 14 open PRs in total; the full list was not enumerated line-by-line in this inventory, and `HANDOFF.md`'s older list (#47, #48, #49, #51, #52 — staging in composition order, then battle-payoff records, then teardown Shadow of War / Spore) may still be among them. Verify the full list before triage — that is `WORK_QUEUE.md` item 2.

## 5. The boss's rules (apply to every job here)

- **The boss is the boss.** Direct, plain words, work and results first. Report what landed, with proof.
- **Stabilization before new features.** Stale handoff, untriaged PR backlog, and unproven CI get fixed before anything new gets built. The queue is ordered that way.
- **Branch → PR → merge, always.** Never push to `main` directly. Add-only, no force pushes (`HANDOFF.md` §4, `AGENTS.md`).
- **Sanitize rule:** cries, literal dialogue, logos, and images never go in (per `HANDOFF.md`). Proprietary files never go in this public repo — they go to the private mirror under the DISC-TO-REPO rule.
- **Checkpoint-and-save law:** checkpoint first, update after every step; the repo is the save; resume, never restart.
- **No-temp-storage law:** nothing in `/tmp` or any wipeable place. Everything goes straight into the repo or a durable folder.
- **Big binaries are tracked by checksum manifest, not by faith.** No committed checksum manifest was found at the repo root in this inventory — closing that gap is a queue item. In a ~970 MB repo, this matters.
- **Credentials never get committed.** Only `.env.example` is committed, with placeholders. The root README names `GEMINI_API_KEY` for local runs — names only, never values, in any doc or commit.
- **No deletions without the check.** Read the deletion list before every commit and merge. The `no-deletion-guard` workflow enforces this on PRs; the Anti-Clobber Laws in `AGENTS.md` are the full text (written after a 54,456-file wipe in a sister repo).

## 6. How a job starts and ends

**Start:** read in the order above → check the existing Agent Commons claims (`show/production/agent-commons/CLAIMS.md`) and the claim row in `BOARD.md` → take the top unblocked item from `WORK_QUEUE.md` (or the job the boss named) → cut a feature branch.

**End:** checks green (see `PIPELINES.md`) → PR opened with proof attached → merged only when it merges cleanly, CI is green, and the deletion list is empty → claim closed with the state left behind → `HANDOFF.md` updated in the same PR if the state of the game changed.

If any step cannot be done, say which one, why, and what would unblock it.
