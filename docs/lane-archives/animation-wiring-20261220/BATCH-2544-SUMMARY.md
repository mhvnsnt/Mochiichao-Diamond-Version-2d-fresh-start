# BATCH 2544 — RUN — LAND SUMMARY (LANDED)

- Batch: 2544 RUN
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~22:15-22:18 CST / 2026-11-21 04:15-04:18 UTC
- Rotation (7-cycle): ...2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN
- Dispatch: 2544 RUN (next owed slot after the 2543 IDLE landing; eighth of the 28 owed land runs 2541-2567 in this parent frame). Ordinal chain is parent-owned.

## Collapse event 53 ENDED via VM reboot #48 (clearance held, this run)

- This run arrived AFTER the clearance: parent gate probes 2544a/b FULL-OK ~22:14 CST. This run's own gate probes FULL-OK ~22:15 CST — /tmp create+append rc=0 (tails verified), hidden_files create+append rc=0 (tails verified), probe files worker-probe-2544a.txt (25 B) / worker-probe-2544b.txt (25 B); 5,500 B bulk write in hidden_files rc=0, md5 `4d7369bf5176fd1ae39bb78d2f56c7e7` (matches the parent's bulk md5 prefix). Boot still Nov 21 03:41:07 UTC (btime 1795232467, reboot #48) at gate time and at landing time — no new reboot, no collapse onset in this run. Disk 150G, 111G used, 38G free (75%) — quota cleared by the reboot, not disk-full.
- /tmp check-only count 0 for this slot at gate time — reboot #48 destroyed the event-53 /tmp record for 2544 (/tmp/BATCH-2544-RUN-CHECKONLY.md, 7,946 B, md5 `60f0f4f0`, per the parent frame), as expected. This run is a FRESH re-run from sources, not a copy-back. The destroyed record's eye md5 (`448f38ba`) is used only as a cross-check reference below — and it matches the fresh eye-check exactly.

## Label confirmation (firsthand)

- BATCH-2543-SUMMARY.md states "Next owed batch: 2544 (per the 7-cycle, 2544 = RUN; parent owns the dispatch)." Label RUN confirmed from the landed file, not assumed.
- BATCH-2543-SUMMARY.md verified firsthand: present on home, 13,701 B, md5 `4d618c5a869cdede0512ccf946a6bff4` (size matches the 2543 run's record). BATCH-2542-SUMMARY.md also re-checked this run: 13,159 B, md5 `4a6a49be0f1269b12dcce1e8b5e12013` (matches the 2543 run's record). The 2543 file's text was read in full to confirm the label chain and the run pattern this re-run follows.

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2544-SUMMARY.md` — no such file on home; home BATCH-*-SUMMARY.md count 2,407 before this write. Fresh slot; proceeded with the plain name BATCH-2544-SUMMARY.md (no distinct-filename issue for this slot). Re-checked immediately pre-write (~22:17 CST): still absent, boot still 03:41:07 UTC.
- FLAG for next batch (not resolved here): WH/BATCH-2545-SUMMARY.md ALREADY EXISTS on home — 10,044 B, md5 `3f78a4a9717be0a80d05b2315e9fa7b2`, dated 2026-11-20 09:46:58 UTC. The 2545 ATTACK-PUNCH re-land will need a distinct filename; parent owns that decision.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2544_run_check_run.py (adapted by hand from the 2543 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2543-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2544_run_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0, md5 `1eb970ce5a18bec7165f016df8238566`). Still down/unpublished.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts (byte-identical to the 2543 run, so its counts are the same): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0, missing staged on disk 0, missing preview on disk 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2544_run_loader_check.mts. bun exit 0.
- run => clip id `quat-run`, clip_name `Sprint_Loop`, frames `0-16`, bytes 2459987, verification `verified-direct-preview`, preview `previews/run.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22), notes "Forward-leaning sprint stride. Jog_Fwd_Loop not wired (not previewed)."
- pendingReason run => null.
- Action vocabulary size: 83.
- Other run-family clip in the manifest (family record):
  - cj-run-02-03, clip_name `02_03 (cape-jones motion)`, frames `1-174`, bytes 135012, preview `previews/b5-run-0203-88-side.png`, license CMU Graphics Lab Motion Capture Database, free for commercial use, notes "MOTION ONLY from cape-jones; baked run.glb never pulled (RESTRICTED). Run stride at Blender frame 88 (side): longer stride + faster cadence than the walk takes (FK mean speed 0.44 vs ~0.2 for walks). INDEX.json run <- 02_03.bvh."
- Staged files verified on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`; staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh exists, 135,012 B, md5 `9b8f22e855e652df5a05779329c6cb96`.
- Family previews on disk (md5s recorded): previews/run.png 375,270 B md5 `448f38ba530accb837cbf80d920beece`; previews/b5-run-0203-88-side.png 332,679 B md5 `f181f997392b69949674b4c00ca00eec`.

## Eye-check (firsthand)

- previews/run.png (375,270 B, md5 `448f38ba`) viewed directly: an orange mannequin in a forward-leaning sprint stride, one leg extended back, one forward, arms pumping — a run. Unambiguously RUN. Verdict: PASS. NOTE: this md5 matches the destroyed event-53 check-only record's eye md5 (`448f38ba`) exactly — the same eye file, re-verified fresh, not copied from the destroyed record.
- previews/b5-run-0203-88-side.png (332,679 B, md5 `f181f997`) viewed directly: a grey FK stick figure in a running stride, legs split wide mid-stride, arms bent pumping — a run. Unambiguously RUN. Verdict: PASS.
- Not walk (longer stride, faster cadence, forward lean of travel, airborne split — FK mean speed 0.44 vs ~0.2 for walks), not idle (travelling, not standing in place), not sit (standing, legs in stride, not seated), not attack-punch (no arm extended forward as a strike), not guard (no fists raised defensively), not a kick (no leg raised as a strike).

## Landing verification (firsthand)

- This file landed as WH/BATCH-2544-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked after a short pause; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,408 after landing (was 2,407 before). Boot still Nov 21 03:41:07 UTC (reboot #48) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2544 RUN summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream. Collapse event 53 clearance held through this run (gate FULL-OK, no new reboot).
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2545 (per the 7-cycle, 2545 = ATTACK-PUNCH; parent owns the dispatch). NOTE: BATCH-2545-SUMMARY.md already exists on home (10,044 B, md5 `3f78a4a9`, 2026-11-20 09:46:58 UTC) — the 2545 re-land needs a distinct filename; flagged, not resolved by this worker. In this parent frame: landed slots 66/89 = 74%; owed land runs now 23 (2545-2567).

## Files produced this run

- WH/BATCH-2544-SUMMARY.md (this file — LANDED)
- HF/wh_batch2544_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2544_run_check_run.py
- HF/wh_batch2544_run_loader_check.mts
- HF/bulk-2544.txt (5,500 B bulk write, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0)
- HF/worker-probe-2544b.txt (gate probe, hidden_files create+append rc=0, tails verified)
- /tmp/worker-probe-2544a.txt (gate probe, /tmp create+append rc=0, tails verified)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (run clips are CMU open motion, free for commercial use, and Quaternius CC0); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any destroyed /tmp check-only record; the event-53 /tmp records were destroyed by reboot #48.
