# BATCH 2534 — SIT — LAND SUMMARY (LANDED)

- Batch: 2534 SIT
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~17:51–17:54 CST / 23:51–23:54 UTC
- Rotation (7-cycle): ...2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE
- Dispatch: 2534 SIT (oldest owed slot after the 2532 DANCE landing; 2532 was dispatched then stopped by the parent because it was already landed — not touched by this run). Ordinal chain is parent-owned: parent frame expects 478th home / 507th consecutive; landed slots 58/89 = 65%. Firsthand facts verified here: this file landed on home, and the home BATCH-*-SUMMARY.md count went 2,396 → 2,397.

## VM reboot #46 (gate verified firsthand, this run)

- Boot Nov 20 23:43:18 UTC (btime 1795218198) = reboot #46, per the parent frame (collapse event 50 ended ~23:43 UTC via this reboot). No new reboot during this run.
- NO collapse onset is claimed for reboot #46 by this run: no probe data exists in this run's context for the pre-reboot window, so whether a quota collapse preceded reboot #46 is UNVERIFIED by this run. Flagged for the parent, not asserted as an event.
- Gate met firsthand by this run: probes 2534a/b FULL-OK (~17:50 CST) — /tmp create+append rc=0 (tails verified), home-root create+append rc=0 (tails verified), hidden_files create+append rc=0 (tails verified), plus 5,500 B bulk write to hidden_files rc=0 (worker-bulk-2534.txt, 5,500 B, md5 `aea4136523edd9484b1cd6bf5f95a022`).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2534*` — no such file on home; home BATCH-*-SUMMARY.md count 2,396 (unchanged from the 2532 landing). No duplicate; proceeded.
- BATCH-2533-SUMMARY.md on home re-checked firsthand: pre-exists, 6,843 B, md5 `7103d5c875a0b53de637babe1c0c6df8` — a CHECK-ONLY GUARD summary, not a landing. Per the parent frame, the 2533 land run must use the distinct name BATCH-2533-GUARD-SUMMARY.md and never overwrite that file. Flagged for the next dispatch, not touched by this run. (A prior worker's claim that 2534 needs a distinct filename is WRONG — no home BATCH-2534 file existed, so the plain name BATCH-2534-SUMMARY.md is free; only 2533 needs the distinct name.)
- 2532 DANCE not touched: BATCH-2532-SUMMARY.md already landed on home (8,441 B, md5 `01c5c0f8c9fd06f1384e1ec25c144b94` per parent frame); this run did not write, overwrite, or re-verify it beyond confirming it exists in the listing.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2534_run_check_run.py (adapted by hand from the 2532 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: HF/wh_batch2534_run_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: per-entry content (name/sha/size/type) IDENTICAL to the 2532 baseline (HF/wh_batch2532_run_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`) on all 6 dirs — fresh file byte-identical to baseline. No dir required a retry.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to the parent-verified value.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging/ 41 files / 69,784,272 B + staging-cape-jones/ 15 files / 37,930,757 B + staging-ual2/ 2 files / 7,914,424 B = 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0.
- action_vocabulary list len 83 — matches the parent-verified value.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).
- SIT clips in the manifest (3 with action `sit`, plus 5 sit-family):
  - quat-sit (Sitting_Idle_Loop, frames 0-40, verified-direct-preview, preview previews/sit.png, staged glTF 2,459,987 B, CC0 1.0 Quaternius)
  - cj-sit-13-05 (13_05, frames 1-4404, verified-direct-preview, preview previews/b5-sit-1305-2501-side.png, staged BVH 3,335,785 B, CMU free for commercial use)
  - cj-sit-stand-13-29 (13_29, frames 1-4593, verified-direct-preview, preview previews/b5-sitstand-1329-3951-side.png, staged BVH 3,450,144 B, CMU free for commercial use)
  - quat-sit-enter (Sitting_Enter, frames 0-31, verified-direct-preview, preview previews/b3-quat-Sitting_Enter.png)
  - quat-sit-exit (Sitting_Exit, frames 0-24, verified-direct-preview, preview previews/b3-quat-Sitting_Exit.png)
  - cj-sit-stand-13-01 (sit-exit, 13_01, frames 1-2314, verified-direct-preview, preview previews/b5-sitstand-1301-951-side.png)
  - cj-sit-couch-113-15 (sit-couch, 113_15, frames 1-239 preview 106, verified-joint-render, preview previews/b6-sitcouch-11315-106-side.png)
  - quat-talk-seated (Sitting_Talking_Loop, frames 0-70, verified-direct-preview, preview previews/b3-quat-Sitting_Talking_Loop.png)

