# BATCH 2532 — DANCE — LAND SUMMARY (LANDED)

- Batch: 2532 DANCE
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~11:52–11:56 CST / 17:52–17:56 UTC
- Rotation (7-cycle): ...2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE
- Dispatch: 2532 DANCE (next after the 2531 landing, per the 2530/2531 queue order). Slot adjudication is parent-owned: the 2531 summary predicted 2525 DANCE, and the parent frame lists 2525 DANCE among owed slots, but the ordinal chain (Nth home / consecutive) is disputed between frames and is NOT asserted by this run. Firsthand facts verified here: this file landed on home, and the home BATCH-*-SUMMARY.md count went 2,395 → 2,396.

## VM reboot #43 (gate verified firsthand, this run)

- Boot still Nov 20 17:40:43 UTC (btime 1795196443) = reboot #43. No new reboot during this run.
- NO collapse onset is claimed for reboot #43: no probe data exists in this run's context for 09:50–11:40 CST, so whether a quota collapse preceded reboot #43 is UNVERIFIED by this run. Flagged for the parent, not asserted as an event.
- Gate met firsthand by this run: probes 2532a/b FULL-OK (~11:52 CST) + probes 2532c/d FULL-OK (~11:53 CST) — two consecutive FULL-OK pairs, creates + appends rc=0 with tails verified, on all four paths (/tmp, home-root, hidden_files, western-heart-anims).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2532*` — no such file on home; home BATCH-*-SUMMARY.md count 2,395 (unchanged from the 2531 landing). No duplicate; proceeded.
- BATCH-2533-SUMMARY.md on home re-checked firsthand: pre-exists, 6,843 B, md5 `7103d5c875a0b53de637babe1c0c6df8` — per the parent's event-48 note, the 2533 land run must use the distinct name BATCH-2533-GUARD-SUMMARY.md and never overwrite that file. Flagged for the next dispatch, not touched by this run.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2532_run_check_run.py (adapted by hand from the 2531 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: HF/wh_batch2532_run_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: per-entry content (name/sha/size/type) IDENTICAL to the 2533 baseline (HF/wh_batch2533_guard_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`) on all 6 dirs — fresh file byte-identical to baseline. No dir required a retry.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to the parent-verified value.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging/ 41 files / 69,784,272 B + staging-cape-jones/ 15 files / 37,930,757 B + staging-ual2/ 2 files / 7,914,424 B = 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0.
- action_vocabulary list len 83 — matches the parent-verified value.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).
- DANCE clips in the manifest (3):
  - cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72, preview 36, verified-direct-preview, preview previews/b2-dance-lambada-36.png, staged staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, CMU free for commercial use)
  - quat-dance (Dance_Loop, frames 0-24, verified-direct-preview, preview previews/b3-quat-Dance_Loop.png, staged glTF 2,459,987 B, CC0 1.0 Quaternius)
  - cj-dance-15-04 (15_04 dance loop, frames 12625-13100, verified-fk-stick-render, preview previews/b1073-dance-1504-12800.png, staged staging-cape-jones 17,068,089 B, CMU free for research)

## Loader check (firsthand)

- Script: HF/wh_batch2532_run_loader_check.mts (adapted by hand from the 2531 loader harness). Run with bun (/opt/hatch-image/bin/bun). Exit 0.
- dance => clip id `cmu-dance-lambada`, clip_name `cmu_55_02_lambada_loop`, frames `1-72 (preview 36)`, bytes 58629, verification `verified-direct-preview`, preview `previews/b2-dance-lambada-36.png`, license `CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit)`, staged_path `staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, retarget pending (WH-Canonical-22).
- pendingReason dance => null.
- actions human-player vocab size: 83.
- quat-dance clip_name: Dance_Loop | frames: "0-24" | bytes: 2459987.

## Eye-check (firsthand)

- previews/b2-dance-lambada-36.png (337,824 B, md5 `8605a798974b15b0f1d8233aeb517660` — same md5 as the event-48 check-only run) viewed directly: a grey FK stick figure on a light-grey ground plane against a dark-grey background, viewed from a three-quarter angle. One arm raised high (bent at the elbow, hand up), the other arm extended wide to the side; legs in a stepping pose — one leg forward/bent, one leg back, hips shifted into a dance step.
- Judgement: unambiguously **DANCE** — raised arm + wide arms + stepping legs in a dance step, matching the manifest note "arms wide (one raised), stepping legs, hips in a dance step" at mid-frame 36 of the 72-frame lambada loop. Not walk (no locomotion stride, arms in dance pose), not run (no forward lean or airborne foot), not idle (arms raised wide, legs stepping), not sit (standing), not guard/punch (no guard, no fist), not kick (no extended-leg apex).

## GitHub state (firsthand, API via custom.github-api surrogate + curl)

- Main head: `76adf22da68cbbcc081406d88465a8e1ec7d85aa` — unchanged.
- Repo pushed_at: 2026-11-20T17:23:10Z; default branch main.
- Open PRs (14): 429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47. No merges.
- Pages site: HTTP 404, 9,115 B. Still down/unpublished.

## Landing status

- **LANDED.** This summary was written to home as `~/workspace/mochiichao-work/western-heart-anims/BATCH-2532-SUMMARY.md` and verified firsthand after the write (file present on home, size + md5 match — see verification below).
- Home BATCH-*-SUMMARY.md count: 2,395 → 2,396.
- Dispatch verified: 2532 DANCE. Slot adjudication / ordinal chain: parent-owned (see top of this file).

## Files produced this run

- WH/BATCH-2532-SUMMARY.md (this file — LANDED)
- HF/wh_batch2532_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2532_run_check_run.py
- HF/wh_batch2532_run_loader_check.mts
- /tmp/probe-2532a.txt + /tmp/probe-2532c.txt (gate probes, /tmp create+append rc=0)
- ~/probe-2532b.txt + ~/probe-2532d.txt (gate probes, home-root create+append rc=0)
- WH/probe-2532b.txt + WH/probe-2532d.txt (gate probes, western-heart-anims create rc=0)
- HF/parent-probe-1825.txt appends "[2532a]" + "[2532c]" (hidden_files append rc=0, tails verified)

## Next

- Next land dispatch after this one: 2533 GUARD re-run + land under the DISTINCT name BATCH-2533-GUARD-SUMMARY.md (home BATCH-2533-SUMMARY.md pre-exists and must never be overwritten). Adjudication per the queue order used by the 2530/2531 runs is predicted 2526 GUARD — verify against the parent frame at dispatch.
- Re-land queue after this landing: parent frame 32 batches owed (33 minus this one); parallel frame 28 (29 minus this one) — frames disagree, both figures reported, neither asserted as settled.
- Parent owns: the reboot-#43 onset question (collapse before 17:40 UTC unverified by this run), the ordinal-frame reconciliation, and the next land dispatch.
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (DANCE clips are CMU open motion / Quaternius CC0); no payments, no Kaggle, no paid tools.
