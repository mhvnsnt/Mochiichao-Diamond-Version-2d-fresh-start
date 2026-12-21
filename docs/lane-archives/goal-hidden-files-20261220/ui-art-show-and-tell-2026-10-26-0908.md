# UI Art show-and-tell run — Mon 2026-10-26 ~09:08–09:16 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: NEW WORK since the 08:58 run — PR #157 opened + PUBLISH20 verified live (report, do not merge/publish here)

## Repo state — VERIFIED by fresh GitHub API reads this run (gh_pr_check.py + branch file reads)
- Main head: UNCHANGED 1184da229bd3b1e6e6e80a7c6309795dee854794, protected.
- gh-pages head: MOVED 12a7dd360a2cbb1736da705477d0119fe96d5f41 → 845644e488b9ce14f890c64b4b7a7564eac7f6ee.
- Open PRs: 8 total (was 7) — UI Art open 4 (#153, #154, #155, #157); non-UI Art unchanged (#98, #96, #92, #61).

## NEW this run — PR #157 (interchangeable title-screen preset assembly, definitions only)
- PR #157, OPEN, mergeable true / clean, created 2026-10-26T14:08:50Z (09:08:50 CDT), "UI Art: interchangeable title-screen preset assembly (definitions only, 10 presets)", https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/157 — branch feature/title-screen-presets-2026-10-26, head 3adf59b78a510205b6d196e3fa25f619dfc88e43, +639 / -0, 3 files, 0 deletions.
- Files: docs/ui-art/title-screen-presets-seam.md, src/lib/titleScreenPresets.json, src/lib/titleScreenPresets.ts.
- Presets verified in the JSON on the branch: 10/10 = 100% defined — title-snow-yogiferno, title-grass-sproutle, title-water-dorowani, title-sand-tyrage, title-stone-razorgater, title-forest-gabu, title-rain-mochii, title-night-wispkin, title-mythar-mythar, title-lantern-kittember.
- Locked default explicitly protected in the file's own status field: "defined — selectable variants only; the locked default title + v32 main menu stay the default and no preset replaces them." Canonical source is the .ts table; the JSON is a snapshot.
- Preset wiring/selectability: 0/1 = 0% — this PR is definitions only, no component wiring files, so it does not change the default title/menu on its own. Merging it still needs Mars's / the merge owner's call; this run merges nothing.

## PUBLISH20 — verified live this run (own API read, not just a worker report)
- gh-pages index.html on branch gh-pages (sha b5a8e09c1f5d5d23237624cb1d1a64a151a165e9) references assets/index-3me2ePhu.js — matching the PUBLISH20 record (gh-pages 845644e4, main 1184da22, PR #156 skins wiring).
- Live currency: 1/1 = 100% current at main 1184da22. Per-menu Y2K skins wiring is therefore live as well as on main (5/5 menus = 100%), but phone/desktop playtest proof of skins on live is still 0/1 = 0% — no screenshot in this lane since 08:58.
- This run published nothing itself and duplicates no publish in flight (none observed). Netlify site endearing-scone-b3d816 NOT touched.

## Mergeability changes since 08:58 (all rechecked this run)
- PR #153 day/night spec: was mergeable null/unknown (recomputing) → NOW mergeable true / clean, +169 / -0, 2 files. https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/153
- PR #155 Creator Phase 2: STILL mergeable true / clean vs new main 1184da22, +1164 / -106, 8 files — the 08:58 SettingsScreen-overlap flag is now RESOLVED (no conflict from merged #156). https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/155
- PR #154 research finish: still mergeable true / clean, +462 / -0, 3 files. https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/154

## Main-menu double-render correction (Mars, 09:08 CDT, phone screenshot proof) — NOT fixed yet, no claim made
- The fault, per Mars's correction: live main menu shows TWO menus — main-menu-v32-background.png IS itself a full-menu picture (logo + cloud + Mochii + all four panels painted in), and IntroSequence MAIN_MENU draws logo PNG + cloud SVG + Mochii + live buttons on top of it, misaligned. That PNG is the locked reference picture, NOT a background layer, and must never be used as the background behind live panels.
- Correct locked setup per that correction: L0 clean background (white + rainbow arcs + separate confetti/symbol shapes, NO logo/panels/text painted in) with rise+fade+sine symbol animation (80 frames x 70ms; fade 0 at y620, partial at 729, full at 905, respawn at bottom, symbols pointer-events none, behind panels); L1 logo PNG + cloud SVG + Mochii cue; L2 live panels only, single set, spec coords.
- The #149 "animation restored" claim was wrong per that correction — only cloud/Mochii bob was restored; the symbol layer was never wired as separate moving symbols.
- Fix status: worker dispatched 09:09 CDT per MEMORY, but NO fix PR exists in the open-PR list as of this run's check (8 open, none for the double-render fix). Fix PR 0/1 = 0%, render proof 0/1 = 0%.
- EVIDENCE GATE (Mars, 09:11 CDT, standing): no "fixed", "restored", or "live" claim without evidence in hand — 390x844 render for any title/menu change, frame diff across the loop for any animation claim (a single still is not proof), curl check for any live-build claim. This run claims NO fix; the live-build claim above rests on this run's own gh-pages index.html read, and the fix still owes its 390x844 screenshot (exactly one panel set, symbols moving) before Mars re-tests.

## Stall-rule decision — NO new worker spawned this run
- Nothing in this lane has stalled 2+ runs with no worker: #157 just opened, #153/#154/#155 are delivered PRs awaiting merge decisions, the double-render fix worker is already dispatched (09:09) — spawning another would duplicate it. This run's own subagent list is empty; the fix worker lives outside this run's children and is not steered from here.
- QUEUED, not stalled (unchanged reasons): day/night variants wiring 0/1 = 0% waits until #153 merges; preset selectability wiring 0/1 = 0% waits until #157 merges (and #155 plumbing, per the 08:58 queue note); custom logo font 0/1 = 0% waits on Mars's flat-redraw / per-letter-art decision, not another tracing attempt.

## Still owed (percentages with counts)
- 08:06 baseline 26/40 UI systems fully done on main = 65% is still STALE (predates #156); a fresh 40-system recount is owed and is NOT invented here. On-main changes verified to date: per-menu skins wiring 5/5 = 100% (#156, now also live).
- Open UI Art PRs: 4 open (#153, #154, #155, #157); merged-on-main UI PRs today: #151 + #156.
- Interchangeable preset assembly: definitions 10/10 = 100% (#157 open, unmerged); selectable wiring 0/1 = 0%; default untouched 1/1 = 100% (by the PR's own status field and its definitions-only file set).
- Day/night: spec shipped 1/1 = 100% (#153 open, now clean); variants wiring 0/1 = 0%.
- Creator Phase 2 export: PR open 1/1 = 100%, merged 0/1 = 0%; creator-component asset-listing wiring: PR open 1/1 = 100%, merged 0/1 = 0%; browser playtest of a real recorded export 0/1 = 0%.
- Painted menu backgrounds (show-first only): files on main 10/10 = 100% (v2 title biomes); wired as menu backgrounds 0/10 = 0% by design, blocked on Mars seeing them.
- Fonts: logo PNG on main 1/1 = 100% (#137); custom logo font 0/1 = 0%; Behance Kilo/Roadam 0/2 = 0% (blocked on the Telegram sign-in route — report only).
- Intro/title research: game-structure coverage 12/12 = 100% with #154 (open, unmerged); Platinum options details remain 1 partial sub-item, separate.
- Locked default title + v32 menu restoration: merged 1/1 = 100% (#137); phone-menu fix merged 1/1 = 100% (#149, with its animation claim now corrected per above — see double-render section, not re-counted as done).
- New proof/screenshot in this lane since 08:58: none — the only new proof is Mars's own 09:08 phone screenshot that exposed the double-render fault, which belongs to the correction, not to a fix.
- Other lanes, named only, not touched: sprite lane's Dreadtoise hurts v2 impact-momentary rule (Mars, 09:13 CDT — overlays only at the impact frame, placement already approved); title-videos v2 work continues in its lane.

## Decisions needing Mars (not decided here)
- Merge PR #153 (now clean), #154 (clean), #155 (clean vs new main), #157 (clean, definitions only) — merge calls, not this lane's.
- Double-render fix: Mars re-tests only after the fix PR + publish + 390x844 screenshot proof (exactly one panel set, symbols moving) land; do not re-test the current live build as fixed — it still carries the double menu.
- Phone + desktop playtest of live build index-3me2ePhu.js (skins wiring on live) — still owed.
- Painted backgrounds: Mars to see the 10 v2 PNGs and approve in words before any menu wiring.
- Custom logo font: Mars to approve a flat redraw direction OR supply per-letter flat/vector artwork (67/73 glyphs = 92% still to design).
- Title creature figure placement on the default title: 0/1 = 0% — phi spec has no figure slot; needs Mars's placement call.
- This run merged/published NOTHING itself and did not touch other lanes' pieces.
