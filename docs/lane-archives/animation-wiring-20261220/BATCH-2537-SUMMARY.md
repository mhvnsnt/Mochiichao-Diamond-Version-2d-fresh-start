# BATCH 2537 — RUN — LAND SUMMARY (LANDED)

- Batch: 2537 RUN
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~19:47-19:51 CST / 2026-11-21 01:47-01:51 UTC
- Rotation (7-cycle): ...2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE -> 2537 RUN
- Dispatch: 2537 RUN (next owed slot after the 2536 IDLE landing; first of the 31 owed land runs 2537-2567 in this parent frame). Ordinal chain is parent-owned.

## VM reboot #47 (gate verified firsthand, this run)

- Boot Nov 21 01:43 UTC = reboot #47 (collapse event 52 ENDED ~19:43 CST via this reboot, per this parent frame; event 52 onset ~18:07-18:08 CST, firsthand FULL-FAIL anchors ~18:08). No new reboot during this run (who -b still Nov 21 01:43 at ~19:50 CST).
- Gate met firsthand by this run: probes 1947a/b FULL-OK (~19:47 CST) — /tmp create+append rc=0 (tails verified, md5 `450dc18ceed4b6d3c50eab1872089b2a`), home-root create+append rc=0 (tails verified, same md5), hidden_files create+append rc=0 (tails verified, md5 `b2e407f4dd099aa6654c9ca38ed7bd97`), plus bulk write to hidden_files rc=0 (parent-bulk-1947.txt, 7,200 B, md5 `7ea4f9fbb6cd39f5a02e87fe66620665`).
- /tmp check-only count 0 at gate time — reboot #47 destroyed all event-52 /tmp check-only records (2537-2551 etc.), as expected; re-land = fresh re-runs, not copy-back. This run is a fresh re-run from sources.
- Disk 75% used, 38G avail — quota, not disk-full (same as event 52).

## Label confirmation (firsthand)

- BATCH-2534-SUMMARY.md, BATCH-2535-SUMMARY.md and BATCH-2536-SUMMARY.md state the rotation "...2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE" — label RUN confirmed from the landed files, not assumed.
- BATCH-2536-SUMMARY.md states "Next owed batch: 2537 (per the 7-cycle, 2537 = RUN; parent owns the dispatch)."
- BATCH-2536-SUMMARY.md verified firsthand: 8,463 B, md5 `fbe4566f796ccd207a3c600dac7884d2` (matches the landed record).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2537*` — no such file on home; home BATCH-*-SUMMARY.md count 2,400 before this write. Fresh slot; proceeded with the plain name BATCH-2537-SUMMARY.md (no distinct-filename issue for this slot).

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2537_run_check_run.py (adapted by hand from the 2536 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — UNCHANGED vs prev (identical md5 to the 2536-run file). ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type, entry-by-entry diff).
- Fresh record: HF/wh_batch2537_run_fresh_upstream.json.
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

- Script: HF/wh_batch2537_run_loader_check.mts. bun exit 0.
- run => clip id `quat-run`, clip_name `Sprint_Loop`, frames `0-16`, bytes 2459987, verification `verified-direct-preview`, preview `previews/run.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget_status `pending` (target WH-Canonical-22).
- pendingReason run => null.
- Action vocabulary size: 83.
- Other run clip in the manifest (not the loader's first match, recorded for the family): cj-run-02-03, clip_name `02_03 (cape-jones motion)`, frames `1-174`, bytes 135012, preview `previews/b5-run-0203-88-side.png`, license CMU Graphics Lab Motion Capture Database, free for commercial use.
- Staged file verified on disk: staging/.../AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B (matches the loader's reported bytes), md5 `4e8929db85366787e049f571ecb3f423`.
- Cape-jones run BVH verified on disk: 02_03.bvh 135,012 B md5 `9b8f22e855e652df5a05779329c6cb96`.
- Family previews on disk (md5s recorded, not re-viewed this run): previews/b5-run-0203-88-side.png 332,679 B md5 `f181f997392b69949674b4c00ca00eec`.

## Eye-check (firsthand)

- previews/run.png (375,270 B, md5 `448f38ba530accb837cbf80d920beece`) viewed directly: an orange rigged figure mid-sprint on a light-grey ground plane against a dark-grey background, viewed from a three-quarter front angle — torso leaning forward, one leg extended forward with the foot off the ground, the other leg trailing behind, arms pumping in a running pose. Unambiguously RUN. Verdict: PASS.
- Not idle (not standing still, airborne stride), not walk (forward lean, sprint pose, foot off ground), not guard/punch (no guard, no fists raised), not sit (standing, not seated), not a transition (a held sprint stride, not an entry/exit).

## Landing verification (firsthand)

- This file landed as WH/BATCH-2537-SUMMARY.md — verified firsthand after the write (file present on home, size + md5 checked; see the worker's final report for the landed size/md5). Home BATCH-*-SUMMARY.md count 2,401 after landing (was 2,400 before). Boot still Nov 21 01:43 UTC (reboot #47) at verification time — no new reboot, no collapse onset in this run.

## What is landed vs not

- LANDED: batch 2537 RUN summary on home (this file). Upstream, manifest, staging, loader, and eye-check all re-verified fresh this run; nothing changed upstream.
- NOT landed by this run: no GitHub push, no work-clone git changes, no src/assets/ changes (per hard limits). Retarget to WH-Canonical-22 still pending (loader retarget_status pending; pendingReason null — no blocker recorded, retarget is separate work).
- Next owed batch: 2538 (per the 7-cycle, 2538 = ATTACK-PUNCH; parent owns the dispatch). In this parent frame: landed slots 59/89 = 66%; owed land runs now 30 (2538-2567).

## Files produced this run

- WH/BATCH-2537-SUMMARY.md (this file — LANDED)
- HF/wh_batch2537_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2537_run_check_run.py
- HF/wh_batch2537_run_loader_check.mts
- HF/parent-bulk-1947.txt (7,200 B bulk write, md5 7ea4f9fbb6cd39f5a02e87fe66620665)
- HF/parent-probe-1947b.txt (gate probe, hidden_files create+append rc=0)
- WH/parent-probe-1947a.txt (gate probe, home-root create+append rc=0)
- /tmp/parent-probe-1947a.txt (gate probe, /tmp create+append rc=0)

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (RUN clip is Quaternius CC0; cape-jones run BVH is CMU open motion, free for commercial use); no payments, no Kaggle, no paid tools.
- Fresh re-run from sources only — no copy-back of any earlier summary; /tmp held no 2537 record (reboot #47 cleared it).
