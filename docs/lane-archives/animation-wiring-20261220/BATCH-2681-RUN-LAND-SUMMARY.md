# BATCH 2681 RUN — LAND SUMMARY

**Verdict: LAND PASS**
**Batch:** 2681 RUN (rotation: WALK -> RUN -> DANCE -> GUARD repeating)
**Chain:** 2677 RUN -> 2678 DANCE -> 2679 GUARD -> 2680 WALK -> **2681 RUN** -> next 2682 DANCE
**Run:** 2026-11-24 ~08:07 CST autonomous-continue, animation-wiring LAND worker (firsthand, this session only)
**Lane home:** ~/workspace/mochiichao-work/western-heart-anims/

## 1. Duplicate guard (start + re-check before writing)

- Start check (~08:08 CST): no `BATCH-2681*` in lane home, /tmp, or goal hidden_files.
- Re-check immediately before writing (~08:11 CST): no `BATCH-2681*` anywhere. Clear to land.

## 2. Gate probes (series animw-2681run-land-gate)

- Gate-a (lane home root): `~/workspace/mochiichao-work/western-heart-anims/animw-2681run-land-gate-a.txt` — create + append, rc=0, tail verified, 77 B, md5 `1254f326ad06730758f5b9c2a6879581`
- Gate-b (goal hidden_files): `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2681run-land-gate-b.txt` — create + append, rc=0, tail verified, 77 B, md5 `822ae6f25a6d37d2df9b64611501544f`
- VM boot at end of run: btime 1795528234 (reboot 07:50:34 CST, unchanged through this run). No collapse in this session. Disk 76% used, 37G free.

## 3. Upstream re-verification (fresh, custom.github-api connector route)

- Script: `fetch_upstream_2681_land.py` (adapted from 2680: 2680->2681, WALK->RUN, baseline 2679->2680)
- Fresh JSON: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2681_land_fresh_upstream.json` — md5 `624099ffcbf609e540dd7239aad7c87d`
- Baseline md5 `624099ff` — fresh file md5 matches the 2680 baseline exactly.
- 6 candidate dirs, 62/62 entries identical, 0 changed vs 2680 baseline.
  - AshLane-prototype/public/motion/ual: 5
  - cape-jones/3d-assets/animation/mocap-cmu: 15
  - cape-jones/3d-assets/animation/mocap-sit: 2
  - western-heart/anims/show/cape-jones: 13
  - western-heart/assets/free-pull-1/cmu-mocap/fighting: 16
  - western-heart/game/assets/anim/oss/community: 11
- Western-heart main head: `a1f53dc625df36df29bee35d6ab4315edb2a4f86` (2026-11-24T11:19:05Z, "Merge pull request #1857 ... Land preview-clips")
- Fresh-start main head: `9d97e90949c6fe49ffa09e1d58f1147c7fac8399` (2026-11-22T15:53:40Z, "Merge pull request #430 ... HANDOFF.md: repo pickup d")
- No pull, no repo touch.

## 4. Loader check (fresh for this run, bun)

- Script: `wh_batch2681_land_loader_check.mts` (adapted from 2677 RUN: header 2681 RUN)
- Command: `bun wh_batch2681_land_loader_check.mts > wh_batch2681_land_loader_check.log 2>&1` — rc=0
- Log copied to `wh_batch2681_land_loader_fresh.log`; both 4,055 B, md5 `a6532035c22ecede5c64f6008fcdc6a0`
- Clips: 128, actions human-player: 88
- Run mapping (expected, verified):
  `run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null`
- Spot-checks (as in 2677 RUN precedent):
  - `walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null`
  - `idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null`
  - `sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null`
  - `guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null`
  - `dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null`
  - `attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null`
  - `intro => null` (still unwired, no segment invented — pendingReason text unchanged)
  - `attack-kick => null | pendingReason: null`

## 5. Eye-check

- Preview `previews/run.png` viewed firsthand in this session.
- 375,270 B, md5 `448f38ba530accb837cbf80d920beece`, PNG 640x640 RGBA.
- Frame 0-16 sprint loop: golden/orange rigged mannequin in a forward-leaning sprint, one leg extended back and one forward, arms pumping, torso pitched forward — reads as a run. Eyes/pose sanity PASS, 1/1 viewed firsthand.
- Contrast: clearly distinct from walk (upright mid-stride), idle (standing, arms down, feet together), sit (hips low, knees bent), guard (both forearms raised in front of torso/face), dance (one arm raised high, stepping split), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 6. Manifest + staging

- Manifest `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d` — matches the expected value from the 2675/2676/2677/2678/2679/2680 runs, re-verified firsthand. No manifest edit.
- Manifest clip `quat-run`: source `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, frames "0-16", verification `verified-direct-preview`.
- No repo touch, no PR.

## 7. Pages

- Fresh curl to `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/2681-pages-animw.txt` (kept in hidden_files so a reboot cannot wipe it): HTTP 404, 9,115 B, md5 `1eb970ce5a18bec7165f016df8238566` — matches expected (404 / 9,115 B / 1eb970ce). Standing blocker; no republish attempted — not this run's job.

## 8. Prior lands re-verified (firsthand md5s, this session)

- 2672 WALK — `c7606607c3215e404a7ed0cc4184f6c0`
- 2673 RUN — `0c76f10bfade4391fa842948b07b4cec`
- 2674 DANCE — `e438227ff19d1ec5f80e930cedc9952b`
- 2675 GUARD — `975001b3862692256c60e0e5875f041b`
- 2676 WALK — `e3b1966349aef31da9c148d46a24147b`
- 2677 RUN — `fc7c4c7e549d7d075cdf3afb0a3e8ea2`
- 2678 DANCE — `b8fea5c4e671cd5f3b440076f83d2869`
- 2679 GUARD — `58534ae1b491bb5b8b6f4999b725edb5`
- 2680 WALK — `a5b23e6b0189fdad6f237e4884481426`
- All nine match the md5s given at dispatch.

## 9. Counts (own ls, lane home)

- BATCH-*.md total: 2,550 before this land, 2,551 after this land.
- BATCH-*-LAND-SUMMARY.md (LAND-only): 134 before this land, 135 after this land.
- Count note: both before-counts match the 2680 run's after-counts exactly (2,550 / 134) — no off-by-one this run.

## 10. Next batch

- Next: **2682 DANCE** (rotation continues WALK -> RUN -> DANCE -> GUARD). NOT started by this run.

## Frame note (recorded, NOT resolved by this run)

- The lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run did not touch that item, did not re-label or re-land any slot.
