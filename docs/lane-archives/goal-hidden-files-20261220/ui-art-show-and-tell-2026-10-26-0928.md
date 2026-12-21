# UI Art show-and-tell run — Mon 2026-10-26 ~09:28–09:33 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: PROGRESS since the 09:18 run — menu layer-fix worker advanced live during this run to the locked-menu-as-data stage; no new PR/proof yet, nothing merged/published by this run, no worker spawned

## Repo state — VERIFIED by fresh GitHub API read this run (gh-check.py, twice) + live Pages curl
- Main head: 2f5b4b86d8e390f841047158c4cf11b25b905667 — merge PR #158 (articulation v3 retime, OTHER lane, sprite/articulation). Changed since the 09:18 UI run (was 1184da22, PR #156).
- gh-pages head: UNCHANGED 845644e488b9ce14f890c64b4b7a7564eac7f6ee (Publish20, main 1184da2, PR #156).
- Live Pages curl this run: 200, assets/index-3me2ePhu.js — still Publish20, pre-#158. The live build does NOT yet include #158 and does NOT yet include the menu layer fix.
- Open PRs: 8 total, UNCHANGED — UI Art 4 (#153, #154, #155, #157); non-UI Art 4 (#98, #96, #92, #61). All four UI PRs read mergeable_state None (recomputing) on both checks this run — transient, NOT a conflict; do not merge over an unknown state. This run merged NOTHING (body forbids it) and did not touch Netlify site endearing-scone-b3d816.

## NEW this run — menu layer-fix worker advanced DURING this run (read-only inspection of its work tree; this run did not touch that tree)
- Timestamps observed: src/lib/mainMenuSymbols.ts 09:26:37, src/lib/lockedV32Menu.ts 09:28:24, src/components/game/MainMenuBackground.tsx 09:28:48, src/components/IntroSequence.tsx 09:29:25, worker checkpoint updated 09:32:37 (Segment 4 + Segment 5 written).
- Segment 4 DONE (scoped honestly): tsc first failed on JSON import (TS2307, resolveJsonModule off) — fixed by shipping symbol data as src/lib/mainMenuSymbols.ts, same 94 symbols (diamond 48, star 22, circle 16, heart 8; grep shape count 95 = 94 symbols + 1 type line), no tsconfig change.
- NEW src/lib/lockedV32Menu.ts (82 lines): the WHOLE locked menu as data — canvas 1200x1500, logo image OFFICIAL (never font text) x150 y180 w900, cloud x250 y648 700x180 centre (600,738) bob 6/5s, Mochii x170 y790 110x110 bob 8/4.5s, 4 panels (CONTINUE pink #f9a8d4/#f472b6 y788 h110; NEW GAME yellow y918; SETTINGS blue y1008; BACK TO TITLE green y1098; all x300 w600 h70 except CONTINUE, radius 28, border 3, selected 4/#fbbf24), layered-animated white background + rainbow arcs centre (600,454). MAIN_MENU + MainMenuBackground now render FROM this object (IntroSequence.tsx imports LOCKED_V32_MENU).
- HONEST GAP, stated in the module header and checkpoint — do NOT over-claim: the selectable full restore is NOT in this PR. Existing Settings RESET TO LOCKED DEFAULT (v32) row is untouched and is NOT a full menu restore; MAIN_MENU previously read only cursorColor/cursorGlyph + --menu-font, everything else hardcoded, so no user action could change the locked menu away and no row could swap it back. Follow-up owed (documented as "Full snapshot preset gap"): persisted activeMenuConfig store field + MAIN_MENU reading it + Settings RESTORE LOCKED V32 row + a real change-away path + change-away/select/identical-render verification. Until that follow-up lands, this PR is a restore point in code (default path renders locked data), NOT a Settings-selectable snapshot under Mars's TRUE RESTORE DEFINITION (2026-10-26 09:26 CDT). The 09:25/09:26 correction is therefore PARTIALLY addressed (data exists, selection does not) — report it that way, never as "preset done."
- Segment 5 IN PROGRESS (not done): tsc running backgrounded at checkpoint time, then vite build, serve dist, headless Chromium at 390x844 driving to MAIN_MENU, screenshots at t and t+3s, frame diff, DOM rect checks (one panel set, spec coords, no covering layer, taps), then PR + publish.
- Final PR file list (to verify at upload): NEW MainMenuBackground.tsx, NEW mainMenuSymbols.ts, NEW lockedV32Menu.ts, EDIT IntroSequence.tsx (MAIN_MENU only), EDIT docs/locked-default-title-menu.md. 0 deletions. The v32 PNG stays in the repo, unreferenced from src.
- BASE FLAG for PR time (not a blocker claim): the worker's tree is based on the 9a1430b1/1184da22-era IntroSequence; main has since moved to 2f5b4b86 (#158). The worker must re-verify no #158 file overlap with IntroSequence.tsx before uploading.
- Fix status: layer-fix PR 0/1 = 0%, 390x844 proof 0/1 = 0%, selectable "Locked v32" restore 0/1 = 0%, publish 0/1 = 0%. NO "fixed" claim made — evidence gate (Mars, 09:11 CDT, standing) still owed.

## Stall-rule decision — NO new worker spawned this run
- The layer-fix worker is ACTIVE during this run (files touched 09:26–09:32, checkpoint updated 09:32) — not stalled 2+ runs with no worker. Spawning another would duplicate/race it and the main autonomous-continue cron's await of the same worker. PRs #153/#154/#155/#157 are delivered PRs awaiting merge decisions, not stalled work.

## Other-lane notes seen this run, named only, not touched
- MEMORY.md update during this run (sprite/articulation lane, not UI Art): Mars ~09:31 CDT approved Dreadtoise hurts impact-only as the template + a template-save rule (complete restorable package in the repo, verified by rebuild, not a description/picture); Mochii hurts base do-not-resend (confirmed good twice); v2-place attackpersist superseded by PR #158 retime (toothless). None of these change UI Art owed items; do not re-send Mochii hurts base or v2-place attackpersist.

## Still owed (percentages with counts, unchanged unless noted)
- On-main baseline: 27/40 UI systems = 68% (skins wiring #156 on main; #158 is not a UI-system count change). A fresh 40-system recount after #153/#154/#155/#157 merge is still owed, not invented here.
- Open UI Art PRs: 4 open (#153 day/night spec, #154 research finish, #155 Creator Phase 2, #157 preset definitions); merged-on-main UI PRs today: #151 + #156.
- Double-render fix: data + render-from-data stage done in work tree; PR 0/1, proof 0/1, selectable restore 0/1, publish 0/1.
- Interchangeable presets: definitions 10/10 = 100% (#157 open, unmerged); selectable wiring 0/1 = 0%; default untouched 1/1 = 100%.
- Day/night: spec 1/1 = 100% (#153 open); variants wiring 0/1 = 0%.
- Creator Phase 2: PR open 1/1 = 100%, merged 0/1 = 0%; browser playtest of a real recorded export 0/1 = 0%.
- Painted menu backgrounds (show-first only): files on main 10/10 = 100%; wired as menu backgrounds 0/10 = 0% by design, blocked on Mars seeing them.
- Fonts: logo PNG on main 1/1 = 100% (#137); custom logo font shippable 0/73 glyphs = 0%; Behance Kilo/Roadam 0/2 = 0% (blocked on Telegram sign-in route — report only).
- Intro/title research: game-structure coverage 12/12 = 100% with #154 (open, unmerged); Platinum options details 1 partial sub-item, separate.
- Locked default title + v32 menu restoration: merged 1/1 = 100% (#137); phone-menu fix merged 1/1 = 100% (#149, animation claim corrected per Mars 09:08 — see double-render section, not re-counted as done).
- New proof/screenshot in this lane since 09:18: none yet — the fix worker's 390x844 + frame-diff proof is the next expected evidence, after its tsc/build.

## Decisions needing Mars (not decided here)
- Merge PR #153, #154, #155, #157 — merge calls, re-check gates first (all read recomputing this run).
- Double-render fix: Mars re-tests only after fix PR + publish + 390x844 screenshot proof land; do not re-test the current live build as fixed. Selectable "Locked v32" restore needs its follow-up PR after the layer fix.
- Phone + desktop playtest of live build index-3me2ePhu.js (skins wiring on live) — still owed; live does not yet include #158.
- Painted backgrounds: Mars to see the 10 v2 PNGs and approve in words before any menu wiring.
- Custom logo font: Mars to approve a flat redraw direction OR supply per-letter flat/vector artwork (67/73 glyphs = 92% still to design).
- This run merged/published NOTHING itself and did not touch other lanes' pieces.

## Late note (arrived after the log body was written, other lane only)
- MEMORY.md update ~09:36 CDT (articulation lane): Mars locked Mochii attacks retime (Mode B persistent, toothless) as canon-draft animation; already on main via PR #158, no duplicate push. Template package PR (impact-only template) still in flight separately. Not a UI Art lane item; recorded here only so the next UI run does not mistake it for UI progress.

## Post-log correction (re-checked before finishing, ~09:41 CDT)
- Main head moved AGAIN during this run: now 1267327d18b06ff8d8d1fbee557f16a508425d29 (merge PR #159, impact-only template v1, OTHER lane — 35 files, 0 deletions, rebuild proof 14/14 cells pixel-identical). The "main 2f5b4b86" lines above were correct at the time of the two full checks but are superseded by this. UI open PRs #157/#155 confirmed still open on the re-check; the full 8-PR list was verified in the earlier full check. The layer-fix worker's base flag now applies against 1267327d, not 2f5b4b86 — it must re-verify IntroSequence.tsx overlap at PR time. Live gh-pages was not re-checked on this last pass and is still reported as Publish20 from the full checks; the next run must re-verify it, since a publish could land in between.
