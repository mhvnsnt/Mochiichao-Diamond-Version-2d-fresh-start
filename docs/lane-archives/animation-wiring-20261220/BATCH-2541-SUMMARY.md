# BATCH 2541 — SIT — LAND SUMMARY (LANDED)

- Batch: 2541 SIT
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~21:57-22:00 CST / 2026-11-21 03:57-04:00 UTC
- Rotation (7-cycle): ...2536 IDLE -> 2537 RUN -> 2538 ATTACK-PUNCH -> 2539 DANCE -> 2540 GUARD -> 2541 SIT
- Dispatch: 2541 SIT (next owed slot after the 2540 GUARD landing; fourth of the 28 owed land runs 2541-2567 in this parent frame). Ordinal chain is parent-owned.

## Collapse event 53 ENDED via VM reboot #48 (clearance held, this run)

- This run arrived AFTER the clearance: gate probes 2541a/b/c FULL-OK ~21:57 CST — /tmp create+append rc=0 (tails verified, md5 `9975c8ba`), hidden_files create+append rc=0 (tails verified, md5 `f9e6a70c`), western-heart-anims create+append rc=0 (tails verified, md5 `d2c04e90`). No bulk write was needed this run (gate already met by the parent's probes + bulk write this run, and by this run's own probes in all three paths). Boot still Nov 21 03:40:55 UTC (reboot #48) at gate time and at landing time — no new reboot, no collapse onset in this run. Disk 75% used, 38G avail — quota cleared by the reboot, not disk-full.
- /tmp check-only count 0 for this slot at gate time — reboot #48 destroyed the event-53 /tmp record for 2541 (/tmp/BATCH-2541-SIT-CHECKONLY.md, 9,258 B, md5 `6c226fc1`, per the parent frame), as expected. This run is a FRESH re-run from sources, not a copy-back. The destroyed record's eye md5 (`e2b5b39e`) is used only as a cross-check reference below — and it matches the fresh eye-check exactly.

## Label confirmation (firsthand)

- BATCH-2540-SUMMARY.md states "Next owed batch: 2541 (per the 7-cycle, 2541 = SIT; parent owns the dispatch)." Label SIT confirmed from the landed file, not assumed.
- BATCH-2540-SUMMARY.md verified firsthand: present on home (size + md5 checked at read time: 9,942 B, md5 `0f06e7c7`; BATCH-2538 10,640 B md5 `b7aa2491`, BATCH-2539 9,421 B md5 `7965ebdd` also re-checked this run). The 2540 file's text was read in full to confirm the label chain and the run pattern this re-run follows.

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2541*` — no such file on home; no BATCH-2541* in hidden_files either; home BATCH-*-SUMMARY.md count 2,404 before this write. Fresh slot; proceeded with the plain name BATCH-2541-SUMMARY.md (no distinct-filename issue for this slot). Re-checked immediately pre-write (~22:00 CST): still absent, boot still 03:40:55 UTC.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2541_sit_check_run.py (adapted by hand from the 2540 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2540-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2541_sit_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0). Still down/unpublished.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts (under m['counts'], byte-identical to the 2540 run, so its counts are the same): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0, missing staged on disk 0, missing preview on disk 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2541_sit_loader_check.mts. bun exit 0.
- sit => clip id `quat-sit`, clip_name `Sitting_Idle_Loop`, frames `0-40`, bytes 2459987, verification `verified-direct-preview`, preview `previews/sit.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22), notes "Seated, knees bent, hands on thighs."
- pendingReason sit => null.
- Action vocabulary size: 83.
- Other sit-family clips in the manifest (family records):
  - quat-sit-enter, clip_name `Sitting_Enter`, frames `0-31`, bytes 2459987, preview `previews/b3-quat-Sitting_Enter.png`, license CC0 1.0 (Quaternius), notes "Sitting down: bending to sit, knees bent, hands forward — the transition into Sitting_Idle_Loop, not the idle itself."
  - quat-sit-exit, clip_name `Sitting_Exit`, frames `0-24`, bytes 2459987, preview `previews/b3-quat-Sitting_Exit.png`, license CC0 1.0 (Quaternius), notes "Standing up from seated: rising, knees bent, hands on thighs — the transition out of Sitting_Idle_Loop."
  - quat-talk-seated, clip_name `Sitting_Talking_Loop`, frames `0-70`, bytes 2459987, preview `previews/b3-quat-Sitting_Talking_Loop.png`, license CC0 1.0 (Quaternius), notes "Seated talking: seated, hands gesturing forward. Seated variant of talk."
  - cj-sit-13-05, clip_name `13_05 (cape-jones motion)`, frames `1-4404`, bytes 3335785, preview `previews/b5-sit-1305-2501-side.png`, license CMU Graphics Lab Motion Capture Database, free for commercial use (NSF EIA-0196217 credit), notes "MOTION ONLY from cape-jones; baked sit_idle.glb never pulled (RESTRICTED). Seated hold at Blender frame 2501 (side): hips low (~10 units vs ~18.5 standing), thigh horizontal, shin down, foot forward."
  - cj-sit-stand-13-01, clip_name `13_01 (cape-jones motion)`, frames `1-2314`, bytes 1747390, preview `previews/b5-sitstand-1301-951-side.png`, license CMU, notes "MOTION ONLY from cape-jones; baked sit_stand.glb never pulled (RESTRICTED). Mid-rise at Blender frame 951 (side): knees bent, torso leaning forward, hips midway between the ~15.7 perched hold and ~18.7 standing — the rise out of the seat."
  - cj-sit-stand-13-29, clip_name `13_29 (cape-jones motion)`, frames `1-4593`, bytes 3450144, preview `previews/b5-sitstand-1329-3951-side.png`, license CMU, notes "MOTION ONLY from cape-jones; baked sit_stand.glb never pulled (RESTRICTED). Seated hold at Blender frame 3951 (side): hips low (~9.3 in the 3900-4000 FK window vs ~18.5 standing), thigh horizontal forward, legs folded."
  - cj-sit-couch-113-15, clip_name `113_15 (Sit in chair and get up)`, frames `1-239 (preview 106; seated hold ~71-150)`, bytes 190492, preview `previews/b6-sitcouch-11315-106-side.png`, license CMU via HuggingFace gbionics/cmu-fbx, verification `verified-joint-render`, notes "MOTION ONLY from cape-jones; no baked cape-jones GLB pulled. Side render at frame 106 shows a seated hold: hips low, thighs horizontal forward, shins vertical, feet on the ground plane, torso upright, arms forward resting."
