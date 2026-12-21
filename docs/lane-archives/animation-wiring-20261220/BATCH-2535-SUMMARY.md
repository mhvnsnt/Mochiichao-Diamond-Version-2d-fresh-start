# BATCH 2535 — WALK — LAND SUMMARY (LANDED)

- Batch: 2535 WALK
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~17:55–17:58 CST / 23:55–23:58 UTC
- Rotation (7-cycle): ...2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE
- Dispatch: 2535 WALK (next owed slot after the 2534 SIT landing; 2533 GUARD distinct-filename and 2534 SIT already landed on home, verified firsthand below). Ordinal chain is parent-owned; landed home BATCH-*-SUMMARY.md count went 2,398 before this write (2,396 at the 2534 run's pre-write check + 2534 SIT + 2533 GUARD distinct-filename).

## VM reboot #46 (gate verified firsthand, this run)

- Boot Nov 20 23:43 UTC = reboot #46 (collapse event 51 ended ~17:43 CST via this reboot, per parent frame). No new reboot during this run (who -b still Nov 20 23:43 at ~17:57 CST).
- Gate met firsthand by this run: probes 2535a/b FULL-OK (~17:55 CST) — /tmp create+append rc=0 (tails verified), home-root create+append rc=0 (tails verified), hidden_files create+append rc=0 (tails verified), plus 5,500 B bulk write to hidden_files rc=0 (parent-bulk-2535.txt, 5,500 B, md5 `ecb7003ffc29f339f45af79f9ebc0adc`).

## Label confirmation (firsthand)

- BATCH-2534-SUMMARY.md states the rotation "...2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE" — label WALK confirmed from the landed file, not assumed.
- BATCH-2533-GUARD-SUMMARY.md verified firsthand: 3,330 B, md5 `73f683e69a66aa9bd19843fa345ef00c` (matches parent frame).
- BATCH-2534-SUMMARY.md verified firsthand: 9,357 B, md5 `bbeddfbf6d525fa748fc0dbd28f1a66e` (matches parent frame).
- Landed home files confirm 2568 WALK / 2569 IDLE / 2570 RUN (per parent frame; not re-verified by this run beyond the rotation chain above).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2535*` — no such file on home; `ls /tmp/BATCH-2535*` — no such file. Fresh slot; proceeded with the plain name BATCH-2535-SUMMARY.md (no distinct-filename issue for this slot).

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2535_run_check_run.py (adapted by hand from the 2534 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (`81dbbd3c`, identical md5 to the 2534-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2535_run_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2535_run_loader_check.mts. bun exit 0.
- walk => clip id `quat-walk`, clip_name `Walk_Loop`, frames `0-32`, bytes 2459987, verification `verified-direct-preview`, preview `previews/walk.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22).
- pendingReason walk => null.
- Action vocabulary size: 83.
- Other walk clips in the manifest (not the loader's first match, recorded for the family): cj-walk-02-01, clip_name `02_01 (cape-jones motion)`, frames `1-344`, bytes 260091, preview `previews/b5-walk-0201-173-side.png`; cj-walk-07-01, clip_name `07_01 (cape-jones motion)`, frames `1-317`, bytes 241649, preview `previews/b5-walk-0701-159-side.png`.
- Staged file verified on disk: staging/.../AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`.
- Cape-jones walk BVHs verified on disk: 02_01.bvh 260,091 B md5 `a2fddb86bce1e71481346240c8a8077c`; 07_01.bvh 241,649 B md5 `c3a7d2ff2f802caa4cc26605070ec7fc`.

## Eye-check (firsthand)

- previews/walk.png (378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`) viewed directly: an orange rigged figure mid-stride on a light-grey ground plane against a dark-grey background — one leg forward with the foot off the ground, one leg back, arms at the sides, torso upright, head slightly bowed. Unambiguously WALK. Verdict: PASS.
- Family previews on disk (md5s recorded, not re-viewed this run): previews/b5-walk-0201-173-side.png 319,455 B md5 `c467137825e49f00278b72c3183fd784`; previews/b5-walk-0701-159-side.png 325,027 B md5 `1f582443b0547a2d1665bd8c46e70c28`.

## Landing verification (firsthand)

- This file landed as WH/BATCH-2535-SUMMARY.md — verified firsthand at ~17:58 CST: exists, header reads "BATCH 2535 — WALK — LAND SUMMARY (LANDED)" / "PASS, LANDED on home". Initial landing check (before this verification block was appended): 6,769 B, md5 `e99277b27d19569c14a4bbf3809c4419`. Final file after appending this block: 6,968 B, md5 `14cf307e9b3ebf52af4845cfdcb431d7` (re-verified firsthand). Home BATCH-*-SUMMARY.md count 2,399 after landing (was 2,398 before). Boot still Nov 20 23:43 UTC (reboot #46) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2535 WALK summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream.
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2536 IDLE (per the 7-cycle).

## Provenance note

- The walk clip wired here (quat-walk / Walk_Loop) is CC0 1.0 Quaternius Universal Animation Library — open-licensed. The cape-jones walk motion (CMU mocap, free for commercial use) is staged as BVH only; the baked walk.glb was never pulled (RESTRICTED, Tekken-derived rig). Nothing Tekken-derived was staged for a public-repo push by this run.
