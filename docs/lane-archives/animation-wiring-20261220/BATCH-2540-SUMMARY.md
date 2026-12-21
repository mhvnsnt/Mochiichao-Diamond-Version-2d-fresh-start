# BATCH 2540 — GUARD — LAND SUMMARY (LANDED)

- Batch: 2540 GUARD
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~21:52-21:55 CST / 2026-11-21 03:52-03:55 UTC
- Rotation (7-cycle): ...2535 WALK -> 2536 IDLE -> 2537 RUN -> 2538 ATTACK-PUNCH -> 2539 DANCE -> 2540 GUARD
- Dispatch: 2540 GUARD (next owed slot after the 2539 DANCE landing; third of the 28 owed land runs 2540-2567 in this parent frame). Ordinal chain is parent-owned.

## Collapse event 53 ENDED via VM reboot #48 (clearance held, this run)

- This run arrived AFTER the clearance: gate probes 2540a/b FULL-OK ~21:52 CST — /tmp create+append rc=0 (tails verified, md5 `c7d05a6075c0e49ed7e90886b89582d5`), hidden_files create+append rc=0 (tails verified, md5 `4d51503705053c6c9a833df16ba21bc2`). No bulk write was needed this run (gate already met by the parent's 2150a probes + 5,500 B bulk write md5 `4d7369bf` rc=0 ~21:52 CST, and by this run's own probes). Boot still Nov 21 03:40:55 UTC (reboot #48) at gate time and at landing time — no new reboot, no collapse onset in this run. Disk 75% used, 38G avail — quota cleared by the reboot, not disk-full.
- /tmp check-only count 0 for this slot at gate time — reboot #48 destroyed the event-53 /tmp record for 2540 (/tmp/BATCH-2540-GUARD-CHECKONLY.md, 7,874 B, md5 `e33db532`, per the parent frame), as expected. This run is a FRESH re-run from sources, not a copy-back. The destroyed record's eye md5 (`572dbcce`) is used only as a cross-check reference below — and it matches the fresh eye-check exactly.

## Label confirmation (firsthand)

- BATCH-2539-SUMMARY.md states "Next owed batch: 2540 (per the 7-cycle, 2540 = GUARD; parent owns the dispatch)." Label GUARD confirmed from the landed file, not assumed.
- BATCH-2539-SUMMARY.md verified firsthand: present on home (size + md5 checked at read time; see the 2539 worker's final report for the landed size/md5 — this run did not re-hash it, it read the landed text to confirm the label chain).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2540*` — no such file on home; no BATCH-2540* in hidden_files either; home BATCH-*-SUMMARY.md count 2,403 before this write. Fresh slot; proceeded with the plain name BATCH-2540-SUMMARY.md (no distinct-filename issue for this slot). Re-checked immediately pre-write (~21:54 CST): still absent, boot still 03:40:55 UTC.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2540_guard_check_run.py (adapted by hand from the 2539 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2539-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2540_guard_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0). Still down/unpublished.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts (manifest byte-identical to the 2539 run, so its counts are the same): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0, missing staged on disk 0, missing preview on disk 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2540_guard_loader_check.mts. bun exit 0.
- guard => clip id `cmu-guard-13-17`, clip_name `13_17 (Boxing) TRIMMED guard hold`, frames `3176-3296 TRIM (preview 3236)`, bytes 3675245, verification `verified-direct-preview`, preview `previews/b2-guard-1317-3236.png`, license `CMU Graphics Lab Motion Capture Database, free for commercial use (NSF EIA-0196217 credit)`, staged_path `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, retarget_status `pending` (target WH-Canonical-22), notes "TRIM, NOT WHOLE FILE: low-motion window 3176-3296 (mean joint speed 0.10, hands ~2 units below head = face height), preview frame 3236 shows feet planted, fists up in front of face/chest, torso upright. The whole 13_17 file is a boxing sequence and must NOT be used as guard. Also the cape-jones guard source per SOURCES.md."
- pendingReason guard => null.
- Action vocabulary size: 83.
- Other guard clips in the manifest (family records): quat-guard-enter, clip_name `Punch_Enter`, frames `0-20`, bytes 2459987, preview `previews/b3-quat-Punch_Enter.png`, license CC0 1.0 (Quaternius Universal Animation Library, free standard set); ual2-guard-sword, clip_name `Sword_Block`, frames `0-29`, bytes 7914300, preview `previews/b4-ual2-Sword_Block.png`, license CC0 1.0 (Quaternius Universal Animation Library, free standard set).
- Staged files verified on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh exists, 3,675,245 B (matches the loader's reported bytes), md5 `808fb346d6bdf8bc2f29394283519d45`; staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423`; staging-ual2/public/motion/ual/UAL2_Standard.glb exists, 7,914,300 B, md5 `f45bace11b1268608fcaea194a17c1ba`.
- Family previews on disk (md5s recorded): previews/b2-guard-1317-3236.png 343,278 B md5 `572dbcce1e9e95ced921fd38a9800822`; previews/b3-quat-Punch_Enter.png 380,967 B md5 `6300c69db666290eca34df1d2aceaf60`; previews/b4-ual2-Sword_Block.png 390,012 B md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`.

## Eye-check (firsthand)

- previews/b2-guard-1317-3236.png (343,278 B, md5 `572dbcce`) viewed directly: a grey FK stick figure on a light-grey ground plane against a dark-grey background, feet planted in a staggered stance, both fists raised up in front of the face/chest, torso upright — a boxing guard hold. Unambiguously GUARD. Verdict: PASS. NOTE: this md5 matches the destroyed event-53 check-only record's eye md5 (`572dbcce`) exactly — the same eye file, re-verified fresh, not copied from the destroyed record.
- previews/b3-quat-Punch_Enter.png (380,967 B, md5 `6300c69d`) viewed directly: an orange mannequin, both fists up in front of the face, stepping forward into a guard — a guard entry, fists up. Verdict: PASS.
- previews/b4-ual2-Sword_Block.png (390,012 B, md5 `808c2ceb`) viewed directly: an orange mannequin in a wide defensive crouch, knees bent, arms out to the sides in a bracing block pose — a sword-block guard stance. Verdict: PASS.
- Not idle (fists up / defensive crouch, not neutral standing), not walk/run (standing in place, no stride, no forward lean), not attack-punch (no arm extended forward as a strike — both fists held up), not sit (standing), not a kick (no leg raised as a strike), not a transition (held guard poses).

## Landing verification (firsthand)

- This file landed as WH/BATCH-2540-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked after a short pause; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,404 after landing (was 2,403 before). Boot still Nov 21 03:40:55 UTC (reboot #48) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2540 GUARD summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream. Collapse event 53 clearance held through this run (gate FULL-OK, no new reboot).
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2541 (per the 7-cycle, 2541 = SIT; parent owns the dispatch). In this parent frame: landed slots 62/89 = 70%; owed land runs now 27 (2541-2567).

## Files produced this run

- WH/BATCH-2540-SUMMARY.md (this file — LANDED)
- HF/wh_batch2540_guard_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2540_guard_check_run.py
- HF/wh_batch2540_guard_loader_check.mts
- HF/parent-probe-2540.txt (gate probe, hidden_files create+append rc=0, md5 4d51503705053c6c9a833df16ba21bc2)
- /tmp/probe-2540.txt (gate probe, /tmp create+append rc=0, md5 c7d05a6075c0e49ed7e90886b89582d5)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (guard clips are CMU open motion, free for commercial use, and Quaternius CC0); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any destroyed /tmp check-only record; the event-53 /tmp records were destroyed by reboot #48.
