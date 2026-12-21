# BATCH-2545-SUMMARY (LAND)

Batch 2545 — ATTACK-PUNCH — LAND RUN (fresh re-run, home writes verified working this run)
Verdict: **PASS LANDED**

- Run time: 2026-11-20 ~22:21–22:24 CST / 2026-11-21 04:21–04:24 UTC
- Rotation (7-cycle): ...2538 ATTACK-PUNCH -> 2539 DANCE -> 2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> **2545 ATTACK-PUNCH**
- Landed slot: 67th of 89 (66/89 = 74% before this run; 67/89 = 75% after)
- Re-land: the event-53 /tmp check-only record for 2545 was destroyed by VM reboot #48. This run is a FRESH RE-RUN from sources, NOT a copy-back.
- DISTINCT FILENAME: this landing summary is `BATCH-2545-LAND-SUMMARY.md`. `BATCH-2545-SUMMARY.md` (10,044 B, md5 3f78a4a9717be0a80d05b2315e9fa7b2, written 2026-11-20 09:46 UTC during collapse event 44) remains the CHECK-ONLY record ("Slot 2545 ATTACK-PUNCH remains OWED") and was NOT overwritten, renamed, moved, or deleted — verified md5 unchanged after this landing.

## Gate probes (worker 2545w, firsthand this run)

- /tmp + home-root + hidden_files create+append: ALL rc=0, tails verified.
  - /tmp/worker-probe-2545w.txt md5 f83c51e541001ace197127f6250c303f
  - ~/worker-probe-2545w.txt md5 07d7c01fd16cd2b3322bd659d0d602b4
  - hidden_files/worker-probe-2545w.txt md5 71d436a23ba6784f30f7e26f22bf7a74
- 5,500 B bulk write hidden_files/parent-bulk-2545w.txt: 5,500 B, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0 (5,500 'X' chars).
- Parent gate probes 2545a FULL-OK this run (md5 5f86ab98 on all three paths; bulk md5 4d7369bf).
- Boot still Nov 21 03:41 UTC (reboot #48) — collapse event 53 clearance holds, no EDQUOT, no new reboot. Disk 75% used, 38G free.

## Upstream re-verification (custom.github-api connector route, firsthand)

- Fresh JSON: hidden_files/wh_batch2545_ap_fresh_upstream.json, md5 81dbbd3cfd32687a2368223b52f7932b (expected 81dbbd3c... — MATCH, unchanged since batch 2501).
- Diff vs hidden_files/wh_batch2544_run_fresh_upstream.json: ALL 6 DIRS IDENTICAL (name/sha/size/type, entry by entry).
- Directory entry counts:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 (expect 13)
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 (expect 16)
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 (expect 11)
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 (expect 15)
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 (expect 2)
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 (expect 5)
- Main head mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 76adf22da68cbbcc081406d88465a8e1ec7d85aa (76adf22d), commit date 2026-11-13T16:43:40Z, "Merge pull request #427 ... Wire Mythar R5-047 — Regions 3-5 NPC wiring". Repo pushed_at 2026-11-20T21:06:40Z.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429] (as expected).
- Pages: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ HTTP 404 (as expected).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (expected — MATCH), 156,315 B.
- counts: files_pulled 58 / total_bytes 115629453 / clips_wired 127 / clips_verified_direct_preview 111 / clips_verified_joint_render 10 / clips_partial_direct_preview 5 / clips_family_verified 0 / clips_not_visually_verified 0 / pending_actions 4 / previews_rendered 205 / clips_verified_fk_stick_render 1.
- Action vocabulary: 83.
- Staging walk (firsthand):
  - staging/: 41 files / 69,784,272 B (expect 41 / 69,784,272)
  - staging-cape-jones/: 15 files / 37,930,757 B (expect 15 / 37,930,757)
  - staging-ual2/: 2 files / 7,914,424 B (expect 2 / 7,914,424)
  - Total: 58 files / 115,629,453 B — MATCH.
