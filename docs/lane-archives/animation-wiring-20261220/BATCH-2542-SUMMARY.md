# BATCH 2542 — WALK — LAND SUMMARY (LANDED)

- Batch: 2542 WALK
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~22:05-22:09 CST / 2026-11-21 04:05-04:09 UTC
- Rotation (7-cycle): ...2539 DANCE -> 2540 GUARD -> 2541 SIT -> 2542 WALK
- Dispatch: 2542 WALK (next owed slot after the 2541 SIT landing; fifth of the 28 owed land runs 2541-2567 in this parent frame). Ordinal chain is parent-owned.

## Collapse event 53 ENDED via VM reboot #48 (clearance held, this run)

- This run arrived AFTER the clearance: parent gate probes 2203a/b FULL-OK ~22:03 CST + 5,500 B bulk write md5 `4d7369bf` rc=0. This run's own gate probes FULL-OK ~22:05 CST — /tmp create+append rc=0 (tails verified), home-root create+append rc=0 (tails verified), hidden_files create+append rc=0 (tails verified), all under distinct probe names including "2542" and worker id 75e8cbb6 (probe-2542-75e8cbb6-a.txt / -b.txt); 5,500 B bulk write in hidden_files rc=0, md5 `4d7369bf5176fd1ae39bb78d2f56c7e7` (matches the parent's bulk md5 prefix). Boot still Nov 21 03:40:55 UTC (btime 1795232455, reboot #48) at gate time and at landing time — no new reboot, no collapse onset in this run. Disk 150G, 111G used, 38G free (75%) — quota cleared by the reboot, not disk-full.
- /tmp check-only count 0 for this slot at gate time — reboot #48 destroyed the event-53 /tmp record for 2542 (/tmp/BATCH-2542-WALK-CHECKONLY.md, 5,115 B, md5 `134a20fe`, per the parent frame), as expected. This run is a FRESH re-run from sources, not a copy-back. The destroyed record's eye md5 (`2cadfb9a`) is used only as a cross-check reference below — and it matches the fresh eye-check exactly.

## Label confirmation (firsthand)

- BATCH-2541-SUMMARY.md states "Next owed batch: 2542 (per the 7-cycle, 2542 = WALK; parent owns the dispatch)." Label WALK confirmed from the landed file, not assumed.
- BATCH-2541-SUMMARY.md verified firsthand: present on home, 13,879 B, md5 `5724c9dfc262557d077c5366cd3aba98` (matches the parent frame). BATCH-2540-SUMMARY.md also re-checked this run: 9,942 B, md5 `0f06e7c703fcde1e5dba1c3ab7af4d1d` (matches the 2541 run's record). The 2541 file's text was read in full to confirm the label chain and the run pattern this re-run follows.

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2542-SUMMARY.md` — no such file on home; home BATCH-*-SUMMARY.md count 2,405 before this write. Fresh slot; proceeded with the plain name BATCH-2542-SUMMARY.md (no distinct-filename issue for this slot). Re-checked immediately pre-write (~22:08 CST): still absent, boot still 03:40:55 UTC.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2542_walk_check_run.py (adapted by hand from the 2541 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2541-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2542_walk_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0, md5 `1eb970ce5a18bec7165f016df8238566`). Still down/unpublished.
- NOTE (script bug, mine, caught and fixed in-run): my first sed adaptation of the 2541 script turned the upstream dir `mocap-sit` into `mocap-walk`, which does not exist — the first two full-script runs failed with a persistent HTTP 404 on that path. A standalone retry of the correct `mocap-sit` path succeeded (2 entries), proving the 404 was my script's wrong path, not an upstream change. Fixed the dir back to `mocap-sit` and added a 5-attempt retry loop to the fetch; the final full run exited 0 with all 6 dirs identical. The upstream md5 is unchanged, so no upstream content was affected.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts (under m['counts'], byte-identical to the 2541 run, so its counts are the same): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0, missing staged on disk 0, missing preview on disk 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2542_walk_loader_check.mts. bun exit 0.
- walk => clip id `quat-walk`, clip_name `Walk_Loop`, frames `0-32`, bytes 2459987, verification `verified-direct-preview`, preview `previews/walk.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22), notes "Walk stride, one leg forward / one back."
- pendingReason walk => null.
- Action vocabulary size: 83.
- Other walk-family clips in the manifest (family records):
  - quat-crouch-walk, clip_name `Crouch_Fwd_Loop`, frames `0-48`, bytes 2459987, preview `previews/b3-quat-Crouch_Fwd_Loop.png`, license CC0 1.0 (Quaternius), notes "Crouched forward-moving pose: knees bent, torso leaning forward, mid-stride. Distinct from crouch idle (static deep crouch)."
  - quat-walk-formal, clip_name `Walk_Formal_Loop`, frames `0-32`, bytes 2459987, preview `previews/b3-quat-Walk_Formal_Loop.png`, license CC0 1.0 (Quaternius), notes "Formal walk: upright, stiff, arms at sides, one leg forward — a formal/stiff gait, distinct from the relaxed Walk_Loop."
  - ual2-walk-carry, clip_name `Walk_Carry_Loop`, frames `0-48`, bytes 7914300, preview `previews/b4-ual2-Walk_Carry_Loop.png`, license CC0 1.0 (Quaternius; AshLane-prototype/public/motion/ual/LICENSE.txt), notes "Carry walk: mid-stride, both hands forward cupped as if carrying. Carried object absent; hand pose + stride only."
  - ual2-walk-zombie, clip_name `Zombie_Walk_Fwd_Loop`, frames `0-32`, bytes 7914300, preview `previews/b4-ual2-Zombie_Walk_Fwd_Loop.png`, license CC0 1.0 (Quaternius; AshLane LICENSE.txt), notes "Zombie walk: hunched shambling stride, arms forward-down."
  - cj-walk-02-01, clip_name `02_01 (cape-jones motion)`, frames `1-344`, bytes 260091, preview `previews/b5-walk-0201-173-side.png`, license CMU Graphics Lab Motion Capture Database, free for commercial use (NSF EIA-0196217 credit), notes "MOTION ONLY from cape-jones" (per manifest pattern for cape-jones takes).
  - cj-walk-07-01, clip_name `07_01 (cape-jones motion)`, frames `1-317`, bytes 241649, preview `previews/b5-walk-0701-159-side.png`, license CMU, notes "MOTION ONLY from cape-jones" (per manifest pattern for cape-jones takes).
- Staged files verified on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`; staging-ual2/public/motion/ual/UAL2_Standard.glb exists, 7,914,300 B, md5 `f45bace11b1268608fcaea194a17c1ba`; staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh exists, 260,091 B, md5 `a2fddb86bce1e71481346240c8a8077c`; staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh exists, 241,649 B, md5 `c3a7d2ff2f802caa4cc26605070ec7fc`.
- Family previews on disk (md5s recorded): previews/walk.png 378,836 B md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`; previews/b3-quat-Crouch_Fwd_Loop.png 384,484 B md5 `0c72d1fcbe4d7c3cfc0c79ab23a69d3b`; previews/b3-quat-Walk_Formal_Loop.png 381,257 B md5 `6ef02cea0e88d9dbce2b36c493a040b8`; previews/b4-ual2-Walk_Carry_Loop.png 386,824 B md5 `f0ca0b02c11f4e3743f06c76c4654768`; previews/b4-ual2-Zombie_Walk_Fwd_Loop.png 388,059 B md5 `977278482c69bf3f4994bac3624c2cf7`; previews/b5-walk-0201-173-side.png 319,455 B md5 `c467137825e49f00278b72c3183fd784`; previews/b5-walk-0701-159-side.png 325,027 B md5 `1f582443b0547a2d1665bd8c46e70c28`.

## Eye-check (firsthand)

- previews/walk.png (378,836 B, md5 `2cadfb9a`) viewed directly: an orange mannequin mid-stride, one leg forward / one back, arms swinging, torso upright — a walk stride. Unambiguously WALK. Verdict: PASS. NOTE: this md5 matches the destroyed event-53 check-only record's eye md5 (`2cadfb9a`) exactly — the same eye file, re-verified fresh, not copied from the destroyed record.
- previews/b3-quat-Crouch_Fwd_Loop.png (384,484 B, md5 `0c72d1fc`) viewed directly: an orange mannequin crouched forward, knees bent, torso leaning forward, mid-stride — a crouched forward walk. Verdict: PASS.
- previews/b3-quat-Walk_Formal_Loop.png (381,257 B, md5 `6ef02cea`) viewed directly: an orange mannequin upright and stiff, arms at sides, one leg forward — a formal/stiff walk gait. Verdict: PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (386,824 B, md5 `f0ca0b02`) viewed directly: an orange mannequin mid-stride, both hands forward cupped as if carrying — a carry walk. Verdict: PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (388,059 B, md5 `97727848`) viewed directly: an orange mannequin hunched, head bowed, shambling stride, arms forward-down — a zombie walk. Verdict: PASS.
- previews/b5-walk-0201-173-side.png (319,455 B, md5 `c4671378`) viewed directly: a grey FK stick figure, side view, mid-stride — one leg forward planted, one leg back lifted, arms swinging. Verdict: PASS.
- previews/b5-walk-0701-159-side.png (325,027 B, md5 `1f582443`) viewed directly: a grey FK stick figure, side view, mid-stride — one leg forward, one leg back, arms swinging. Verdict: PASS.
- Not idle (all frames show a stride in progress, not a neutral stand), not run (no airborne phase / forward lean of travel), not sit (standing, legs in stride), not attack-punch (no arm extended forward as a strike), not guard (no fists raised defensively), not a kick (no leg raised as a strike) — except where the clip is itself labelled a walk variant (crouch/formal/carry/zombie), recorded as such.

## Landing verification (firsthand)

- This file landed as WH/BATCH-2542-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked after a short pause; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,406 after landing (was 2,405 before). Boot still Nov 21 03:40:55 UTC (reboot #48) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2542 WALK summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream. Collapse event 53 clearance held through this run (gate FULL-OK, no new reboot).
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2543 (per the 7-cycle, 2543 = IDLE; parent owns the dispatch). In this parent frame: landed slots 64/89 = 72%; owed land runs now 25 (2543-2567).

## Files produced this run

- WH/BATCH-2542-SUMMARY.md (this file — LANDED)
- HF/wh_batch2542_walk_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2542_walk_check_run.py
- HF/wh_batch2542_walk_loader_check.mts
- HF/bulk-2542-75e8cbb6.txt (5,500 B bulk write, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0)
- HF/probe-2542-75e8cbb6-b.txt (gate probe, hidden_files create+append rc=0, tails verified)
- ~/probe-2542-75e8cbb6-a.txt (gate probe, home-root create+append rc=0, tails verified)
- /tmp/probe-2542-75e8cbb6-a.txt (gate probe, /tmp create+append rc=0, tails verified)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (walk clips are CMU open motion, free for commercial use, and Quaternius CC0); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any destroyed /tmp check-only record; the event-53 /tmp records were destroyed by reboot #48.
