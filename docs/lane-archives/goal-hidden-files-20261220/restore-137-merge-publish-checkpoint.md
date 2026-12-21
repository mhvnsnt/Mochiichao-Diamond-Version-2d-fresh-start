# PR #137 merge + publish — checkpoint

## Segment 1 — GATE + OVERLAP CHECK (2026-10-26 ~07:07 CDT)
- Main at check: 99f0ff40 (PR #138 title action shots merged after #136).
- PR #137: open, not merged, mergeable True, mergeable_state clean (fresh poll, not the old report). Head 81db4dbe, branch feature/restore-locked-default-1, base 7c148bdc.
- PR #136: closed/merged, merge_sha 7c148bdc, 8 files (IntroSequence +162/-27, logo official band, IntroVideoCreatorScreen, IntroVideoPlayer, StartScreenCreator, StartScreenPlayer, startScreenPlayback, titlePlayerPreference).
- PR #137: 7 files, +335/-216, 0 deletions (docs/locked-default-title-menu.md new, main-menu-v32-background.png new, mochiichao-main-logo.png new, puffy-cloud.svg new, IntroSequence +176/-196, LockedStage.tsx new +71, StartScreenCreator +7/-20).
- Overlap files: 2/7 = 29% (IntroSequence.tsx, StartScreenCreator.tsx) — but #137's IntroSequence change (-196 lines, player blocks out of default path, locked phi stage + v32 menu) is NOT contained in #136's (+162/-27 DOM restore).
- Key #137 files verified ABSENT from main (404): LockedStage.tsx, mochiichao-main-logo.png, main-menu-v32-background.png, locked-default-title-menu.md (4/4 missing).
- DECISION: #137 is NOT fully subsumed by #136. It still adds value: LockedStage resize-aware scaler, logo PNG (never font text), v32 menu art/panels, intro scenes, player-as-preset wiring. Proceed to merge.

## Segment 2 — MERGE (2026-10-26 ~07:07 CDT)
- Pre-merge gate re-checked: mergeable True, mergeable_state clean.
- MERGED: PR #137, merge sha 63c956715e53bf47383e92f084ee8aa3f16f0416, main verified == merge sha. 0 file deletions, no force-push, no rebase.
- NOTE: another lane's publish15 (from pre-#137 main 99f0ff40) was dispatched separately — it must NOT overwrite this publish. This publish uses a fresh clone (main-clone-publish16) of the NEW main head and re-checks gh-pages before updating (publish10 race lesson).

## Segment 3 — PAGES PUBLISH (2026-10-26 ~07:07-07:25 CDT)
- Fresh clean clone main-clone-publish16, HEAD verified == API main 63c95671 (merge of PR #137). No use of the other lane's main-clone-publish15.
- npm ci failed as known (lock-sync owed separately, not fixed here); npm install fallback OK (237 packages). rm -rf dist, vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/ PASS (1m29s).
- New build: JS assets/index-C3LM_F40.js 1,256,897 bytes, CSS assets/index-Bea6Gd-_.css. Dist contains restored assets: mochiichao-main-logo, main-menu-v32-background, m-heavensent-studios-logo.
- Extras preserved from publish14 dist: boot-sounds/ (A 136,754 / B 172,028 / C 202,904) + quickest-2026-ways/index.html 88,355. Netlify endearing-scone-b3d816 untouched. Main never force-pushed.
- Published: gh-pages dccb5007f845d55dfb69898cb033bb6a091d4989, from prior gh-pages 82456746 (publish14) with re-check immediately before update — gh-pages had NOT moved (other lane's publish15 had not landed at publish time).
- LIVE VERIFIED (curl, after ~45s Pages lag): index 200, references index-C3LM_F40.js; JS 200, 1,256,897 bytes; boot B 200, 172,028 bytes; quickest 200, 88,355 bytes; old JS Bj8GUqTw 404; gh-pages head still dccb5007 at verification time.
- RACE WARNING: if the other lane's publish15 (built from 99f0ff40, WITHOUT #137) lands after this verification, it will overwrite live with the older build. Parent must re-check live JS after any publish15 landing and re-publish from 63c95671 if overwritten.
