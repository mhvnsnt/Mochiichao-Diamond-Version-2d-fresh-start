# Sprite Art show-and-tell run — 2026-10-26 ~18:26–18:28 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1826.md (main head bb21e8fb at close; that file was written 18:21, so 18:22–18:26 events are NEW here).

Checks this run: git ls-remote live main, lane log tail/mtime, CHECKPOINT-COORDINATOR.md mtime, CHECKPOINT-V2-VERIFICATION.md mtime, bake render counts, v2-proof count, trueback sets + walk-gap-fill counts, newest staged dirs, direct subagents (none).

## NEW since 18:21 — Sprite Art lane

### 1. Main head UNCHANGED — no new PR merged
- Live main head still bb21e8fb5e59938ad04d4760eaa15e5a8751fe3d (PR #229, title full-res videos). No merge in this window.

### 2. BATCH B 15/15 = 100% APPROVED (Mars 18:25 CDT)
- Mars approved the Stormtalon + Finblade front rebuilds ("that works, that's good"). Front rebuilds are now the canonical Batch B versions; their back-reading Batch B originals are retained staged as superseded, never overwritten.
- Staged show files: sprite-art/animation/expanded-scope/stormtalon-finblade-front-rebuild-20261026/stormtalon-before-after-front-rebuild-20261026.png + finblade-before-after-front-rebuild-20261026.png (+ builder + per-creature dirs).
- Batch B ships the front rebuilds when its PR lands — PR not yet opened by this run.

### 3. WALK GAP FILL COMPLETE, STAGED (18:23 CDT record)
- 61/61 new files = 100% of audit gaps: locked-side 10/10 (20 cells), partial dirs 8/8 (32 frames), Punchkid side_2 1/1, 51st-look dir 1/1 (8 frames, built from its OWN cells, 0 base Strikechamp frames). Roster walk coverage 51/51 = 100%.
- Walk-gap-fill dir now 113 files (was 110 at 18:16): +3 in this window = walk-gap-fill-combined-20261026.png + WALK-GAP-FILL-COUNTS-20261026.md (18:22) + partial-dirs notes file (18:20).
- Ship + lock ONLY after Mars confirms. Caveats on record: Megalochrome 1-2px ripple remnant; Stormtalon cloud puffs retained; Punchkid side_2 is walk-sheet style not locked-pixel redraw; 51st-look manifest labels wrong (eye-mapped, not rewritten); Shellguard frame_count 13 vs 14 entries pre-existing; cocoonode/wispkin sides reuse front cells (scale pulse / hover tilt), not new profiles.

### 4. TWO-BACKS PICK DECIDED: A FOR BOTH (18:23 CDT)
- Strikechamp back = relabeled cell 4 (atlas 256,0, gold back plate); Shellguard back = relabeled cell 1 (atlas 64,0, domed shell + red studs). Generated backs for these two SUPERSEDED (kept, not deleted); their trueback-sets are stale and being rebuilt from pick-A cells.
- Why only these two needed a pick: every other creature had exactly ONE back candidate — nothing to choose between.
- Pick sheets (staged, show-first, from 18:20): sprite-art/animation/expanded-scope/trueback-20261026/twobacks-strikechamp-pick-20261026.png + twobacks-shellguard-pick-20261026.png.

### 5. FRONT-VIEW DIRECTION SWEEP ORDERED (Mars 18:26 CDT, repeated complaint)
- ALL front-view sets not yet switched still blast RIGHT when they should fight LEFT. Switched ones are fine; the unswitched remainder is the defect.
- Passed to the VFX origin worker as a coverage expansion: audit ALL front-view attack sets (all creatures, all 4 attack types, not just projectile sets), do NOT redo already-switched ones, switch every still-right-traveling opponent set to LEFT travel whole-cell; back-view (player) sets stay RIGHT.
- VFX origin work dir now live: sprite-art/animation/expanded-scope/articulation-vfx-origin-fix-20261026/ (opponent subdir from 18:23, player subdir created 18:27, still empty — work in flight, no output files yet to show). Related standing item: Dorowani attack direction/origin still broken (18:22: shoots wrong direction AND not from his mouth; eyes + mouth treatment works, option-3 style kept on impact frames; NO T-pose base).

### 6. Lane-log sections landed since 18:12 (staged, show-first, no PR)
- Kittember glow v1-vs-v2 show sheet (18:20): title-creatures-9/work/kittember-bubbles/kittember-glow-v1-vs-v2-show-20261026.png (2000x1398). V1 shipped via PR #219; V2 staged only, NO swap until Mars sees it. Figure pixels identical; only the glow layer differs (v2 whiter/brighter, larger halo).
- Walk gate from Black 2 code (18:25): sprite-art/animation/expanded-scope/walk-gate-black2-20261026/ (evidence doc, walk-gate-show-sheet-20261026.png, activation JSON, build script). Verdict: Black 2 walks from the sheet's own cells, no separate walk-frame file; walk-frames/ dirs marked NON-AUTHORITATIVE (kept, not wired, not deleted). Caveat: our side-cell direction assignments are extractor-assigned, NOT cell-by-cell verified — must be verified before any game change. NO game change, NO PR.
- Dorowani other 6 walk frames: show + fix done, staged (18:3x): walk-frames/dorowani-walkfix-20261026/other6-20261026/ (as-is sheet, before/after sheet, 6 rebuilt 64x64 cells). As-is: 0/6 already correct (same off-likeness design as left_0/1); fixes use locked cell per direction, own foot/leg pixels only, 0 new colours, baked shadows stripped.

### 7. In flight elsewhere — do NOT duplicate
- Cry-gate activation inspect (18:24): title-creatures-9/work/cry-gate-activate-inspect-20261026.py + log — inspecting the CORRECT title path(s) only for startPrompt=true caller work; PR #227's gate itself is merged but dormant.
- Mythar leg-tool v6 worker (other lane, per 18:19 lift): candidate comparison running at 18:27 (OpenCV Telea/NS, BIH, MIGAN, nearest-strong candidates on leg boxes) — no v6 file landed in sprite-art dirs yet; do NOT spawn a duplicate Mythar worker.
- No direct subagent children of this run. No worker spawned by this run — every owed item either just progressed, is approved-awaiting-PR, or already has a worker elsewhere; none showed 2+ consecutive runs with no worker and no progress.

## UNCHANGED / STILL OWED
- Lane log mtime: 2026-10-26 18:26 CDT (was 18:12). Coordinator checkpoint UNCHANGED: 03:37 CDT. V2-verification checkpoint UNCHANGED: 03:32 CDT.
- Bake renders unchanged: dorowani renders = 27, v2-proof = 67. No Blender bake process running for this lane. Bake remains STOPPED under the 17:16 game-path 3D/T-pose ban + PR #222 deletion.
- Trueback sets unchanged: 443 files. Trueback pixel-back Mars eyes 10/10 + trueback sets Mars confirmation still owed (now with Strikechamp/Shellguard sets being rebuilt from pick-A cells).
- Still owed / show-first (not spawned here): Mythar leg v6 (in flight, show-first, ship only after Mars confirms); cry-gate activation (startPrompt=true caller); VFX origin fix + new front-view sweep (in flight); Dorowani walkfix + Razorgater walk-cell Mars eyes; Reaperdile shadowfix Mars confirmation; True Elements 7 decisions; editor blink match-or-leave; live Pages rebuild + phone check (Mars's step, last).
- Owed list is NOT at 100%, so no next-plan draft triggered by this run.

### 8. ADDENDUM — recorded during this run's close (18:27 CDT)
- GABU WALK-FRAMES SHELL MISSING (Mars, on walk-gate sheet): Gabu's walk-frames dir version is incorrect — missing his shell. Gabu walkfix worker ordered (audit full dir, rebuild from locked cells with shell, show-first).
- DOROWANI FRAMES-DIR CONFIRMED MUDKIP-LIKE by Mars (same verdict as walkfix audit) — his fixed versions (left 2 + other 6) are already staged and shown, awaiting his confirmation to replace; game walks from sheet cells per the Black 2 gate, so the wrong frames-dir set does not affect gameplay today.

### 9. ADDENDUM 2 — recorded during this run's close (18:28 CDT)
- DOROWANI OTHER-6 APPROVED WITH ONE CORRECTION (Mars: "You fixed it. Perfect."): remaining = delete the little white space between his legs where he's taking the step, in the walking DOWN stride frame (down_0, legs apart). Removal worker ordered on the fixed down frames (alpha-only gap removal, 0 leg/foot pixels eaten, show-first).

### 10. ADDENDUM 3 — recorded during this run's close (18:29 CDT), main head CHANGED during this run
- PR #230 MERGED (Creature Mode Pass 8, Mars order "get egg + compatibility + walk + palette done"): merge commit 615c59aa7137e46adff9f03b9235ff3adb0bedc6, VERIFIED as live main head via git ls-remote at 18:29 CDT (supersedes §1's bb21e8fb reading from 18:27). 28 files, 0 deletions (31 lines replaced inside modified files), mergeable clean, Netlify deploy-preview success. Contents: egg + compatibility (store daycarePartner + daycareEgg, compatibility 50 same-species / 20 different-species, egg roll at 256-step checks, egg species = Guardian base form, hatches Lv 5 after 256 more steps); walk wiring via creatureWalkFrames.ts + playerWalkFrameUrl (Mochii/Razorgater/Kittember walk frames were ALREADY in repo assets via PR #91, byte-identical — Tyrage was the only missing set, 9 Tyrage walk files in PR); palette swaps via creaturePaletteSheets.ts into Garden screen (Bright 0.40 toward (255,240,190), Umbral 0.35 toward (124,58,237) darkened 0.85, Neutral = base), labelled as swaps. Build Vite 1m 8s, tsc 1 pre-existing battle-math.test.ts error only. Lane gap after Pass 8: 43/46 = 93% (playtest 0/3 remains; Razorgater down-frame shadow is a disclosed sprite-lane cleanup caveat). Pages rebuild + live playtest delegated to a subagent after merge (fresh worktree pages-rebuild-pass8, must contain PR #230). Merged, NOT live until Pages rebuild.
- SPROUTLE SHADOWFIX DERIVATIVES APPROVED (Mars 18:29 CDT: "that's good that's perfect"): hand pass 36/36 on fixed cells + 0 overlays re-measured, as presented. Teal stagger/wobble fists as disclosed are accepted as shown; no change ordered.

## FOR THE MAIN AGENT (new since 18:21, Sprite Art lane — present with actual files, not description alone)
- Batch B 15/15 = 100% APPROVED: Stormtalon + Finblade front rebuilds are canonical; show files under sprite-art/animation/expanded-scope/stormtalon-finblade-front-rebuild-20261026/.
- Walk gap fill 61/61 = 100%, staged: sprite-art/animation/expanded-scope/walk-gap-fill-20261026/ (113 files) — ship + lock only after Mars confirms.
- Two-backs pick A for both: Strikechamp cell 4, Shellguard cell 1; pick sheets under sprite-art/animation/expanded-scope/trueback-20261026/.
- New Mars order: front-view direction sweep — all unswitched front-view attack sets to LEFT travel; passed to VFX origin worker (dir live, no output yet).
- Main head at close: 615c59aa7137e46adff9f03b9235ff3adb0bedc6 (PR #230, merged during this run; bb21e8fb at first check).

### 11. ADDENDUM 4 — 18:29 CDT, during close
- WALK FROM BOTH SOURCES DECIDED (Mars, supersedes sheet-only gate usage): game walks from sheet cells AND frames-dir sheets — both used, frames-dir sheets not shelved. Sheet cells = standing/side authority + fallback; corrected frames-dir sheets = walk-cycle source. Prerequisite: Dorowani + Gabu frames-dir corrections land first (Dorowani fix staged awaiting confirmation + down-gap removal running; Gabu fix running). Both-sources wiring worker ordered (staged manifest v2 + wiring diff + show sheet, NO PR, NO game change until Mars sees it).
