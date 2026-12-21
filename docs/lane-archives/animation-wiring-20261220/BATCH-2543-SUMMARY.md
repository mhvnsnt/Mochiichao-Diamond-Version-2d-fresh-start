# BATCH 2543 — IDLE — LAND SUMMARY (LANDED)

- Batch: 2543 IDLE
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~22:10-22:13 CST / 2026-11-21 04:10-04:13 UTC
- Rotation (7-cycle): ...2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE
- Dispatch: 2543 IDLE (next owed slot after the 2542 WALK landing; seventh of the 28 owed land runs 2541-2567 in this parent frame). Ordinal chain is parent-owned.

## Collapse event 53 ENDED via VM reboot #48 (clearance held, this run)

- This run arrived AFTER the clearance: parent gate probes 2203a/b FULL-OK ~22:03 CST + 5,500 B bulk write md5 `4d7369bf` rc=0. This run's own gate probes FULL-OK ~22:10 CST — /tmp create+append rc=0 (tails verified), hidden_files create+append rc=0 (tails verified), probe files probe-2543-a.txt (67 B) / probe-2543-b.txt (43 B); 5,500 B bulk write in hidden_files rc=0, md5 `4d7369bf5176fd1ae39bb78d2f56c7e7` (matches the parent's bulk md5 prefix). Boot still Nov 21 03:41:07 UTC (btime 1795232467, reboot #48) at gate time and at landing time — no new reboot, no collapse onset in this run. Disk 150G, 111G used, 38G free (75%) — quota cleared by the reboot, not disk-full.
- /tmp check-only count 0 for this slot at gate time — reboot #48 destroyed the event-53 /tmp record for 2543 (/tmp/BATCH-2543-IDLE-CHECKONLY.md, 8,767 B, md5 `7805f8f2`, per the parent frame), as expected. This run is a FRESH re-run from sources, not a copy-back. The destroyed record's eye md5 (`7805f8f2`) is used only as a cross-check reference below — and it matches the fresh eye-check exactly.

## Label confirmation (firsthand)

- BATCH-2542-SUMMARY.md states "Next owed batch: 2543 (per the 7-cycle, 2543 = IDLE; parent owns the dispatch)." Label IDLE confirmed from the landed file, not assumed.
- BATCH-2542-SUMMARY.md verified firsthand: present on home, 13,159 B, md5 `4a6a49be0f1269b12dcce1e8b5e12013` (size matches the 2542 run's record). BATCH-2541-SUMMARY.md also re-checked this run: 13,879 B, md5 `5724c9dfc262557d077c5366cd3aba98` (matches the 2542 run's record). The 2542 file's text was read in full to confirm the label chain and the run pattern this re-run follows.

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2543-SUMMARY.md` — no such file on home; home BATCH-*-SUMMARY.md count 2,406 before this write. Fresh slot; proceeded with the plain name BATCH-2543-SUMMARY.md (no distinct-filename issue for this slot). Re-checked immediately pre-write (~22:12 CST): still absent, boot still 03:41:07 UTC.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2543_idle_check_run.py (adapted by hand from the 2542 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2542-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2543_idle_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0, md5 `1eb970ce5a18bec7165f016df8238566`). Still down/unpublished.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts (byte-identical to the 2542 run, so its counts are the same): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0, missing staged on disk 0, missing preview on disk 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2543_idle_loader_check.mts. bun exit 0.
- idle => clip id `quat-idle`, clip_name `Idle_Loop`, frames `0-60`, bytes 2459987, verification `verified-direct-preview`, preview `previews/idle.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22), notes "Standing idle, arms relaxed. glTF carries its own mesh in the render; retarget to WH-Canonical-22 still pending."
- pendingReason idle => null.
- Action vocabulary size: 83.
- Other idle-family clips in the manifest (family records):
  - quat-talk, clip_name `Idle_Talking_Loop`, frames `0-70`, bytes 2459987, preview `previews/talk.png`, license CC0 1.0 (Quaternius), notes "Hands raised, gesturing; distinct from idle."
  - quat-crouch, clip_name `Crouch_Idle_Loop`, frames `0-70`, bytes 2459987, preview `previews/b3-quat-Crouch_Idle_Loop.png`, license CC0 1.0 (Quaternius), notes "Deep static crouch, one knee forward, hands low. Distinct from kneel (one knee on ground, Fixing_Kneeling)."
  - quat-idle-hold, clip_name `Idle_Torch_Loop`, frames `0-30`, bytes 2459987, preview `previews/b3-quat-Idle_Torch_Loop.png`, license CC0 1.0 (Quaternius), notes "Standing idle holding an object in front: one hand raised cupped at chest height, other at side."
  - ual2-idle-foldarms, clip_name `Idle_FoldArms_Loop`, frames `0-60`, bytes 7914300, preview `previews/b4-ual2-Idle_FoldArms_Loop.png`, license CC0 1.0 (Quaternius; AshLane-prototype/public/motion/ual/LICENSE.txt), notes "Standing idle, arms folded across the chest."
  - ual2-idle-lantern, clip_name `Idle_Lantern_Loop`, frames `0-60`, bytes 7914300, preview `previews/b4-ual2-Idle_Lantern_Loop.png`, license CC0 1.0 (Quaternius; AshLane LICENSE.txt), notes "Standing idle holding a lantern forward at chest height: one hand raised cupped forward, other at side."
  - ual2-idle-zombie, clip_name `Zombie_Idle_Loop`, frames `0-32`, bytes 7914300, preview `previews/b4-ual2-Zombie_Idle_Loop.png`, license CC0 1.0 (Quaternius; AshLane LICENSE.txt), notes "Zombie idle: hunched, head down, arms dangling."
  - cj-idle-140-06, clip_name `140_06 (cape-jones motion)`, frames `1-3563`, bytes 2692800, preview `previews/b5-idle-14006-1782.png`, license CMU Graphics Lab Motion Capture Database, free for commercial use, notes "MOTION ONLY from cape-jones; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 1782."
  - cj-idle-140-07, clip_name `140_07 (cape-jones motion)`, frames `1-1236`, bytes 933574, preview `previews/b5-idle-14007-619.png`, license CMU, notes "MOTION ONLY from cape-jones; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 619."
