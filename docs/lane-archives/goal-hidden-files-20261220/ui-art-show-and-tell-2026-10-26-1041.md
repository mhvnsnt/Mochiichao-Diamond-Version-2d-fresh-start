# UI Art show-and-tell run — Mon 2026-10-26 ~10:33–10:41 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: ONE UI Art item LANDED this run — PR #163 merged (menu layer fix). Nothing else new in this lane.

## Landed: main-menu layer fix — PR #163 MERGED (not by this run; by the menu-fix worker)
- PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/163
- Title: "Main-menu layer fix: clean animated background, one panel set (no more double menu)"
- Merged: 2026-10-26 10:36:58 CDT (15:36:58Z), merge commit fc58c91dfa441e74b7dea9dfe630fc715ceef7c7
- Branch: feature/main-menu-layer-fix-1; commits on branch include the 5 files below, ending with docs/locked-default-title-menu.md at 10:36:31 CDT.
- Files, 5, +473 / -42 (line replacements inside edited files; v32 PNG stays in repo, unreferenced from src, 0 file deletions claimed by the worker):
  - NEW src/components/game/MainMenuBackground.tsx
  - NEW src/lib/mainMenuSymbols.ts (94 symbols)
  - NEW src/lib/lockedV32Menu.ts
  - EDIT src/components/IntroSequence.tsx (MAIN_MENU only)
  - EDIT docs/locked-default-title-menu.md
- What it fixes (worker-verified 10:33, 390x844 render, before this run's merge): exactly one panel set at phone scale, white + arcs + symbols background only, no painted panels, symbols moving (frame diff 18,811 px, panel interiors 0 px changed), logo/cloud/Mochii coords exact, SETTINGS tap opens the real Settings screen. Known non-regression: BACK TO TITLE wraps to two lines at phone scale (pre-existing).
- NOT yet live: gh-pages UNCHANGED 845644e488b9ce14f890c64b4b7a7564eac7f6ee (Publish20, main 1184da2, PR #156); live Pages curl this run: 200, assets/index-3me2ePhu.js — still Publish20. Do NOT claim the double-menu fix is live on the phone yet. The Segment 7 publish step (Pages publish preserving boot-sounds + quickest, curl-verify new JS + old 404) is still owed by the menu-fix worker / autonomous-continue lane — this run did NOT publish, duplicate, or touch that work, and did NOT touch Netlify site endearing-scone-b3d816.

## Repo state — VERIFIED by fresh GitHub API reads + live Pages curl this run
- Main head: CHANGED 4893f2ed (PR #162) -> fc58c91d (PR #163 merged). No other main change this run.
- Open PRs: 8 total, UNCHANGED set — UI Art 4 (#153, #154, #155, #157); non-UI Art 4 (#98, #96, #92, #61). PR #163 was created and merged inside ~10:36 CDT, so it never appeared in an open list this run.
- This run merged/published NOTHING itself (body forbids it).

## What did NOT change since the 10:18 UI run
- Open UI PRs #153 (day/night spec), #154 (research finish), #155 (Creator Phase 2), #157 (preset definitions) — still open, still awaiting merge calls; gates must be re-checked before any merge.
- Painted menu backgrounds: still 10/10 on main, 0/10 wired as menu backgrounds by design, blocked on Mars seeing them.
- Fonts: custom logo font shippable 0/73 glyphs = 0%; Behance Kilo/Roadam 0/2 = 0% (blocked on Telegram sign-in route — report only).
- Persona-mode dialogue presentation (reported 10:18): Tier 1 0/1 = 0%, Tier 2 0/1 = 0%; now 1 run old, NOT 2+ runs stalled, so no continuation worker spawned under the stall rule. Other-lane items noted only, not absorbed: likeness rule documented 10:34 (human lane), Luigi/Mysterious Figure drafts 10:35–10:39 (human lane, show-first drafts, not UI Art lane work).

## Stall-rule decision — NO new worker spawned this run
- Menu-fix worker just delivered #163; spawning another would duplicate/race its pending publish step.
- Persona-mode item is 1 run old (reported 10:18, this run is the next), not 2+ runs with no worker.
- PRs #153/#154/#155/#157 are delivered PRs awaiting merge decisions, not stalled work.

## Still owed (percentages with counts)
- On-main baseline: prior count 27/40 UI systems = 68% — a fresh 40-system recount after #163 is still owed, not invented here. #163 fixes an already-counted system (locked default menu) from double-render to verified single-panel; it is not counted as a new system in this log.
- Interchangeable presets: definitions 10/10 = 100% (#157 open); selectable wiring 0/1 = 0%; default untouched 1/1 = 100%.
- Day/night: spec 1/1 = 100% (#153 open); variants wiring 0/1 = 0%.
- Creator Phase 2: PR open 1/1 = 100% (#155 open), merged 0/1 = 0%; browser playtest of a real recorded export 0/1 = 0%.
- Painted menu backgrounds (show-first only): files on main 10/10 = 100%; wired 0/10 = 0% by design.
- Fonts: logo PNG on main 1/1 = 100% (#137); custom logo font shippable 0/73 = 0%; Behance 0/2 = 0%.
- Intro/title research: game-structure coverage 12/12 = 100% with #154 (open, unmerged); Platinum options details 1 partial sub-item, separate.
- Locked default title + v32 menu restoration: merged 1/1 = 100% (#137); phone-menu fix merged 1/1 = 100% (#149); menu layer fix merged 1/1 = 100% (#163) — live publish + phone re-test still owed.
- Persona-mode dialogue presentation: Tier 1 0/1 = 0%; Tier 2 0/1 = 0%.

## Decisions needing Mars (held, unchanged)
- The four open UI PRs (#153, #154, #155, #157) each need a merge call; re-check gates first.
- Painted backgrounds: Mars needs to see the 10 v2 paintings and approve in words before any is wired as a menu background.
- Custom logo font: Mars needs to approve a flat redraw direction or supply per-letter flat/vector artwork.
- Next in this lane after #163: Pages publish of main fc58c91, then phone re-test of the single-panel menu (publish + re-test owed, not claimed here).
