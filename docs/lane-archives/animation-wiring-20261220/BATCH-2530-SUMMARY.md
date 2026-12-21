# BATCH 2530 — RUN — LAND SUMMARY (LANDED — collapse event 47 cleared)

- Batch: 2530 RUN
- Verdict: PASS, LANDED on home
- Run time: Fri 2026-11-20 ~09:44–09:46 CST / 15:44–15:46 UTC
- Rotation (7-cycle): ...2528 WALK -> 2529 IDLE -> 2530 RUN -> 2531 ATTACK-PUNCH -> 2532 DANCE -> 2533 GUARD -> 2534 SIT -> 2535 WALK
- Adjudication: this run verifies **2537 RUN — first home landing, 481st home / 510th consecutive**. Label slot 2530 RUN already landed via the 2526 file (474th home / 503rd consecutive); 2537 RUN is the earliest unlanded RUN slot. Do NOT read this file as 2530 RUN landed.

## Collapse event 47 — CLEARED (firsthand, this run)

- Clearance via VM reboot #42: boot Nov 20 15:40:43 UTC (btime 1795189243, uptime 1 min at 15:41 UTC). Event-47 block ~1h44m (onset ~07:57 CST / 13:57 UTC → clearance ~09:41 CST / 15:41 UTC).
- Parent gate firsthand: probes 3666+3667 FULL-OK (15:41:55 UTC) + probes 3668+3669 FULL-OK (15:42:14 UTC) + bulk HF/parent-bulk-3669.txt 5,430 B md5 d906d8ccfb4e20e6dfa6ef16067c6173.
- My gate probes firsthand this run (named 2530a/b, 15:44:51 UTC): /tmp create+append rc=0; home-root create+append rc=0; hidden_files create rc=0 + append to parent-probe-1825.txt rc=0 (tail verified "probe-2530a append"); western-heart-anims create rc=0. All paths FULL-OK.
- Reboot #42 wiped /tmp: all event-47 /tmp check files (2530/2531/2532/2534/2535 summaries), worker run logs, and the parent's /tmp event-47 note file (notes [3627]–[3660]) are gone. This run re-verified everything from sources; nothing was copied back blindly.

## Duplicate guard (firsthand)

- Before writing: `ls WH/BATCH-2530*` — no such file on home; home BATCH-*-SUMMARY.md count 2,393 (unchanged from the event-47 checks); newest home summary by mtime still BATCH-2529-SUMMARY.md. No duplicate; proceeded.
- 2533 home file (BATCH-2533-SUMMARY.md, 6,843 B, md5 7103d5c8) intact — slot 2533 GUARD already landed, not re-landed here.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: HF/wh_batch2530_run_check_run.py (written by hand from the 2533 script; home outputs). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: HF/wh_batch2530_run_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: per-entry content (name/sha/size/type) IDENTICAL to the 2533 baseline (HF/wh_batch2533_guard_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`) on all 6 dirs — fresh file byte-identical to baseline. No dir required a retry.

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to the parent-verified value.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): 58 files / 115,629,453 B — matches manifest exactly.
- previews/: 205 .png files — matches manifest.
- Clips checked 127, missing staged_path 0, missing preview 0.
- action_vocabulary list len 83 — matches the parent-verified value.
- pending_not_wired 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose), batch4_not_wired 1 (A_TPose UAL2).
- Staged quat-run glTF: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423` — matches the manifest bytes exactly.
- RUN clips in the manifest (2): quat-run — Sprint_Loop, frames 0-16, 2,459,987 B, preview previews/run.png, verification verified-direct-preview; cj-run-02-03 — 02_03 (cape-jones motion), frames 1-174, 135,012 B, preview previews/b5-run-0203-88-side.png, verification verified-direct-preview.

## Loader check (firsthand)

- Script: HF/wh_batch2530_run_loader_check.mts (written by hand from the 2528 walk loader harness). Run with bun (/opt/hatch-image/bin/bun). Exit 0.
- run => clip id `quat-run`, clip_name `Sprint_Loop`, frames `0-16`, bytes 2459987, verification `verified-direct-preview`, preview `previews/run.png`, license `CC0 1.0 (Quaternius Universal Animation Library, free standard set)`, staged_path `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, retarget pending (WH-Canonical-22).
- pendingReason run => null.
- actions human-player vocab size: 83.

## Eye-check (firsthand)

- previews/run.png (375,270 B, md5 `448f38ba530accb837cbf80d920beece`) viewed directly: an orange mannequin figure on a light-grey ground plane against a dark-grey background, viewed from a three-quarter front angle. The figure is clearly mid-sprint: torso leaning forward, one leg extended forward with the foot planted ahead, the other leg trailing behind with the foot lifted off the ground, arms pumping at the sides. White/grey joint spheres and a rigging rod are visible at the feet (Blender rig preview).
- Judgement: unambiguously **RUN** — not walk (forward lean, sprint posture, trailing foot airborne), not idle (feet apart, mid-stride, leaning), not sit (standing, legs extended), not guard, dance, or attack-punch (no raised guard, no strike pose, no dance posture). Matches the settled RUN anchor md5 `448f38ba`.

## GitHub state (firsthand, curl)

- Main head: `76adf22da68cbbcc081406d88465a8e1ec7d85aa` — "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113", 2026-11-13T16:43:40Z. Unchanged.
- Repo pushed_at: 2026-11-20T13:50:34Z; default branch main.
- Open PRs (14): 429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47. No merges.
- Pages site: HTTP 404, 9,115 B, no JS asset. Still down/unpublished.

## Landing status

- **LANDED.** This summary was written to home as `~/workspace/mochiichao-work/western-heart-anims/BATCH-2530-SUMMARY.md` and verified firsthand after the copy (file present on home, size + md5 match — see verification below).
- Home BATCH-*-SUMMARY.md count: 2,393 → 2,394.
- Slot verified: **2537 RUN, first home landing, 481st home / 510th consecutive.**

## Files produced this run

- WH/BATCH-2530-SUMMARY.md (this file — LANDED)
- HF/wh_batch2530_run_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- HF/wh_batch2530_run_check_run.py
- HF/wh_batch2530_run_loader_check.mts
- HF/probe-2530a.txt (gate probe, home create rc=0)
- /tmp/probe-2530a.txt (gate probe, /tmp create+append rc=0)
- ~/probe-2530b.txt (gate probe, home-root create+append rc=0)
- WH/probe-2530b.txt (gate probe, western-heart-anims create rc=0)

## Next

- Next land dispatch after this one: 2531 ATTACK-PUNCH re-run + land (predicted adjudication 2517 AP, first home landing, 482nd home / 511th consecutive — label slot 2531 AP already landed via the 2545 file).
- Re-land queue after this landing: 30 slots owed (2531-label run lands 2517 AP next; then 2524 AP, 2525 DANCE, 2532 DANCE, 2538 AP, 2540 GUARD, 2541 SIT, 2545 AP, 2546 DANCE, 2547 GUARD, 2548 SIT, 2549 WALK, 2550 IDLE, 2551 RUN, 2552 AP, 2553 DANCE, 2554 GUARD, 2555 SIT, 2556 WALK, 2557 IDLE, 2561 GUARD, plus 2558 RUN, 2559 AP, 2560 DANCE, 2562 SIT, 2563 WALK, 2564 IDLE, 2565 RUN, 2566 AP, 2567 DANCE — the last nine never verified in the parent's frame).
- Parent owns: event-47 note reconstructions ([3627]–[3660] destroyed by reboot #42), copy-back of staged run logs, and the next land dispatch.
