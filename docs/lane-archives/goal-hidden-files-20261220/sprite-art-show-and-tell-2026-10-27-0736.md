# Sprite Art show-and-tell run — 2026-10-27 ~07:36 CDT (checked ~07:40 CDT)
Previous check: sprite-art-show-and-tell-2026-10-27-0726.md (main b79529fcfa6ece033c86f4c544daed6620a211dd, PR #281).

## NEW since the 07:26 run — PR #284 MERGED, overworld walks 51/51 = 100% on main
- Live main verified via GitHub API (check script sprite-art-show-and-tell-2026-10-27-0736-check.py, JSON saved alongside this file).
- New main head: 7d5f20028044da9b3d23ef01a2cd05880f93382d, 2026-10-27T12:36:53Z (07:36:53 CDT).
- PR #284 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/284 — "Overworld walk manifests: remaining 36/51 + dangling right stands", 243 files, +4,831 / −0, merge SHA 7d5f20028044da9b3d23ef01a2cd05880f93382d, merged 12:36:54Z.
- Per the MEMORY.md entry recorded ~07:38 CDT (outside this run): remaining 36 manifests built in PR #278's exact pattern (Gen-4-style 4 dirs × [stand, step1, stand, step2]) + 207 walk PNGs regenerated from current main cells (179 byte-identical to staging; 28 regenerated because their source stand changed: aerobeak 6, ashemit 7, chromejaww 3, mythar 6, tyrage 6). Bonus fix in the same PR: 3 dangling right-stand refs on the confirmed 15 (krakenox, punchkid, reaperdile) completed with 3 PNGs, 0 deletions. Post-merge: 51/51 manifests, 41 walk/ dirs as expected (kittember + inklet correctly none). Side-gap creatures 13/36 reuse front stand with side_gap flagged, no PNG, no mirrored back invented.
- Caveat, kept from that entry: merged ≠ live until Pages rebuild + playtest. Do NOT claim playable from this merge alone.
- New open PR since 07:26: #285 "Remove PRESS ANY KEY text from main title screens" (UI lane, Mars 2026-10-27 order — not a sprite-art merge). Open PRs #279 (World Phase B) and #282 (CI + test budgets) still open, unchanged.

## NEW since the 07:26 run — 2D sheets cleanup, use-these new edits landed (local only, no PR)
- Dir: ~/workspace/mochiichao-work/sprites-bake/sheets-2d-20261027-0731-use-these-new-edit/ — 52 files total: 46 PNGs (Dorowani 23 + Gabu 23: 17 cells + 6 strips each) + 2 manifests + 4 counts JSONs. Files landed 07:32–07:38 CDT; no cleanup process running at 07:39 check, so the batch is treated as landed, not in-flight.
- This is the Mars 07:26 order: cut ALL little white spots between legs + shadows underneath in all 34 cells, save as newest use-these new-edit versions, old versions marked DO NOT USE (not deleted).
- Counts (CLEANING-COUNTS-20261027-0731-use-these-new-edit.json): 34 cells, white_removed 92, grey_removed 812, artifact_removed 676, leftover_removed 0.
- Honest residual, NOT 100% white-free: white_after is still 1 px in dorowani_hit_front_00 and 3 px in gabu_hit_front_00 — 2/34 cells, 4 px total. Everything else reads white_after 0 in that counts file. Pass 5/6/7/8 counts files also present (pass totals: pass5 vertical 393 / horizontal 142, pass6 fringe 292, pass7 112, pass8 427 — these are intermediate pass counts, not a second total).
- Manifests label the set plainly as 2D-sourced, NOT 3D: dorowani_2d_sheets_manifest-use-these-new-edit.json and gabu_2d_sheets_manifest-use-these-new-edit.json, kind "locked_2d_front_sheets_v1_cleaned_use-these-new-edit", source_label "2D-SOURCED CLEANED USE-THESE NEW EDIT — white leg-gap spots and grey ground shadows removed alpha-only from the 20261027 2D set. NOT 3D renders." Built only from locked 2D front-facing sheets, no newly drawn anatomy, no invented poses, no mirrored backs, no new colours (per manifest).
- No PR, no work-clone git state touched by this batch, no src/assets/ change reported by this check. The cleaned cells are the show-first candidates for Mars's eye-check — they are NOT yet presented as shipped on main.

## NEW since the 07:26 run — Gabu disposal-fixed GIFs on disk (already verdict'd by Mars, not re-presented as new)
- Dir: ~/workspace/mochiichao-work/sprites-bake/gabu-motion-gifs-fixed-20261027/ — 8 GIFs + MANIFEST-20261027.json + build/verify scripts, all timestamped 07:26–07:27 CDT, so they landed at/just after the 07:26 run and were not in that run's report.
- 8 GIFs, all disposal [2,2,…] per manifest: gabu_idle.gif (4 frames), gabu_walk-front.gif (4), gabu_walk-side.gif (4), gabu_ready.gif (3), gabu_attack.gif (5), gabu_attack-side.gif (3, 512px), gabu_hit.gif (4), gabu_faint.gif (4). Same source renders, same order, same 200 ms timing as the original set; no render/rig/face-mapping change.
- Mars verdict already recorded 07:32 CDT (MEMORY.md, outside this run): disposal-fixed GIFs "really good" and improved overall, EXCEPT hand-moving poses still show fingers stretching / fingers staying behind while hands move — that stretch is IN the baked source frames (0 ghost pixels verified), a real hand/finger skin-weight issue, not compositing. So: do NOT re-send these 8 GIFs as new art awaiting a verdict; the open follow-up is the hand/finger fix + re-send of the hand-moving GIFs only, rest confirmed good and untouched.

## IN FLIGHT / BLOCKER since the 07:26 run — Gabu hand/finger diagnosis
- Weight stats landed: ~/workspace/mochiichao-work/sprites-bake/gabu-weightfix-20261027/stats_pass1.json (07:33 CDT) + inspect_pass1.json (07:30 CDT), pass1 GLB, 1,599,257 verts. Hand groups: LeftHand 45,453 verts / mass 18,217.1; RightHand 41,025 / 18,705.5. Contamination noted in the stats file: head_on_arm 25,419; arm_on_torso 1,952; spinehips_on_arm 7,297; shell_adjacent_arm 0. This is diagnosis data, not a fix.
- Diagnosis attempt 1 FAILED: ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/diag_run.log (07:38 CDT) — Blender imported the pass1 GLB (92.40 s, VERTS=1599257) then died: "PURE LeftHand=0 RightHand=0" followed by ValueError zero-size array in expanded_bbox (diagnose_hands.py line 47). No diag JSON was produced by attempt 1.
- Diagnosis attempt 2 RUNNING at 07:39–07:40 check: Blender PID 25981, diag_run2.log shows glTF import finished in 39.01 s (VERTS=1599257, MESH_PARENT=GabuRig) and was still running at last check. Do NOT spawn another hand-diagnosis worker — one is already in flight; a third concurrent Blender risks the documented OOM pattern.
- No direct subagent children of this worker (subagent.list: active [], recent []).

## UNCHANGED since the 07:26 run
- Lane log/checkpoints unchanged: sprite-art-lane-log.md mtime 2026-10-27 01:49 CDT, CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT, CHECKPOINT-COORDINATOR.md 2026-10-26 03:37 CDT.
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27 files, sheets-rigged/gabu/renders/ 31 files, rigged/v2-proof/ 67 files. Rigged sheets-rigged labeling from the 07:26 run is NOT re-reported as new.
- Sheets-rigged Dorowani 34 cells / Gabu 35 cells from the 07:26 labeling report are a different set from the 34 cleaned 2D cells above — do not conflate them.

## Spawn decision — NONE this run
- No worker spawned: PR #284 already merged, the 2D cleanup already landed, the GIF fix already verdict'd, and the hand diagnosis already has a worker in flight. The 2+ consecutive no-progress spawn condition is not met (progress landed this run), and spawning for the hand fix or the 2D cleanup would duplicate in-flight / completed work.
- No PR opened, merged, or published by THIS run for the Sprite Art lane.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. PR #284 MERGED — overworld walks 51/51 = 100% on main (243 files, +4,831/−0, merge SHA 7d5f20028044da9b3d23ef01a2cd05880f93382d). Merged ≠ live until Pages rebuild + playtest — say that.
  2. 2D cleanup use-these new edits landed locally — 34 cells cleaned (white 92 px, grey shadow 812 px, artifacts 676 px removed), in ~/workspace/mochiichao-work/sprites-bake/sheets-2d-20261027-0731-use-these-new-edit/ (dorowani/ + gabu/, 46 PNGs + manifests). Show the cleaned cells; flag the 4 residual white px (dorowani hit 1 px, gabu hit 3 px). These are NOT on main yet.
  3. Gabu hand-diagnosis status — attempt 1 failed on zero pure-hand verts (log path above), attempt 2 running (PID 25981 at 07:39 check); hand-moving GIF re-send still owed, rest of the fixed GIFs already confirmed good by Mars at 07:32 — do not re-present all 8 GIFs as new.
- Do NOT re-report PR #284, the 2D cleanup batch, or the fixed GIF set as new on the next run — watermark is this file.
- Still owed, not new: #279 and #282 open; pass1-vs-2c re-bake decision; back view absent; NME-5/NME-6 pending; NME-7 through NME-10 staged for Mars; Dorowani hurt FIXED-variant packaging + player 30° ship (workers elsewhere, per 07:26 addendum); Gabu hand/finger fix + hand-moving GIF re-send.
- Not proven by this run: build + deploy + live playtest for PR #284 or for the cleaned 2D cells — do not claim playable from either alone.
