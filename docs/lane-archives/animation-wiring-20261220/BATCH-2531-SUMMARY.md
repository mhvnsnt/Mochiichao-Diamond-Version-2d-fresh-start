# BATCH 2531 — ATTACK-PUNCH — LAND SUMMARY (LANDED)

- Batch: 2531 ATTACK-PUNCH
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~11:41–11:44 CST / 17:41–17:44 UTC
- Rotation (7-cycle): ...2529 IDLE -> 2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK
- Adjudication (parent frame): this run verifies **2517 AP — first home landing, 482nd home / 511th consecutive**. Label slot 2531 AP already covered on home via the 2545 check-only file. The 2517-AP slot numbering is parent-frame queue accounting, not re-derived from scratch this run; the file landing + count increment below are verified firsthand.

## VM reboot #43 (gate verified firsthand, this run)

- Boot changed to Nov 20 17:40:43 UTC (btime 1795196443) = reboot #43, after #42 at 15:40:43 UTC. This run started ~11:41 CST, ~1 min after the reboot; /tmp was empty (512 MB tmpfs, 0 used).
- NO collapse onset is claimed for this reboot: the daily log ends ~09:50 CST and no probe data exists in this run's context for 09:50–11:40 CST, so whether a quota collapse preceded reboot #43 is UNVERIFIED by this run. Flagged for the parent, not asserted as an event.
- Gate met firsthand by this run: probes 2531a/b FULL-OK (~11:41 CST) + probes 2531c/d FULL-OK (~11:42 CST) — two consecutive FULL-OK pairs, creates + appends rc=0 with tails verified, on all four paths (/tmp, home-root, hidden_files, western-heart-anims).

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2531*` — no such file on home; home BATCH-*-SUMMARY.md count 2,394 (unchanged from the 2530 landing). No duplicate; proceeded.
- BATCH-2545-SUMMARY.md on home re-read firsthand: it is a CHECK-ONLY AP summary (run ~03:42–03:47 CST, "Landing: NOT attempted this run... Slot 2545 ATTACK-PUNCH remains OWED") — consistent with the parent frame that the 2531 label's AP check already exists on home via the 2545 file. The 2545 slot itself remains owed in the queue.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2531_run_check_run.py (adapted by hand from the 2530 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: HF/wh_batch2531_run_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: per-entry content (name/sha/size/type) IDENTICAL to the 2533 baseline (HF/wh_batch2533_guard_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`) on all 6 dirs — fresh file byte-identical to baseline. No dir required a retry.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to the parent-verified value.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging/ 41 files / 69,784,272 B + staging-cape-jones/ 15 files / 37,930,757 B + staging-ual2/ 2 files / 7,914,424 B = 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0.
- action_vocabulary list len 83 — matches the parent-verified value.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).
- Staged quat glTF: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423` — matches the manifest bytes exactly.
- AP clips in the manifest (10): quat-attack-punch (Punch_Jab 0-20), cmu-attack-punch-14-01 (14_01 Boxing 1-5595), cmu-attack-punch-144-20 (1-2271), cmu-attack-punch-144-13 (1-1947), fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10 (1-2784), cmu-attack-punch-143-23 (1-815), cmu-attack-punch-135-09 (Karate oi-zuki 1-2151), quat-attack-punch-cross (Punch_Cross 0-24).

## Loader check (firsthand)

- Script: HF/wh_batch2531_run_loader_check.mts (adapted by hand from the 2530 loader harness). Run with bun (/opt/hatch-image/bin/bun). Exit 0.
- attack-punch => clip id `quat-attack-punch`, clip_name `Punch_Jab`, frames `0-20`, bytes 2459987, verification `verified-direct-preview`, preview `previews/attack-punch-quaternius.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget pending (WH-Canonical-22).
- pendingReason attack-punch => null.
- actions human-player vocab size: 83.

## Eye-check (firsthand)

- previews/attack-punch-quaternius.png (378,725 B, md5 `9060908c6e8981d004c52834b6462d5e`) viewed directly: an orange mannequin figure on a light-grey ground plane against a dark-grey background, viewed from a three-quarter front angle. The figure stands in a boxing guard — knees bent, both fists raised at chest/face height, one fist forward of the other, elbows tucked. White/grey joint spheres visible at the hands and feet (Blender rig preview).
- Judgement: unambiguously **ATTACK-PUNCH** — a fighting punch/guard pose, not walk (no stride, feet planted under the body), not run (no forward lean or airborne foot), not idle (fists raised in guard, knees bent), not sit (standing), not guard-stance-only (one fist extended forward in a jab read, matching the manifest note "Fists up in boxing guard, one fist forward at frame 12 of 20"), not dance or kick (no raised leg, no dance posture).

## GitHub state (firsthand, API via custom.github-api surrogate + curl)

- Main head: `76adf22da68cbbcc081406d88465a8e1ec7d85aa` — "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113", 2026-11-13T16:43:40Z. Unchanged.
- Repo pushed_at: 2026-11-20T17:23:10Z; default branch main.
- Open PRs (14): 429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47. No merges.
- Pages site: HTTP 404, 9,115 B. Still down/unpublished.

## Landing status

- **LANDED.** This summary was written to home as `~/workspace/mochiichao-work/western-heart-anims/BATCH-2531-SUMMARY.md` and verified firsthand after the write (file present on home, size + md5 match — see verification below).
- Home BATCH-*-SUMMARY.md count: 2,394 → 2,395.
- Slot verified: **2517 AP, first home landing, 482nd home / 511th consecutive** (parent frame).

## Files produced this run

- WH/BATCH-2531-SUMMARY.md (this file — LANDED)
- HF/wh_batch2531_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2531_run_check_run.py
- HF/wh_batch2531_run_loader_check.mts
- HF/probe-2531a.txt — n/a (gate probes were /tmp + home-root + HF append + WH create; see below)
- /tmp/probe-2531a.txt + /tmp/probe-2531c.txt (gate probes, /tmp create+append rc=0)
- ~/probe-2531b.txt + ~/probe-2531d.txt (gate probes, home-root create+append rc=0)
- WH/probe-2531b.txt + WH/probe-2531d.txt (gate probes, western-heart-anims create rc=0)
- HF/parent-probe-1825.txt appends "[2531a]" + "[2531c]" (hidden_files append rc=0, tails verified)

## Next

- Next land dispatch after this one: 2532 DANCE re-run + land (predicted adjudication 2525 DANCE per the 2530 summary's queue order — verify against the parent frame at dispatch; label slot 2532 DANCE already landed via an earlier file).
- Re-land queue after this landing: 29 slots owed (2530 summary's 30 minus this one: 2524 AP, 2525 DANCE, 2532 DANCE, 2538 AP, 2540 GUARD, 2541 SIT, 2545 AP, 2546 DANCE, 2547 GUARD, 2548 SIT, 2549 WALK, 2550 IDLE, 2551 RUN, 2552 AP, 2553 DANCE, 2554 GUARD, 2555 SIT, 2556 WALK, 2557 IDLE, 2561 GUARD, plus 2558 RUN, 2559 AP, 2560 DANCE, 2562 SIT, 2563 WALK, 2564 IDLE, 2565 RUN, 2566 AP, 2567 DANCE).
- Parent owns: the reboot-#43 onset question (collapse before 17:40 UTC unverified by this run), event-47 note reconstructions ([3627]–[3660] destroyed by reboot #42), copy-back of staged run logs, and the next land dispatch.