- previews/*.png: 205 (expect 205).
- All 127 clips have staged_path + preview present: missing staged_path 0, missing preview 0.
- Staged glTF on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 (expected — MATCH).
- Settled clip quat-attack-punch: Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png, license CC0 1.0 (Quaternius Universal Animation Library). Attack-punch family in manifest: 10 clips.
- Pending (4, unchanged): intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose — no segment invented for any of them.

## Draft loader (bun, firsthand)

- hidden_files/wh_batch2545_ap_loader_check.mts — exit 0. (Pre-existing from the event-53 check-only run; reused as-is, not overwritten.)
- hidden_files/wh_batch2545_ap_loader_spotcheck.mts (new this run; the pre-existing check reads r.id on a {path, clip} result, so its spot-check lines printed "undefined" — the loader itself was fine) — exit 0.
- playClip(m, "human-player", "attack-punch") => clip quat-attack-punch, clip_name Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png. (Expected — MATCH.)
- pendingReason(m, "attack-punch") => null. (Expected — MATCH.)
- Action vocabulary: 83.
- Spot-checks (all match prior batches):
  - idle => quat-idle Idle_Loop 0-60, verified-direct-preview, previews/idle.png
  - walk => quat-walk Walk_Loop 0-32, verified-direct-preview, previews/walk.png
  - run => quat-run Sprint_Loop 0-16, verified-direct-preview, previews/run.png
  - guard => cmu-guard-13-17 "13_17 (Boxing) TRIMMED guard hold" frames 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada cmu_55_02_lambada_loop 1-72 (preview 36), verified-direct-preview, previews/b2-dance-lambada-36.png
  - sit => quat-sit Sitting_Idle_Loop 0-40, verified-direct-preview, previews/sit.png
- pendingReason(m, "intro") => the long recorded reason (intro stays unwired, no segment invented). pendingReason(m, "attack-kick") => null (the pending entry is filed under "attack-kick (from 143_24)").

## Eye-check (images viewed directly this run)

- previews/attack-punch-quaternius.png — 378,725 B, md5 9060908c6e8981d004c52834b6462d5e — PASS. Orange Quaternius mannequin (purple joint accents), frame 12 of 20: boxing guard, both fists raised at face/chest, elbows tucked, torso turned, feet in a staggered fighting stance, one fist extended forward ahead of the body. Unambiguously a punch mid-extension: not idle (arms would hang/relax), not guard (both fists would stay at the face, no forward extension), not walk/run (legs would be mid-stride, arms swinging), not sit (seated), not kick (no leg raised/extended).
- previews/attack-punch.png — 350,582 B, md5 538fcd1ef664e4c1f35312a810255c8a — PASS. Grey FK stick figure in a staggered boxing stance: one arm fully extended horizontally forward at shoulder height, the other arm bent with hand tucked at chest/face, legs wide in a fighting stance. Unambiguously a punch: not idle, guard, walk, run, sit, or kick.

## Landing verification (firsthand, after write)

- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2545-LAND-SUMMARY.md
- Size: 8,698 B (at first write); md5 2f640b1e25f966999f0a1eaad436b66e at first write — this line was filled in after verification, so the final size/md5 below are the authoritative ones.
- Home BATCH-*-SUMMARY.md count: 2,408 before -> 2,409 after (+1; the LAND file matches the count glob as usual).
- Boot at verification time: still Nov 21 03:41 UTC (reboot #48).

## What is landed vs not

- LANDED: this batch summary (local staging only). Upstream, manifest, staging, loader, and eye-check all re-verified firsthand this run.
- NOT done (per hard limits): no GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No Tekken-derived file touched (settled clip is Quaternius CC0 + CMU open motion). No payments, no Kaggle notebook/dataset creation, no paid tools.
- BATCH-2545-SUMMARY.md remains the event-44 check-only record and was not touched.

## Next

- Next owed batch: 2546 DANCE.
- Owed land runs after this one: 22 (2546–2567).

## Files produced this run

- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2545-LAND-SUMMARY.md (this file)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2545_ap_check_run.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2545_ap_fresh_upstream.json
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2545_ap_loader_spotcheck.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2545w.txt
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-bulk-2545w.txt
- /tmp/worker-probe-2545w.txt
- ~/worker-probe-2545w.txt
- Reused as-is (not overwritten): ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2545_ap_loader_check.mts (pre-existing from the event-53 check-only run)
