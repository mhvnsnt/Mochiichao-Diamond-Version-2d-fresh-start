# BATCH 2684 WALK — LAND SUMMARY

**Verdict: LAND PASS**
**Batch:** 2684 WALK (rotation: WALK -> RUN -> DANCE -> GUARD repeating)
**Chain:** 2680 WALK -> 2681 RUN -> 2682 DANCE -> 2683 GUARD -> **2684 WALK** -> next 2685 RUN
**Run:** 2026-11-24 ~10:00 CST autonomous-continue, animation-wiring LAND worker (firsthand, this session only)
**Lane home:** ~/workspace/mochiichao-work/western-heart-anims/

## 1. Duplicate guard (start + re-check before writing)

- Start check (~09:58 CST): no `BATCH-2684*` in lane home, /tmp, or goal hidden_files.
- Re-check immediately before writing (~10:01 CST): no `BATCH-2684*` anywhere. Clear to land.
- Last landed verified present: `BATCH-2683-GUARD-LAND-SUMMARY.md` (09:52 CST run).

## 2. Gate probes (series animw-2684)

- Gate-a (lane home): `~/workspace/mochiichao-work/western-heart-anims/animw-2684a.txt` — create + append, rc=0, tails verified, 65 B, md5 `60861e37bd25137713b8a63472b086aa`
- Gate-b (goal hidden_files): `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2684b.txt` — create + append, rc=0, tails verified, 65 B, md5 `bc420a6b93c8de76727f6d14b46c3fdc`
- No collapse in this session. Both paths FULL-OK firsthand. VM boot btime 1795535209 (reboot #57, 09:46:49 CST, unchanged through this run). Disk 76% used, 37G free.

## 3. Upstream re-verification (fresh, custom.github-api connector route)

- Script: `fetch_upstream_2684_land.py` (adapted from 2682: 2682->2684, DANCE->WALK, baseline 2682 — 2683 did no upstream fetch)
- Fresh JSON: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2684_land_fresh_upstream.json` — md5 `624099ffcbf609e540dd7239aad7c87d`
- Baseline md5 `624099ff` — fresh file md5 matches the 2682 baseline exactly.
- 6 candidate dirs, 62/62 entries identical, 0 changed vs 2682 baseline.
  - AshLane-prototype/public/motion/ual: 5
  - cape-jones/3d-assets/animation/mocap-cmu: 15
  - cape-jones/3d-assets/animation/mocap-sit: 2
  - western-heart/anims/show/cape-jones: 13
  - western-heart/assets/free-pull-1/cmu-mocap/fighting: 16
  - western-heart/game/assets/anim/oss/community: 11
- Western-heart main head: `a1f53dc625df36df29bee35d6ab4315edb2a4f86` (2026-11-24T11:19:05Z, "Merge pull request #1857 ... Land preview-clips") — unchanged since 2680.
- Fresh-start main head: `9d97e90949c6fe49ffa09e1d58f1147c7fac8399` (2026-11-22T15:53:40Z, "Merge pull request #430 ... HANDOFF.md: repo pickup d") — unchanged.
- No new candidate material, no pull, no repo touch.

## 4. Loader check (fresh for this run, bun)

- Script: `wh_batch2684_land_loader_check.mts` (adapted from 2680 WALK: header 2684 WALK)
- Command: `bun wh_batch2684_land_loader_check.mts > wh_batch2684_land_loader_fresh.log 2>&1` — rc=0
- Log copied to `wh_batch2684_land_loader_check.log`; both 4,055 B, md5 `732d6bdb523170196682fb2177e7170c` (same as 2680's log — same output, no batch number printed)
- Clips: 128, actions human-player: 88
- Walk mapping (expected, verified):
  `walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null`
- Spot-checks (as in 2680 WALK precedent):
  - `run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null`
  - `idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null`
  - `sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null`
  - `guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null`
  - `dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null`
  - `attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null`
  - `intro => null` (still unwired, no segment invented — pendingReason text unchanged)
  - `attack-kick => null | pendingReason: null`

## 5. Eye-check

- Preview `previews/walk.png` viewed firsthand in this session.
- 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, PNG 640x640 RGBA.
- Frame 0-32 walk loop: golden/orange rigged mannequin mid-stride, one leg forward and one back, arms relaxed at the sides, torso upright — reads as a walk. Eyes/pose sanity PASS, 1/1 viewed firsthand.
- Contrast: clearly distinct from run (forward-leaning sprint), idle (standing, arms down, feet together), sit (hips low, knees bent), guard (both forearms raised in front of torso/face), dance (one arm raised high, stepping split), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 6. Manifest + staging

- Manifest `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d` — matches the expected value from the 2680/2681/2682/2683 runs, re-verified firsthand. No manifest edit.
- Loader `wiring-loader.ts`: 10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9` — matches expected value. No loader edit.
- Manifest clip `quat-walk`: source `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, frames "0-32", verification `verified-direct-preview`.
- No repo touch, no PR, no push, no work-clone git changes, no src/assets changes. Local staging only.

## 7. Pages

- Fresh curl to `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/2684-pages-animw.txt` (kept in hidden_files so a reboot cannot wipe it): HTTP 404, 9,115 B, md5 `1eb970ce5a18bec7165f016df8238566` — matches expected (404 / 9,115 B / 1eb970ce). Standing blocker; no republish attempted — not this run's job.

## 8. Prior lands re-verified (firsthand md5s, this session)

- 2680 WALK — `a5b23e6b0189fdad6f237e4884481426`
- 2681 RUN — `f536926fcbad54f0f7daa14aa9d70156`
- 2682 DANCE — `84918e7197d2cc141f6f74447d2c0161`
- 2683 GUARD — `4726bb7ec9128b525a2fb9da1e2ecc15`
- All four present firsthand.

## 9. Counts (own ls, lane home)

- BATCH-*.md total: 2,553 before this land, 2,554 after this land.
- BATCH-*-LAND-SUMMARY.md (LAND-only): 137 before this land, 138 after this land.
- Count note: both before-counts match the 2683 run's after-counts exactly (2,553 / 137) — no off-by-one this run.

## 10. Next batch

- Next: **2685 RUN** (rotation continues WALK -> RUN -> DANCE -> GUARD). NOT started by this run.

## Frame note (recorded, NOT resolved by this run)

- The lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run did not touch that item, did not re-label or re-land any slot.