## Loader check (firsthand)

- Script: HF/wh_batch2534_run_loader_check.mts (adapted by hand from the 2532 loader harness). Run with bun (/opt/hatch-image/bin/bun). Exit 0.
- sit => clip id `quat-sit`, clip_name `Sitting_Idle_Loop`, frames `0-40`, bytes 2459987, verification `verified-direct-preview`, preview `previews/sit.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget pending (WH-Canonical-22).
- pendingReason sit => null.
- actions human-player vocab size: 83.
- quat-sit clip_name: Sitting_Idle_Loop | frames: "0-40" | bytes: 2459987.
- cj-sit-13-05 clip_name: 13_05 (cape-jones motion) | frames: "1-4404" | bytes: 3335785.

## Eye-check (firsthand)

- previews/sit.png (391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044` — same md5 as the event-48 check-only run) viewed directly: an orange rigged figure seated on a light-grey ground plane against a dark-grey background, viewed from a three-quarter front angle. Knees bent ~90° with thighs forward and shins down, feet flat on the ground plane, hands resting on the thighs, torso upright, head slightly bowed.
- Judgement: unambiguously **SIT** — seated posture with bent knees, hands on thighs, feet planted, matching the manifest note "Seated, knees bent, hands on thighs." Not idle (seated, not standing), not walk/run (no stride, no locomotion), not guard/punch (no guard, no fist), not sit-enter/exit (a held seated idle, not a transition).

## GitHub state (firsthand, API via custom.github-api surrogate + curl)

- Main head: `76adf22da68cbbcc081406d88465a8e1ec7d85aa` — unchanged.
- Repo pushed_at: 2026-11-20T21:06:40Z (changed from 17:23:10Z at the 2532 run — repo metadata only; main sha unchanged, so no main change).
- Open PRs (14): 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429. No merges.
- Pages site: HTTP 404, 9,115 B. Still down/unpublished.

## Landing status

- **LANDED.** This summary was written to home as `~/workspace/mochiichao-work/western-heart-anims/BATCH-2534-SUMMARY.md` and verified firsthand after the write (file present on home, size + md5 match — see verification below).
- Home BATCH-*-SUMMARY.md count: 2,396 → 2,397.
- Dispatch verified: 2534 SIT. Slot adjudication / ordinal chain: parent-owned (see top of this file).

## Files produced this run

- WH/BATCH-2534-SUMMARY.md (this file — LANDED)
- HF/wh_batch2534_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2534_run_check_run.py
- HF/wh_batch2534_run_loader_check.mts
- HF/worker-bulk-2534.txt (5,500 B bulk write, md5 aea4136523edd9484b1cd6bf5f95a022)
- /tmp/probe-2534a.txt (gate probe, /tmp create+append rc=0)
- ~/workspace/probe-2534b.txt (gate probe, home-root create+append rc=0)
- HF/probe-2534b.txt (gate probe, hidden_files create+append rc=0)

## Next

- Next land dispatch after this one: 2533 GUARD re-run + land under the DISTINCT name BATCH-2533-GUARD-SUMMARY.md (home BATCH-2533-SUMMARY.md pre-exists as a check-only file and must never be overwritten). Adjudication per the queue order is parent-owned — verify against the parent frame at dispatch.
- Re-land queue after this landing: parent frame 31 batches owed (32 minus this one) + 2533's distinct-filename land run.
- Parent owns: the reboot-#46 onset question (collapse before 23:43 UTC unverified by this run), the ordinal-frame reconciliation, and the next land dispatch.
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no PR started; no Tekken-derived or unclear-origin file touched (SIT clips are Quaternius CC0 / CMU open motion); no payments, no Kaggle, no paid tools.
