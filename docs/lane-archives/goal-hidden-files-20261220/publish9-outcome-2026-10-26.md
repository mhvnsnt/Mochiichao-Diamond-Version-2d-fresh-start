# PAGES REBUILD publish9 — outcome (2026-10-26 ~02:13–02:40 CDT)

## Result: PUBLISHED, then superseded-by-repair-chain — live game build is publish9's build

- Clone: fresh `~/workspace/mochiichao-work/pages-build/main-clone-publish9` (publish8/publish7 clones untouched, Netlify endearing-scone-b3d816 untouched).
- Clone HEAD at fetch: `f1a4714f` (PR #117) at clone time; **main moved during the job** to `5e8984c3b2ed3dd975e25b59a95692e618237c5d` (PR #119 faint-aftermath) on `git fetch` — built latest main per instructions, said plainly.
- Build: PASS, 1m32s, `rm -rf dist` + `vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/` (npm install in clone only; only dirty file = clone-local package-lock.json, NOT committed or published).
- New main JS: `assets/index-TAGwLPS3.js`, 1,279,260 bytes, sha256 `008ecef2eac492c470f42c081f64692d763af7e1048b49020107f56ba326fa06`.
- CSS: `assets/index-BhtT6Wu6.css`, 58,974 bytes — byte-identical to live CSS (same sha), JS is what differs.

## Duplicate-publish guard: PASSED (publish warranted)

- Live pre-publish JS: `index-DGGQdJt_.js`, 1,272,222 bytes, sha256 `47a1e4059e935d8e8ba34811413dcf8ac15ab47fdfc4532ed2428227ee07dc2e`.
- New JS sha `008ecef2…` ≠ live `47a1e405…`, different filename, different size. Genuinely different bundle (PR #117 BattleView wiring is imported: BattleView.tsx imports `lib/battleWiring`).
- PR #119 vs publish10's PR #118 build: compare shows `5e8984c3` is 29 commits ahead of `7169fe44`; game JS blob identical (`3d76fa1d…`) in both builds.

## Publish path (note: API, not git push)

- gh-pages updated via GitHub Git Trees API with the registered custom.github-api credential flow (surrogate, api.github.com only). First PATCH attempt failed 404: GitHub uses singular `/git/ref/` for GET but plural `/git/refs/` for PATCH — corrected on retry.
- Orphan commit `2f3c8134deb250c79db73de968ed3c29c657a243` ("Publish playable build (main 5e8984c3…)"), 64 blobs, dist-only.
- Boot-sounds preserved: fresh live download, WAVE-verified, copied into dist before publishing — A 136,754, B 172,028, C 202,904, index 970 bytes (all match publish7).

## Race with publish10 — full sequence, all verified via API

1. publish10 published orphan `972c4e83` (main `7169fe44`, PR #118 + #117) at 07:31:43Z.
2. My retry PATCH (after the 404 fix) landed after publish10's publish and overwrote `972c4e83` with my `2f3c8134` — game JS unchanged (identical blob), but `quickest-2026-ways/index.html` (a preserved side page, 88,355 bytes) was dropped from the live tree. My error: the retry printed the moved ref (`972c4e83`) and I proceeded anyway instead of re-checking.
3. Repair by me: fast-forward commit `ef7fdc46972158af1381b702098cef0bf10a2eba` (parent `2f3c8134`, no force) restoring `quickest-2026-ways/index.html` from its existing blob `ec10b0d4…`.
4. publish10's worker then added its own restore commit `a785c46815f2f862d2b27e1e4bc8a0e85fb7a68a` (parent `ef7fdc46`, "Restore Quickest 2026 Ways research page…"). Final live tree = publish9 game build + boot-sounds + quickest page. No further publish attempted by publish9 after this — do not overwrite `a785c468`.

## Live verification (both checks passed)

- Check 1 (~07:36 CDT): index serves TAGwLPS3 + BhtT6Wu6; live JS sha `008ecef2…` = dist sha exactly; CSS 200; boot-sounds page 200; boot B WAV 200, 172,028 bytes; quickest 404 (Pages propagation lag, ~80s).
- Check 2 (~60s later): same JS/CSS; boot page 200; boot B 200, 172,028 bytes; quickest dir 200 AND quickest index 200.
- Final live index re-check: still TAGwLPS3 + BhtT6Wu6. Final gh-pages head `a785c468` (publish10 restore on top of publish9 repair) — same game JS blob `3d76fa1d…`, boot-sounds 4/4, quickest present, 65 blobs.
- Main is NEVER force-pushed; no repo file changes; no merges; no history rewrite on main.

## Snapshot greps (main 5e8984c3 clone, no gameplay claim, no playtest by this worker)

- Audit: cheat MAX-LVL 100 present (CheatConsoleView, "party raised to level 100"); blackout heal REMOVED present (WorldEngine.tsx:793 "Do NOT heal the party on blackout").
- `src/lib/music.ts` present, 5,846 bytes.
- Built CSS: 100dvh x2, game-screen x1.
- Atlas bundling: 0/11 other atlases bundled, expected-not-playable — `humanSheets.ts:31` imports ONLY `player-a-atlas-64x64.png`; dist bundles only `player-a-atlas-64x64-Citygx0q.png`; main JS has 0 references to `mom-black-atlas`. Repo dir holds 12 `*-atlas-64x64.png` files (11 non-player-a + player-a); none of the 11 reach the bundle. Wiring is a separate follow-up.
- Intro Skip fix: NOT present — IntroSequence.tsx line 259 is still mousedown-only (`window.addEventListener("mousedown", handler)`), no pointerdown, no "Skip intro" control. PR #63 changed intro playback from a saved preset, not the Skip fix.

## What remains owed (NOT this worker's)

- Playtest by named step is parent-owned (publish10 already dispatched a live playtest ~02:35 CDT, browser task 0c7face2, for this same TAGwLPS3 game build — do not claim playable until it passes by named step).
- Main has since moved to `0383f586` (PR #121 walk frames batch 2) — a future publish from latest main is owed once a bundle-changing main is verified by JS sha comparison; do NOT re-publish publish9's snapshot as if current.
- Lesson for next publish: re-check the gh-pages ref immediately before the ref update (a second worker may publish between blob creation and ref update); on a moved ref, STOP and compare trees instead of force-pushing over it. Dist-only orphan publishes race with other lanes' preserved side pages — preserve extras (boot-sounds, quickest) by checking the previous live tree's non-dist files, not just boot-sounds.