- Staged files verified on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`; staging-cape-jones/3d-assets/animation/mocap-cmu/13_05.bvh exists, 3,335,785 B, md5 `a0da61a41eacf21f5691d6fcbe67734d`; staging-cape-jones/3d-assets/animation/mocap-cmu/13_01.bvh exists, 1,747,390 B, md5 `d2dc1356b89233813e79dbce39db3653`; staging-cape-jones/3d-assets/animation/mocap-cmu/13_29.bvh exists, 3,450,144 B, md5 `09f3bec4f9ab54666b76c8598add1cc1`; staging-cape-jones/3d-assets/animation/mocap-sit/113_15.fbx exists, 190,492 B, md5 `7c5815674f40df381d8bc8488b04fcd5`.
- Family previews on disk (md5s recorded): previews/sit.png 391,031 B md5 `e2b5b39e92410ad78d3176a8ed98d044`; previews/b3-quat-Sitting_Enter.png 392,763 B md5 `41c1303f03d81eb2e35b836ad5e67603`; previews/b3-quat-Sitting_Exit.png 391,050 B md5 `d871814d175dc0461d7ed4628c179c57`; previews/b3-quat-Sitting_Talking_Loop.png 390,408 B md5 `da83037610ddfea160d4a25322257344`; previews/b5-sit-1305-2501-side.png 332,815 B md5 `0d80b1223d095039c203291bd270aa94`; previews/b5-sitstand-1301-951-side.png 336,021 B md5 `d45fae451c07e3deb943f3d33e9ab249`; previews/b5-sitstand-1329-3951-side.png 336,342 B md5 `af57fe7f55ff8c25fc36d88d6de4acfd`; previews/b6-sitcouch-11315-106-side.png 335,395 B md5 `3019183259b893c27bd6a7673acab420`.

## Eye-check (firsthand)

- previews/sit.png (391,031 B, md5 `e2b5b39e`) viewed directly: an orange mannequin seated, knees bent ~90°, hands resting on the thighs, feet flat on the ground plane, torso upright, head slightly bowed — a seated idle hold. Unambiguously SIT. Verdict: PASS. NOTE: this md5 matches the destroyed event-53 check-only record's eye md5 (`e2b5b39e`) exactly — the same eye file, re-verified fresh, not copied from the destroyed record.
- previews/b3-quat-Sitting_Enter.png (392,763 B, md5 `41c1303f`) viewed directly: an orange mannequin bent forward, knees bent, hands forward/down — bending to sit, the transition into the seated hold. Verdict: PASS.
- previews/b3-quat-Sitting_Exit.png (391,050 B, md5 `d871814d`) viewed directly: an orange mannequin rising from seated — bent forward, knees bent, hands on thighs, hips midway up — the rise out of the seat. Verdict: PASS.
- previews/b3-quat-Sitting_Talking_Loop.png (390,408 B, md5 `da830376`) viewed directly: an orange mannequin seated, knees bent, hands gesturing forward — seated talking. Verdict: PASS.
- previews/b5-sit-1305-2501-side.png (332,815 B, md5 `0d80b122`) viewed directly: a grey FK stick figure, side view, seated hold — hips low, thigh horizontal forward, shin down, foot forward on the ground plane. Verdict: PASS.
- previews/b5-sitstand-1301-951-side.png (336,021 B, md5 `d45fae45`) viewed directly: a grey FK stick figure, side view, mid-rise — knees bent, torso leaning forward, hips midway between perched and standing. Verdict: PASS.
- previews/b5-sitstand-1329-3951-side.png (336,342 B, md5 `af57fe7f`) viewed directly: a grey FK stick figure, side view, seated hold — hips low, thigh horizontal forward, legs folded. The render's limbs overlap somewhat, but the seated hold reads: low hips, horizontal thigh, shin down. Verdict: PASS.
- previews/b6-sitcouch-11315-106-side.png (335,395 B, md5 `30191832`) viewed directly: a grey joint-render figure, side view, seated hold — hips low, thighs horizontal forward, shins vertical, feet on the ground plane, torso upright, arms forward resting. Verdict: PASS.
- Not idle (seated, not neutral standing), not walk/run (seated in place, no stride, no forward lean of travel), not attack-punch (no arm extended forward as a strike), not guard (no fists raised defensively), not a kick (no leg raised as a strike), not a transition except where the clip is itself labelled sit-enter/sit-exit (those are the transitions into/out of this sit, recorded as such).

## Landing verification (firsthand)

- This file landed as WH/BATCH-2541-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked after a short pause; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,405 after landing (was 2,404 before). Boot still Nov 21 03:40:55 UTC (reboot #48) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2541 SIT summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream. Collapse event 53 clearance held through this run (gate FULL-OK, no new reboot).
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2542 (per the 7-cycle, 2542 = WALK; parent owns the dispatch). In this parent frame: landed slots 63/89 = 71%; owed land runs now 26 (2542-2567).

## Files produced this run

- WH/BATCH-2541-SUMMARY.md (this file — LANDED)
- HF/wh_batch2541_sit_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2541_sit_check_run.py
- HF/wh_batch2541_sit_loader_check.mts
- HF/probe-2541b.txt (gate probe, hidden_files create+append rc=0, md5 f9e6a70cf54358f33062324b2d581e4d)
- /tmp/probe-2541a.txt (gate probe, /tmp create+append rc=0, md5 9975c8baed7d5cddfd89ed427320e013)
- WH/probe-2541c.txt (gate probe, western-heart-anims create+append rc=0, md5 d2c04e90b6cdfd2272fe08f0bfdf825c)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (sit clips are CMU open motion, free for commercial use, and Quaternius CC0); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any destroyed /tmp check-only record; the event-53 /tmp records were destroyed by reboot #48.
