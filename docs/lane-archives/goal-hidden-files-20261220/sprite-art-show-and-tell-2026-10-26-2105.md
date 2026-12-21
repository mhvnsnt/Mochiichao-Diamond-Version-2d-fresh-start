# Sprite Art show-and-tell run — 2026-10-26 ~20:54–21:05 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-2050.md (recorded main a0562d58, open PRs 21 incl. #244 open, #245 not yet open).

Checks this run: authenticated GitHub API (gh-check.py + pulls/244/245 reads), lane log mtimes, CHECKPOINT-COORDINATOR.md mtime (03:37, unchanged), CHECKPOINT-V2-VERIFICATION.md mtime (03:32, unchanged), bake counts, blender processes (none), direct subagents (none), dorowani-hurtfix dir, player-fixed-bw2 report, opponent aim-fix/code-true counts, sprite-art lane-log tail (updated 20:56).

## NEW since 20:50 — Sprite Art lane

### 1. PR #244 MERGED -> NEW MAIN HEAD f62d8f0c
- "World wiring 2: battle-math just how Pokemon does it, across Gen1-5 (additions only)" — verified closed/merged via authenticated API, merge_commit_sha f62d8f0c6296ba350c0d13d93d10710e2905dc91 = current main head, merged_at 2026-10-27T01:48:10Z, 3 files, +293/-0.
- Note: this merge was also recorded by the autonomous-continue 20:59 run; it is new relative to this lane's 20:50 watermark (which still listed #244 open and main a0562d58). World-wiring, not sprite art itself; no Pages rebuild claimed (gh-pages still 5f8034b per the 20:59 autonomous check — not re-verified this run, so stated as carried, not fresh).

### 2. PR #245 OPENED (DRAFT, DO NOT MERGE) — Human battle backs
- "[DRAFT] Human battle backs confirmed 24/24 — art-only, DO NOT MERGE", head feature/human-battle-backs-20261026, created 2026-10-27T01:59:41Z, 28 files, +246/-0.
- This is the PR the 20:50 run noted as "worker spawned, no PR number yet" — it now exists. Draft status respected: not merged, not claimed as shipped. Open PR count back to 21 (was 21 at 20:50 with #244 open; now #244 closed, #245 opened).

### 3. DOROWANI HURT-FIX + NON-T-POSE CLEANUP LANDED (20:54–20:55 CDT, staged, NO PR, NO lock)
- Dir: sprite-art/animation/expanded-scope/dorowani-hurtfix-20261026/ — 51 files total.
- Both ordered hurt variants built: dorowani_hurt_fixed_lightblue-20261026.png (variant 1, tan -> light blue; manifest: tan region 478 px, 283 light + 195 dark replacement px) and dorowani_hurt_likeness-20261026.png (variant 2, newly built closer to likeness; manifest likeness_new_colours 0 — i.e. built from existing colours, not new ones). Plus tan-region marked proof.
- Cleanup applied to all four non-T-pose sets, as cleaned copies (original non-tpose dir untouched, mtime still 20:28): A_clean (8 frames + GIF), B_clean (5 + GIF), C_clean_fixed (4 + GIF, uses lightblue hurt), C_clean_likeness (4 + GIF, uses likeness hurt), D_clean (5 + GIF). Clean source cells: cell00 (13 shadow px stripped), cell10 (22 white + 51 shadow px), cell06s (51 white + 18 shadow px), down0/down1 (5 white px each). Manifest: dorowani-hurtfix-cleanup-manifest-20261026.json. Builder: BUILD-20261026.py.
- Eye-check this run (native 64px): both hurt variants read as Dorowani's hurt pose; the lightblue variant reads lighter-bodied than the likeness variant. Full-set GIF eye-check NOT done this run — stated, not claimed.
- NOT done / still owed: the ordered deletion of the OLD hurt frame from the staged set is NOT verified — the original dorowani-non-tpose-20261026/ dir is unchanged (mtime 20:28, 33 files), so the old frame still sits there; the cleaned sets simply don't use it. Mars verdict on the cleaned sets + which hurt variant (if either) still owed. Locked atlas hurt_00 untouched (per the order's scope).

