# UI Art show-and-tell run — Mon 2026-10-26 ~09:18–09:23 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: PROGRESS since the 09:08 run, no new PR/proof yet — menu double-render fix worker advanced to build+render stage; report, do not merge/publish/spawn here

## Repo state — VERIFIED by fresh GitHub API read this run (gh-check.py) + live curl
- Main head: UNCHANGED 1184da229bd3b1e6e6e80a7c6309795dee854794 (merge PR #156, menu-skins wiring).
- gh-pages head: UNCHANGED 845644e488b9ce14f890c64b4b7a7564eac7f6ee (Publish20).
- Live Pages curl this run: assets/index-3me2ePhu.js — still Publish20, 1/1 = 100% current at main 1184da22.
- Open PRs: 8 total, UNCHANGED — UI Art 4 (#153, #154, #155, #157); non-UI Art 4 (#98, #96, #92, #61). All four UI PRs read mergeable_state None (recomputing) on this check — a transient state, NOT a conflict; do not merge over an unknown state.
- No PR opened, merged, or published by this run. Netlify site endearing-scone-b3d816 NOT touched.

## NEW this run — menu double-render fix worker progress (checkpoint menu-layer-fix-checkpoint.md, updated ~09:16 CDT)
- Segment 2 DONE: clean background built. New src/components/game/MainMenuBackground.tsx (rAF delta-time, imperative SVG updates, reduced-motion frozen) + src/lib/mainMenuSymbols.json; IntroSequence.tsx MAIN_MENU only edited (menuV32Background import/use removed, MainMenuBackground as first stage child, LockedStage background = white bleed div); docs/locked-default-title-menu.md layer-fix section appended. Planned PR file list exactly 4 files, 0 deletions; grep confirms 0 remaining references to main-menu-v32-background in src.
- Symbol extraction: 94 symbols kept from v32 PNG visible areas (outside logo/cloud/panel/Mochii rects, y>=620 band only; bbox >120px excluded as arc strokes) — diamond 48, star 22, circle 16, heart 8; y 684–1482, x 22–1174; 78 at y>=905, 16 in the 620–905 fade band.
- Placements untouched: logo y180 w900, cloud (600,738) 700x180, Mochii x170 y790 w110, panels x300–900 at y788/918/1008/1098, same colors; keyboard cycle, save logic, boot/title/fonts untouched. Base verified: IntroSequence.tsx and LockedStage.tsx diff-identical between 9a1430b1 and 1184da22, so the work tree is a valid base for the files this PR touches.
- Segment 3 IN PROGRESS (not done): npm install + tsc + vite build in the work tree, then headless Chromium at 390x844 driving the app to MAIN_MENU, screenshot + second frame ~3s later, frame diff (symbols move, panels/logo fixed, exactly one panel set), panel coords + no covering layer via DOM rects.
- Fix status: fix PR 0/1 = 0%, 390x844 proof 0/1 = 0%. NO "fixed" claim made — evidence gate (Mars, 09:11 CDT, standing) still owed: one-panel-set screenshot + frame diff before Mars re-tests. Live build still carries the double menu until this fix PR merges + publishes.

## Stall-rule decision — NO new worker spawned this run
- The double-render fix worker is ACTIVE (checkpoint updated ~09:16 CDT, Segments 2 done, Segment 3 underway) — not stalled 2+ runs with no worker. Spawning another would duplicate it. PRs #153/#154/#155/#157 are delivered PRs awaiting merge decisions, not stalled work.
- Other lanes, named only, not touched: sprite lane articulation v2-place work and any story/canon notes landing in MEMORY.md during this window are not UI Art lane pieces.

## Still owed (percentages with counts, unchanged unless noted)
- On-main baseline: 27/40 UI systems = 68% (08:06 baseline 26/40 = 65% + skins wiring #156); a fresh 40-system recount after #153/#154/#155/#157 merge is still owed, not invented here.
- Open UI Art PRs: 4 open (#153 day/night spec, #154 research finish, #155 Creator Phase 2, #157 preset definitions); merged-on-main UI PRs today: #151 + #156.
- Double-render fix: build+render stage in progress; PR 0/1, proof 0/1, publish 0/1.
- Interchangeable presets: definitions 10/10 = 100% (#157 open, unmerged); selectable wiring 0/1 = 0%; default untouched 1/1 = 100%.
- Day/night: spec 1/1 = 100% (#153 open); variants wiring 0/1 = 0%.
- Creator Phase 2: PR open 1/1 = 100%, merged 0/1 = 0%; browser playtest of a real recorded export 0/1 = 0%.
- Painted menu backgrounds (show-first only): files on main 10/10 = 100%; wired as menu backgrounds 0/10 = 0% by design, blocked on Mars seeing them.
- Fonts: logo PNG on main 1/1 = 100% (#137); custom logo font shippable 0/73 glyphs = 0%; Behance Kilo/Roadam 0/2 = 0% (blocked on Telegram sign-in route — report only).
- Intro/title research: game-structure coverage 12/12 = 100% with #154 (open, unmerged); Platinum options details 1 partial sub-item, separate.
- Locked default title + v32 menu restoration: merged 1/1 = 100% (#137); phone-menu fix merged 1/1 = 100% (#149, animation claim corrected per Mars 09:08 — see double-render section, not re-counted as done).
- New proof/screenshot in this lane since 09:08: none yet — the fix worker's 390x844 + frame-diff proof is the next expected evidence.

## Decisions needing Mars (not decided here)
- Merge PR #153, #154, #155, #157 — merge calls, re-check gates first (all read recomputing this run).
- Double-render fix: Mars re-tests only after fix PR + publish + 390x844 screenshot proof land; do not re-test the current live build as fixed.
- Phone + desktop playtest of live build index-3me2ePhu.js (skins wiring on live) — still owed.
- Painted backgrounds: Mars to see the 10 v2 PNGs and approve in words before any menu wiring.
- Custom logo font: Mars to approve a flat redraw direction OR supply per-letter flat/vector artwork (67/73 glyphs = 92% still to design).
- This run merged/published NOTHING itself and did not touch other lanes' pieces.
