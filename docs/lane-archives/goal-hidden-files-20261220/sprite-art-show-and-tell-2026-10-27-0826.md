# Sprite Art show-and-tell run — 2026-10-27 ~08:26 CDT
Previous check on disk: sprite-art-show-and-tell-2026-10-27-0746.md (main 7f1167025b06feb68616cd23c370b26b28721533, PR #285 merged, PR #286 open). No 0756–0816 show-and-tell files were found on disk, so this run compares against 0746.

## NEW since the 07:46 run — main head moved, PR #286 + #287 + #289 MERGED, PR #288 OPENED
- Live main verified via GitHub API (check script sprite-art-show-and-tell-2026-10-27-0826-check.py, JSON saved alongside this file).
- New main head: 60b5e62d475664d3cca8edc43b44641e742ae574, 2026-10-27T13:07:04Z (08:07 CDT).
- PR #289 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/289 — "Environment tiles step 3: OGA CC0 water/grass/sand", 6 files, +18 / −4, merge SHA 60b5e62d475664d3cca8edc43b44641e742ae574, merged 13:07:05Z. Environment-tiles lane, not sprite art.
- PR #286 MERGED (was OPEN at 07:46): https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/286 — "Human 432 art-ship: staged 16 characters to main (115 files + manifest, 0 deletions)", 116 files, +2,018 / −0, merge SHA 3640439b0d9820e2ebcd6f485de6517a98df1056, merged 13:03:39Z. Human-lane art is now ON main — do NOT report it as merely staged anymore.
- PR #287 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/287 — "World lane batch 1: boot M2 + select M3, Ringcade locked, Dorowani/Gabu stats", 3 files, +64 / −6, merge SHA 26b07913286bba7627ffcd17e1ba56a91abc04cb, merged 13:02:00Z.
- PR #288 OPENED (not merged): https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/288 — "Human 432 wiring: wire remaining 16 characters (128 steps) into humanSheets.ts", 1 file, +133 / −3, head merge SHA c86120612f609dcc59e6e25d2cb078ed73bef5dd. Wiring follow-up to #286, not yet on main.
- Still open, unchanged: #282 (CI + test budgets). Open PR count 21 (286 closed, 288 opened).
- Merged ≠ live until Pages rebuild + playtest — do NOT claim playable from any of these alone.

## NEW since the 07:46 run — Gabu hand fix attempt 2 VERIFY PASSED, but no fixed GLB and no re-baked frames (blocker: disk full)
- Fix attempt 2, ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/fix_run2.log (07:56 CDT): VERIFY region verts=82738 bad_sums=0 max_influences=3 — the attempt-1 failure (bad_sums=10,209) is fixed. Same counts as attempt 1 otherwise: decontaminated 10,209 verts, rescued 529 weightless verts, distal boosted 49,859 verts, removed Head mass 2,695.4 + Neck mass 729.5, hand weights added (LeftHand 1.0 on 236 verts, RightHand 1.0 on 293 + 0.9 on 38).
- BUT the export did not finish: fix_run2.log ends at "Primitives created: 1" (12:56 UTC) with no export-finished line, and NO new GLB exists in gabu-handfix-20261027/. The fix is preserved only as a diff: gabu-v2-fixed-pass1-handfix.diff.npz (168,871 B, 08:06 CDT), patch_report.json: 64,579 changed verts, in_glb ../rigged/gabu/v2-fixed/gabu-v2-fixed-pass1.glb. Half-done, not applied/baked.
- In-memory re-bake started 08:10 CDT (bake_fixed.py, renders-fixed/): bake_run.log shows glTF import finished 13:14:49Z (08:14 CDT) and then NOTHING — renders-fixed/ is EMPTY, no Blender process is running at this 08:26 check, log frozen 08:17 CDT. No re-baked frames, no fixed GIFs. Hand-moving GIF re-send still owed.
- Disk blocker, measured this run: `df ~` = 100% used, 58 MB free. This matches the 08:09 CDT disk-pressure order and the 08:15/08:30 MEMORY.md notes (other ship workers erroring "No space left on device"; Gabu rig worker ended 08:30 CDT with no final result; re-dispatch HELD pending disk cleanup). Do NOT re-run the bake or a GLB export into a full disk — that is the held condition, not a new retry.

## UNCHANGED since the 07:46 run
- Lane log/checkpoints unchanged: sprite-art-lane-log.md mtime 2026-10-27 01:49 CDT, CHECKPOINT-V2-VERIFICATION.md 01:19 CDT, CHECKPOINT-COORDINATOR.md 2026-10-26 03:37 CDT.
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27 files, sheets-rigged/gabu/renders/ 31 files, rigged/v2-proof/ 67 files.
- No direct subagent children of this worker (subagent.list: active [], recent []).
- 2D cleanup: no new cells counted this run; superseded set and new-edit set unchanged since 07:46 (not re-counted in detail because the disk-full blocker is the new item).

## Spawn decision — NONE this run
- No worker spawned. The Gabu hand-fix item DID progress this interval (attempt-2 verify pass + diff preserved + re-bake started), so the body's "no worker + no progress for 2+ consecutive runs" condition is NOT met. A new spawn would also hit the same held condition: disk 100% full, and the recorded 08:30 CDT note already holds re-dispatch pending disk cleanup. Spawning a Blender/GLB job now would repeat the failure, not fix it.
- No PR opened, merged, or published by THIS run for the Sprite Art lane.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. PR #286 MERGED (Human 432 art-ship, 116 files, +2,018/−0, merge SHA 3640439b0d9820e2ebcd6f485de6517a98df1056) + PR #287 MERGED (World batch 1, 3 files, +64/−6, merge SHA 26b07913286bba7627ffcd17e1ba56a91abc04cb) + PR #289 MERGED (Environment tiles step 3, 6 files, +18/−4, merge SHA 60b5e62d475664d3cca8edc43b44641e742ae574) — new main head 60b5e62d475664d3cca8edc43b44641e742ae574. Merged ≠ live until Pages rebuild + playtest.
  2. PR #288 OPENED, not merged — Human 432 wiring follow-up to #286, 1 file, +133/−3. Do NOT present as shipped.
  3. Gabu hand fix: attempt 2 VERIFY PASSED (bad_sums 0, diff preserved: gabu-v2-fixed-pass1-handfix.diff.npz, 64,579 verts changed) BUT no fixed GLB exported and re-bake produced 0 frames (renders-fixed/ empty, job gone by 08:26, disk 100% full, 58 MB free). Show fix_run2.log tail + patch_report.json + bake_run.log + df result. Hand-moving GIF re-send still owed; re-dispatch held pending disk cleanup — do not present the fix as done.
- Do NOT re-report PR #279, PR #285, the 2D cleanup cells, or the fixed GIF set as new — watermark is this file.
- Still owed, not new: #282 open; #288 open; pass1-vs-2c re-bake decision; back view absent; Dorowani hurt FIXED-variant packaging + player 30° ship (workers elsewhere, gated on disk); Gabu hand/finger fix application + bake + hand-moving GIF re-send (held on disk cleanup).
- Not proven by this run: build + deploy + live playtest for PR #286, #287, or #289 — do not claim playable from any of them alone.