### 4. PLAYER VFX CODE-TRUE (BW2 30-deg) SET — REPORT LANDED, SET CLOSED AS STAGED (20:54 CDT)
- Report: articulation-vfx-origin-fix-20261026/player-fixed-bw2-20261026/PLAYER-VFX-FIXED-BW2-REPORT-20261026.md (20:54). The cells/sheets/GIFs themselves date 20:40–20:47 (pre-20:50 run, uncounted then); the report landing is what closes the documentation this run.
- Confirmed numbers from the report: 204/204 = 100% rebuilt, 1,122 output cells (612 with VFX + 510 unchanged copies), impact VFX pixels 33,588, angle mean 29.9 deg, min 29.6, max 31.1, 0 verification failures, 0 non-palette pixels, 51 show-sheets + Dorowani proof = 52, 51 GIFs.
- Standing: ADDITIONAL set only — aimfix 45-deg set untouched, flat-right player/ untouched. NO PR, NO lock, NO wiring. Mars eye-check still owed on all sheets/GIFs, and Mars picks whether aimfix-45 or code-true-30 ships.

### 5. SPRITE-ART LANE LOG UPDATED (20:56 CDT)
- sprite-art/sprite-art-lane-log.md updated 20:56 with the player code-true entry (and tail entries through 20:09 order). The root mochiichao-work/sprite-art-lane-log.md is unchanged (19:48).

## UNCHANGED / STILL OWED
- Lane log (root) 19:48, CHECKPOINT-COORDINATOR.md 03:37, CHECKPOINT-V2-VERIFICATION.md 03:32 — unchanged.
- Bake renders: Dorowani 27, Gabu 24, v2-proof 67 — unchanged. No blender process running.
- Opponent aim-fix: 523 files, unchanged. Opponent code-true dir: 880 files, mtime 20:47–20:48 (predates the 20:50 run, so NOT new this run; its closing manifest/report still 19:45/19:46, close-out still owed). Opponent work is VFX-lane owned — not duplicated here.
- Opponent-direction close-out, Dorowani option 3 approval, Dorowani non-T-pose cleaned-set verdict + hurt-variant pick, player VFX ship pick (45 vs 30), #240 fix-then-merge, deploy + live playtest (LAST, not started).
- No worker spawned by this run. No direct subagent children. Nothing met the 2+-run-no-progress spawn rule in a spawnable form: hurtfix and player-fixed both progressed this run; opponent close-out has had only this one run with no change since its 20:47–20:48 files, and it belongs to the VFX lane.
- Owed list is NOT at 100%, so no next-plan draft triggered by this run.

## FOR THE MAIN AGENT (new since 20:50, Sprite Art lane — present with actual files, not description alone)
- Merged: PR #244 (world wiring 2 battle-math, merge f62d8f0c = new main head, 3 files, +293/-0).
- Opened (draft, do not merge): PR #245 (human battle backs confirmed 24/24, 28 files, +246/-0).
- Dorowani hurt-fix + cleanup staged: sprite-art/animation/expanded-scope/dorowani-hurtfix-20261026/ — both hurt variants (dorowani_hurt_fixed_lightblue-20261026.png, dorowani_hurt_likeness-20261026.png) + 5 cleaned sets with GIFs (A_clean, B_clean, C_clean_fixed, C_clean_likeness, D_clean) + manifest. Show-first: Mars verdict + hurt-variant pick owed; old hurt frame deletion NOT yet verified.
- Player VFX code-true set documentation closed: .../player-fixed-bw2-20261026/PLAYER-VFX-FIXED-BW2-REPORT-20261026.md (204/204, 30-deg, 1,122 cells) — Mars picks 45 vs 30 before any ship step.
