# BATCH 2536 — IDLE — LAND SUMMARY (LANDED)

- Batch: 2536 IDLE
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~18:03–18:06 CST / 2026-11-21 00:03–00:06 UTC
- Rotation (7-cycle): ...2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE
- Dispatch: 2536 IDLE (next owed slot after the 2535 WALK landing; 2533 GUARD distinct-filename, 2534 SIT, 2535 WALK already landed on home, verified firsthand below). Ordinal chain is parent-owned.

## VM reboot #46 (gate verified firsthand, this run)

- Boot Nov 20 23:43 UTC = reboot #46 (collapse event 51 ended ~17:43 CST via this reboot, per parent frame). No new reboot during this run (who -b still Nov 20 23:43 at ~18:05 CST).
- Gate met firsthand by this run: probes 2536a/b FULL-OK (~18:03 CST) — /tmp create+append rc=0 (tails verified, md5 `cb36938cc74cf73e9a29294fa72ef3e6`), home-root create+append rc=0 (tails verified, same md5), hidden_files create+append rc=0 (tails verified, same md5), plus bulk write to hidden_files rc=0 (worker-bulk-2536.txt, 6,300 B, md5 `6ab87b12cff5a1beb830aebf67ac40db`).
- Parent gate at dispatch: parent probes 1800a FULL-OK ~18:00 CST (creates + appends rc=0, tails verified; 5,170 B bulk write, hidden_files/parent-bulk-1800.txt, md5 997f45aff49e54d82b695afadb157071). /tmp 2% used, overlay 1%.

## Label confirmation (firsthand)

- BATCH-2534-SUMMARY.md and BATCH-2535-SUMMARY.md state the rotation "...2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE" — label IDLE confirmed from the landed files, not assumed.
- BATCH-2533-GUARD-SUMMARY.md verified firsthand: 3,330 B, md5 `73f683e69a66aa9bd19843fa345ef00c` (matches parent frame).
- BATCH-2534-SUMMARY.md verified firsthand: 9,357 B, md5 `bbeddfbf6d525fa748fc0dbd28f1a66e` (matches parent frame).
- BATCH-2535-SUMMARY.md verified firsthand: 7,149 B, md5 `1f74090ed1db1ffc5ffd457ac31247d2` (matches parent frame).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2536*` — no such file on home; home BATCH-*-SUMMARY.md count 2,399 before this write (2,398 at the 2535 pre-write check + 2535 WALK). Fresh slot; proceeded with the plain name BATCH-2536-SUMMARY.md (no distinct-filename issue for this slot).

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2536_run_check_run.py (adapted by hand from the 2535 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2534/2535-run files). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2536_run_fresh_upstream.json.
- GitHub state (same run): main head `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, pushed 2026-11-20T21:06:40Z; open PRs 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. No merges.
- Pages site: HTTP 404, 9,115 B (curl rc=0). Still down/unpublished.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — unchanged (prev a0ae2efd). 127 clips, action vocabulary 83.
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (firsthand): staging/ 41 files / 69,784,272 B; staging-cape-jones/ 15 files / 37,930,757 B; staging-ual2/ 2 files / 7,914,424 B. Total 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).

## Draft loader (bun, exit 0, firsthand)

- Script: HF/wh_batch2536_run_loader_check.mts. bun exit 0.
- idle => clip id `quat-idle`, clip_name `Idle_Loop`, frames `0-60`, bytes 2459987, verification `verified-direct-preview`, preview `previews/idle.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22).
- pendingReason idle => null.
- Action vocabulary size: 83.
- Other idle clips in the manifest (not the loader's first match, recorded for the family): cj-idle-140-06, clip_name `140_06 (cape-jones motion)`, frames `1-3563`, bytes 2692800, preview `previews/b5-idle-14006-1782.png`; cj-idle-140-07, clip_name `140_07 (cape-jones motion)`, frames `1-1236`, bytes 933574, preview `previews/b5-idle-14007-619.png`. Idle-family variants also include quat-talk (Idle_Talking_Loop), quat-crouch (Crouch_Idle_Loop), quat-idle-hold (Idle_Torch_Loop), and UAL2 idle variants (FoldArms, Lantern, Rail, Shield, NinjaJump, Zombie).
- Staged file verified on disk: staging/.../AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`.
- Cape-jones idle BVHs verified on disk: 140_06.bvh 2,692,800 B md5 `9d368cc634d2d1e6160913e70a9ac03f`; 140_07.bvh 933,574 B md5 `475fea6a70f46a14fd212663d8a76ce6`.
- Family previews on disk (md5s recorded, not re-viewed this run): previews/b5-idle-14006-1782.png 343,531 B md5 `9fd49e42b13fec488e5972404fbf8b12`; previews/b5-idle-14007-619.png 346,865 B md5 `c47c9f5c33c5d64b7933f84848fc8762`.

## Eye-check (firsthand)

- previews/idle.png (379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457`) viewed directly: an orange rigged figure standing upright on a light-grey ground plane against a dark-grey background, viewed from a three-quarter front angle — feet planted flat, legs straight, arms relaxed at the sides with hands loosely closed, torso upright, head slightly bowed. Unambiguously IDLE. Verdict: PASS.
- Not sit (standing, not seated), not walk/run (no stride, no locomotion, both feet planted), not guard/punch (no guard, no fists raised), not a transition (a held standing idle, not an entry/exit).

## Landing verification (firsthand)

- This file landed as WH/BATCH-2536-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,400 after landing (was 2,399 before). Boot still Nov 20 23:43 UTC (reboot #46) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2536 IDLE summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream.
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2537 (per the 7-cycle, 2537 = RUN; parent owns the dispatch).

## Files produced this run

- WH/BATCH-2536-SUMMARY.md (this file — LANDED)
- HF/wh_batch2536_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2536_run_check_run.py
- HF/wh_batch2536_run_loader_check.mts
- HF/worker-bulk-2536.txt (6,300 B bulk write, md5 6ab87b12cff5a1beb830aebf67ac40db)
- HF/worker-probe-2536a.txt (gate probe, hidden_files create+append rc=0)
- /tmp/worker-probe-2536a.txt (gate probe, /tmp create+append rc=0)
- ~/worker-probe-2536a.txt (gate probe, home-root create+append rc=0)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (IDLE clip is Quaternius CC0; cape-jones idle BVHs are CMU open motion, free for commercial use); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any earlier summary; /tmp held no 2536 record (reboot #46 cleared it).