- Staged files verified on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`; staging-ual2/public/motion/ual/UAL2_Standard.glb exists, 7,914,300 B, md5 `f45bace11b1268608fcaea194a17c1ba`; staging-cape-jones/3d-assets/animation/mocap-cmu/140_06.bvh exists, 2,692,800 B, md5 `9d368cc634d2d1e6160913e70a9ac03f`; staging-cape-jones/3d-assets/animation/mocap-cmu/140_07.bvh exists, 933,574 B, md5 `475fea6a70f46a14fd212663d8a76ce6`.
- Family previews on disk (md5s recorded): previews/idle.png 379,394 B md5 `7805f8f2dfd9ce1098ca8c436e633457`; previews/talk.png 379,436 B md5 `d8081efc1efdff8c39b13b862d633530`; previews/b3-quat-Crouch_Idle_Loop.png 385,127 B md5 `0c05cad7801c7c79ebc25e26f13e6471`; previews/b3-quat-Idle_Torch_Loop.png 374,530 B md5 `88424b7999f5a6c4974cfd1e61a73c06`; previews/b4-ual2-Idle_FoldArms_Loop.png 375,261 B md5 `756d86b4ebca081e7f3bf219e361c202`; previews/b4-ual2-Idle_Lantern_Loop.png 383,162 B md5 `70fae520702f8a7189945ade96d96ed2`; previews/b4-ual2-Zombie_Idle_Loop.png 393,721 B md5 `e7b9f4c5584822627e392f94bc2bc3b4`; previews/b5-idle-14006-1782.png 343,531 B md5 `9fd49e42b13fec488e5972404fbf8b12`; previews/b5-idle-14007-619.png 346,865 B md5 `c47c9f5c33c5d64b7933f84848fc8762`.
- NOTE (script adaptation, mine, caught before running): the first sed adaptation of the 2542 loader script produced idle-family ids that do not exist (quat-crouch-idle, quat-idle-formal, ual2-idle-carry, cj-idle-02-01, cj-idle-07-01). The script was rewritten by hand with the real manifest ids above before any run; the bun run exited 0 on the corrected script. No wrong-path run was executed.

## Eye-check (firsthand)

- previews/idle.png (379,394 B, md5 `7805f8f2`) viewed directly: an orange mannequin standing upright, arms relaxed at the sides, head slightly bowed — a standing idle. Unambiguously IDLE. Verdict: PASS. NOTE: this md5 matches the destroyed event-53 check-only record's eye md5 (`7805f8f2`) exactly — the same eye file, re-verified fresh, not copied from the destroyed record.
- previews/talk.png (379,436 B, md5 `d8081efc`) viewed directly: an orange mannequin standing, both hands raised in front gesturing — a talking idle. Verdict: PASS.
- previews/b3-quat-Crouch_Idle_Loop.png (385,127 B, md5 `0c05cad7`) viewed directly: an orange mannequin in a deep static crouch, one knee forward, hands low — a crouch idle. Verdict: PASS.
- previews/b3-quat-Idle_Torch_Loop.png (374,530 B, md5 `88424b79`) viewed directly: an orange mannequin standing idle, one hand raised cupped at chest height as if holding an object — a torch-hold idle. Verdict: PASS.
- previews/b4-ual2-Idle_FoldArms_Loop.png (375,261 B, md5 `756d86b4`) viewed directly: an orange mannequin standing idle, arms folded across the chest — a fold-arms idle. Verdict: PASS.
- previews/b4-ual2-Idle_Lantern_Loop.png (383,162 B, md5 `70fae520`) viewed directly: an orange mannequin standing idle, one hand raised cupped forward at chest height as if holding a lantern — a lantern-hold idle. Verdict: PASS.
- previews/b4-ual2-Zombie_Idle_Loop.png (393,721 B, md5 `e7b9f4c5`) viewed directly: an orange mannequin hunched, head down, arms dangling — a zombie idle. Verdict: PASS.
- previews/b5-idle-14006-1782.png (343,531 B, md5 `9fd49e42`) viewed directly: a grey FK stick figure, standing in place, slightly bent forward, arms hanging — a standing idle hold. Verdict: PASS.
- previews/b5-idle-14007-619.png (346,865 B, md5 `c47c9f5c`) viewed directly: a grey FK stick figure, standing in place, slight forward bend, arms down — a standing idle hold. Verdict: PASS.
- Not walk/run (standing in place, no stride, no forward lean of travel), not sit (standing, legs straight, not seated), not attack-punch (no arm extended forward as a strike), not guard (no fists raised defensively), not a kick (no leg raised as a strike) — except where the clip is itself labelled an idle variant (talk/crouch/torch/fold-arms/lantern/zombie), recorded as such.

## Landing verification (firsthand)

- This file landed as WH/BATCH-2543-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked after a short pause; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,407 after landing (was 2,406 before). Boot still Nov 21 03:41:07 UTC (reboot #48) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2543 IDLE summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream. Collapse event 53 clearance held through this run (gate FULL-OK, no new reboot).
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2544 (per the 7-cycle, 2544 = RUN; parent owns the dispatch). In this parent frame: landed slots 65/89 = 73%; owed land runs now 24 (2544-2567).

## Files produced this run

- WH/BATCH-2543-SUMMARY.md (this file — LANDED)
- HF/wh_batch2543_idle_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2543_idle_check_run.py
- HF/wh_batch2543_idle_loader_check.mts
- HF/bulk-2543.txt (5,500 B bulk write, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0)
- HF/probe-2543-a.txt (gate probe, hidden_files create+append rc=0, tails verified)
- /tmp/probe-2543-b.txt (gate probe, /tmp create+append rc=0, tails verified)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (idle clips are CMU open motion, free for commercial use, and Quaternius CC0); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any destroyed /tmp check-only record; the event-53 /tmp records were destroyed by reboot #48.
