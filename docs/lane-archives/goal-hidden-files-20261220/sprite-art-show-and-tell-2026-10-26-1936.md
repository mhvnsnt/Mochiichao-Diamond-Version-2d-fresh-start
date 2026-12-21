# Sprite Art show-and-tell run — 2026-10-26 ~19:36–19:40 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1926.md (main head 5c1e143a at close, PR #232).

Checks this run: git ls-remote live main, lane log mtime/tail, CHECKPOINT-COORDINATOR.md mtime, CHECKPOINT-V2-VERIFICATION.md mtime, bake render counts, v2-proof count, newest staged dirs, direct subagents (none).

## NEW since 19:26 — Sprite Art lane

### 1. Live main UNCHANGED — no new merge
- Live main head still 5c1e143abccf5cda4fb3e214a59b3ed07627f5f7 (PR #232). No new PR merged in this window.
- Human-lane draft PR #234 (not a merge, not sprite-art lane): branch feature/human-lane-100-art-20261026, head dfcf044a, draft=true, mergeable clean at check, 263 files all added, +6254/-0, ~38.4 MB, 0 code files. On-main after that draft would be 424/432, not 432 (Tamsen 8 held out). Gates owed before any merge: full build + lint + validate on fresh clone at PR head NOT run. Recorded here only as a during-run MEMORY note; do NOT report it as a sprite-art merge.

### 2. BOTH-SOURCES WIRING V2 CONFIRMED + MOCHII'S DIR GOOD (19:33)
- Mars confirmed the walk-both-sources show sheet/manifest and Mochii's walk dir as good.
- Activation now running: frames-dir drives 42/51 (astroleviathan unblocked + Mochii confirmed), 9 gap-fill creatures stay sheet-only until walk-fill confirmation.
- Dorowani/Gabu paths point at confirmed rebuilt sets, not old live dirs.
- Staged source (unchanged files, confirmed not rebuilt): sprite-art/animation/expanded-scope/walk-both-sources-20261026/ — v2 manifest WALK-GATE-ACTIVATION-V2-20261026.json + show sheet walk-both-sources-show-sheet-20261026.png + STAGED-WIRING-DIFF-20261026.md. NO PR, NO game change claimed from this confirmation alone.

### 3. CANON HAND BUILDS CONFIRMED (19:34)
- Mars confirmed the 7 canon hand sets (wings aerobeak/stormtalon/zephling, tentacles astroleviathan/inklet/krakenox/toxitacle), conditional "I guess" phrasing as with the earlier hand-pass confirmation.
- 56/56 hand frames, 0 flagged, hands only, 0 face overlays. Staged dir: sprite-art/animation/expanded-scope/articulation-back-view/canonhand-20261026/canonhand20261026-combined-show-sheet.png. NO PR, NO lock claimed.

### 4. LUSTRE FULL 510 CONFIRMED EXCEPT WISPKIN (19:34) + WISPKIN REVISION STAGED
- Mars confirmed all 460 new looks except Wispkin's 10. Full 510 = 50 pilot + 460 new, manifest 51 creatures, 0 collisions.
- WISPKIN REVISION ORDERED: his variants are all too dark — colors must show AND his mask must show, even if the mask changes color (mask may recolor, but must stay visible/high-contrast against the body; darkening into the body forbidden).
- Revision staged, Wispkin-only, other 500 looks locked untouched: sprite-art/animation/expanded-scope/lane100/lustre-wispkin-revision-20261026/ — 10 revised PNGs + 10 swatches + show sheet wispkin-revision-show-sheet-20261026.png + manifest + builder.
- Measured root cause (revision NOTES): pilot white-protection (v>=0.92, s<=0.12) never fired on Wispkin's base front (lightest entry v=0.80); old mask mean v 0.29-0.62. Revised rule: mask = warm hue 20-55 deg + v>=0.28 (5 entries, 228/748 px), mask held v in [0.92,1.00]; body lifted to mean v 0.47-0.65; mask mean v 0.96 in all 10; contrast 3.84-9.49, all >=3.0 gate. 10/10 kinds, 16/16 palette entries changed, 0 identical palettes. Staged only, NO PR, NO lock.
- Full build staged dir: sprite-art/animation/expanded-scope/lane100/lustre-full-20261026/ — 46 creature subdirs + 6 combined sheets + full manifest (51 keys).

### 5. DOROWANI T-POSE FINE (19:36) — lifts part of the VFX refinement, Dorowani only
- Mars: T-pose is fine for Dorowani — some Pokemon stand in T-pose, he does not care.
- Effect: LIFTS the no-T-pose part of the Dorowani VFX refinement for Dorowani only: use his other front sheet poses where they exist, usual pose fine even when it reads T-pose.
- NOT lifted: mouth-origin rule + up-right 45-degree aim rule still stand; the 2D-only game-path rule is NOT lifted.

### 6. PLAYER VFX UP-RIGHT 45-DEGREE AIMFIX STAGED + STILL LANDING (19:36–19:39)
- Dir: sprite-art/animation/expanded-scope/articulation-vfx-origin-fix-20261026/player-aimfix-20261026/ — manifest PLAYER-VFX-AIMFIX-MANIFEST-20261026.json, sets list 204.
- Model (manifest): FireRed battle_anim_mons.c TranslateSpriteLinearFixedPoint + player (72,80) -> opponent (176,40) = RIGHT + UP; Pokemon does NOT hardcode 45 deg — direction (up-right) is Pokemon's, cell-space steepness (~45 deg) is Mars's rule. Rebuilt from base cells at measured origins (origins NOT re-measured, NOT moved); old flat-right beams NOT flipped/shifted. Opponent mirror (down-left) is NOT in this pass.
- Counts at 19:39: 51 creature dirs + show-sheets 52 (51 before/after + 1 Dorowani direction-proof) + GIFs 51. Show-sheets grew 24 -> 42 -> 52 during this run, so the worker is ACTIVE elsewhere — this run spawned nothing for it and did not duplicate it.
- Supersedes: flat-right player VFX dir articulation-vfx-origin-fix-20261026/player/ (marked in this manifest only; old dir NOT overwritten/deleted). Staged only, NO PR, NO lock.

### 7. MOCHIODEX MOCK FRESHNESS FLAG (19:36) — fix worker running elsewhere
- Mars: the Dorowani portrait in the Mochiodex entry mock is NOT his most recent cut — the most recent sheet has the little white part between his legs cut off.
- Fix worker running (elsewhere, not this run): prove the mock's old source, locate the most recent Dorowani cut, rebuild the mock from it, staged show-first.
- Current mock on disk (pre-fix): sprite-art/animation/expanded-scope/mochiodex-20261026/mochiodex-entry-mock-20261026.png (19:32). Do NOT present it as the fixed mock.

### 8. WISPKIN FRONT/BACK MISLABEL (19:37) — fix worker running elsewhere
- Mars: the Wispkin images on the revision sheet are all BACK images while other creatures show fronts — a file labeled front is actually a back.
- Fix worker running (elsewhere, not this run): audit Wispkin's front/back labeling, find his true front images, rebuild the revision sheet + his 10 variants from a true front, report the mislabeled file(s).
- This means the Wispkin revision in §4 is NOT final until that rebuild lands — do NOT present the current revision show sheet as front-verified.

## UNCHANGED / STILL OWED
- Lane log mtime: 2026-10-26 19:33 CDT (entries through 19:35 in tail text; mtime predates the 19:35 entries' display, so mtime alone is not the watermark — use the 19:26 run file + MEMORY deltas). Coordinator checkpoint UNCHANGED: 03:37 CDT. V2-verification checkpoint UNCHANGED: 03:32 CDT.
- Bake renders unchanged: dorowani renders = 27, gabu renders = 24, v2-proof = 67 (file listing). No Blender bake process running at check time (ps grep clean).
- Mythar v6 ship NOT landed: main head is still PR #232's merge, not a Mythar cutout ship. Lane core still 14/15 = 93% until the Mythar v6 ship re-run is approved by Mars and lands (v6 ship worker died in runtime restart 19:16 CDT, re-run awaiting his go-ahead — do NOT spawn it without that approval, do NOT claim 100%).
- Still owed: footprint PR/ship after 51/51 confirmation; both-sources activation PR (9 gap-fill sheet-only pending); VFX opponent mirror sweep (down-left, NOT in player aimfix pass); Wispkin revision front-rebuild (§8) + its confirmation; Mochiodex mock rebuild (§7) + confirmation; lustre 510 PR/ship after Wispkin revision confirmation; canon-hand PR/ship after confirmation; live Pages rebuild on latest main (last published build was Pass 8 main 615c59aa, pre-#231/#232) + phone playtest (Mars's step).
- No direct subagent children of this run. No worker spawned by this run — every owed item either just progressed, is confirmed-awaiting-PR/ship, is in flight elsewhere (player aimfix, Wispkin front/back fix, Mochiodex mock fix), or needs Mars's approval first (Mythar v6 re-run).
- Owed list is NOT at 100%, so no next-plan draft triggered by this run (next-plan research ordered 19:29 triggers at lane 100%, not now).

## FOR THE MAIN AGENT (new since 19:26, Sprite Art lane — present with actual files, not description alone)
- Both-sources wiring V2 CONFIRMED: sprite-art/animation/expanded-scope/walk-both-sources-20261026/walk-both-sources-show-sheet-20261026.png
- Canon hands CONFIRMED 7/7: sprite-art/animation/expanded-scope/articulation-back-view/canonhand-20261026/canonhand20261026-combined-show-sheet.png
- Lustre full 510 CONFIRMED except Wispkin: sprite-art/animation/expanded-scope/lane100/lustre-full-20261026/lustre-full-combined-batch1-20261026.png (batches 1-6 exist)
- Wispkin revision STAGED (not front-verified — see §8): sprite-art/animation/expanded-scope/lane100/lustre-wispkin-revision-20261026/wispkin-revision-show-sheet-20261026.png
- Player VFX aimfix STAGED 204 sets: sprite-art/animation/expanded-scope/articulation-vfx-origin-fix-20261026/player-aimfix-20261026/show-sheets/dorowani-player-vfx-aimfix-direction-proof-20261026.png
- Mythar v6 confirmed but STILL NOT shipped — do not report it as merged. Main still 5c1e143a.
