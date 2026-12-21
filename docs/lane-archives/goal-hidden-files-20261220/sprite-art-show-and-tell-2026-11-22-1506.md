# Sprite Art show-and-tell — 2026-11-22 15:06 CST

Run: sprite-art-show-and-tell 15:06 CST (scheduled 15:06:32 CST). Last run 13:46 CST.

## NEW PROGRESS since last run — TWO batches landed

### 2598 SIT LANDED ~13:50 CST
- Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2598-SIT-LAND-SUMMARY.md, 14,856 B, md5 90e0910ee75836707ce456e149bf0382 (verified firsthand: size + md5).
- Home BATCH count 2,461 → 2,462.
- Loader: sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview.
- SIT family eye-check 8/8 PASS; all preview md5s/sizes match 2592 exactly.
- Lead preview viewed firsthand this run: ~/workspace/mochiichao-work/western-heart-anims/previews/sit.png, md5 e2b5b39e — orange mannequin seated, knees bent, hands on knees. PASS.
- Lane message sent to Sprite Art chat (submission 75c1af41) with the lead preview path.

### 2599 WALK LANDED ~15:04–15:07 CST
- Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2599-WALK-LAND-SUMMARY.md, 15,039 B, md5 9d75c5ad4c12996410257a044c8bba8c (verified firsthand: size + md5; mtime 21:04:37 UTC).
- Home BATCH count 2,462 → 2,463.
- Loader (bun exit 0): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview; pendingReason null; all 10 spot-checks match 2593/2598.
- WALK family eye-check 7/7 PASS; all preview md5s/sizes match 2593 exactly.
- Lead preview viewed firsthand this run: ~/workspace/mochiichao-work/western-heart-anims/previews/walk.png, md5 2cadfb9a — orange mannequin mid-stride, one leg forward / one back, arms swinging. PASS.
- Lane message sent to Sprite Art chat (submission eb8fa2c6) with the lead preview path.
- Note: the 2599 check-only run (~19:57 UTC) completed fetch/probes but never landed a summary; whether it was interrupted by the 21:01 UTC reboot is not knowable from files. The land run re-verified everything fresh.

## Repo / upstream (live GitHub API, script sprite_art_check_1506.py)
- Main head UNCHANGED: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (PR #430, 2026-11-22T15:53:40Z). No new merge.
- Open PRs: 14 unchanged — [47,48,49,51,52,53,54,55,56,57,58,312,428,429]. #428 + #429 still pending Mars.
- Western-heart head moved 985cd6ed → b2a52a70 (PR #1844, outside the 6 candidate dirs); upstream candidate dirs byte-identical, md5 624099ff.
- Manifest a0ae2efd unchanged; staging 58 files / 115,629,453 B; 127 clips, 205 previews.

## Bake / lane files (unchanged)
- Bake counts identical: 534 PNG / 375 JSON / 206 rigged PNG; Dorowani sheets-rigged 27/27, Gabu 31/31; v2-proof 67 files; webp 250 sprite-art.
- No files modified in sprite-art or sprites-bake since the 13:46 run. Lane log mtime 2026-11-17 22:48 UTC; CHECKPOINT-V2-VERIFICATION.md 2026-10-27; CHECKPOINT-COORDINATOR.md 2026-10-26 — all unchanged.
- No Blender/bake processes running. No active workers (2599 land worker 06f10a80 done).

## Environment
- VM reboot #64 at 15:01:02 CST (btime 1795381262, was 1795374045 / #63) — event-64 collapse cleared; /tmp wiped by the reboot.
- Gate probes sa1506a/b FULL-OK firsthand (creates + appends rc=0, tails verified) + 5,500 B bulk md5 23350b3e. Disk 76% / 37G free. No EDQUOT.
- Pages still HTTP 404 (standing blocker; live-browser confirmed 14:19 CST by another lane run; not re-checked this run). Netlify still paused per 09:09 CST check.

## Frame discrepancy (recorded, not resolved)
- Parent MEMORY frame owes 2566 AP / next dispatch 2571 AP-label land run; firsthand chain continues 2599 WALK → 2600 RUN next. Stays with the parent.

## Next
- 2600 RUN next in settled rotation. No dispatch from this run (show-and-tell only; parent dispatches).
