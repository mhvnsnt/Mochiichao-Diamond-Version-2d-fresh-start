# BATCH 2679 GUARD — LAND SUMMARY

**Verdict: LAND PASS**
**Batch:** 2679 GUARD (rotation: WALK -> RUN -> DANCE -> GUARD repeating)
**Chain:** 2675 GUARD -> 2676 WALK -> 2677 RUN -> 2678 DANCE -> **2679 GUARD** -> next 2680 WALK
**Run:** 2026-11-24 ~07:55 CST autonomous-continue, animation-wiring LAND worker (firsthand, this session only)
**Lane home:** ~/workspace/mochiichao-work/western-heart-anims/

## 1. Duplicate guard (start + re-check before writing)

- Start check (~07:56 CST): no `BATCH-2679*` in lane home, /tmp, or goal hidden_files (only the parent probe file `parent-probe-2679.txt` in hidden_files).
- Re-check immediately before writing (~07:59 CST): no `BATCH-2679*` anywhere. Clear to land.
- Prior attempt note: the ~06:25 CST 2679 GUARD attempt reported a write collapse and landed nothing — verified firsthand: no land file existed at either check.

## 2. Gate probes (series animw-2679guard-land-gate)

- Gate-a (goal hidden_files): `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2679guard-land-gate-a.txt` — create + append, rc=0, tail verified, 77 B, md5 `fa5335a6bad8d330da948c292d61e2d9`
- Gate-b (lane home root): `~/workspace/mochiichao-work/western-heart-anims/animw-2679guard-land-gate-b.txt` — create + append, rc=0, tail verified, 77 B, md5 `feed8911a735e1132e70a1214f135aaf`
- VM boot at end of run: btime 1795528234 (reboot 07:50:34 CST, unchanged through this run). No collapse in this session.

## 3. Upstream re-verification (fresh, custom.github-api connector route)

- Script: `fetch_upstream_2679_land.py` (adapted from 2678: 2678->2679, DANCE->GUARD, baseline 2677->2678)
- Fresh JSON: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2679_land_fresh_upstream.json` — md5 `624099ffcbf609e540dd7239aad7c87d`
- Baseline md5 `624099ff` — fresh file md5 matches the 2678 baseline exactly.
- 6 candidate dirs, 62/62 entries identical, 0 changed vs 2678 baseline.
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

- Script: `wh_batch2679_land_loader_check.mts` (adapted from 2678: header 2679 GUARD, "Resolves guard", guard moved first, no duplicate guard entry)
- Command: `bun wh_batch2679_land_loader_check.mts > wh_batch2679_land_loader_fresh.log 2>&1` — rc=0
- Log copied to `wh_batch2679_land_loader_check.log`; both 4,055 B, md5 `55e3cb9d2a41bbf408b6fdb5a75eaf43`
- Clips: 128, actions human-player: 88
- Guard mapping (expected, verified):
  `guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh | pendingReason: null`
- Spot-checks (as in 2675 GUARD precedent):
  - `dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null`
  - `run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null`
  - `walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null`
  - `idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null`
  - `sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null`
  - `attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null`
  - `intro => null` (still unwired, no segment invented — pendingReason text unchanged)
  - `attack-kick => null | pendingReason: null`

## 5. Eye-check

- Preview `previews/b2-guard-1317-3236.png` viewed firsthand in this session.
- 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`, PNG 640x640 RGBA.
- md5 `572dbcce` matches the md5 recorded for this same preview in the prior GUARD land eye-check (2675). Frame 3236 mid-guard of the 3176-3296 trim: gray FK stick-figure mannequin, feet planted in a staggered fighting stance, both forearms raised up in front of the torso/face in a guard, torso upright — reads as a boxing guard hold. Eyes/pose sanity PASS, 1/1 viewed firsthand.
- Contrast: clearly distinct from walk (upright mid-stride, arms relaxed), run (forward-leaning sprint), idle (standing, arms down), sit (hips low, knees bent), dance (one arm raised high, stepping split), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 6. Manifest + staging

- Manifest `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d` — matches the expected value from the 2675/2676/2677/2678 runs, re-verified firsthand. No manifest edit.
- Manifest clip `cmu-guard-13-17`: source `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, frames "3176-3296 TRIM (preview 3236)", verification `verified-direct-preview`.
- On-disk staged BVH: 3,675,245 B, md5 `808fb346d6bdf8bc2f29394283519d45` — byte count matches the 2675 GUARD record exactly.
- No repo touch, no PR.

## 7. Pages

- Fresh curl to `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/2679-pages-animw.txt` (kept in hidden_files so a reboot cannot wipe it): HTTP 404, 9,115 B, md5 `1eb970ce5a18bec7165f016df8238566` — matches expected (404 / 9,115 B / 1eb970ce). Standing blocker; no republish attempted — not this run's job.

## 8. Prior lands re-verified (firsthand md5s, this session)

- 2672 WALK — `c7606607c3215e404a7ed0cc4184f6c0`
- 2673 RUN — `0c76f10bfade4391fa842948b07b4cec`
- 2674 DANCE — `e438227ff19d1ec5f80e930cedc9952b`
- 2675 GUARD — `975001b3862692256c60e0e5875f041b`
- 2676 WALK — `e3b1966349aef31da9c148d46a24147b`
- 2677 RUN — `fc7c4c7e549d7d075cdf3afb0a3e8ea2`
- 2678 DANCE — `b8fea5c4e671cd5f3b440076f83d2869`
- All seven match the md5s given at dispatch.

## 9. Counts (own ls, lane home)

- BATCH-*.md total: 2,548 before this land, 2,549 after this land.
- BATCH-*-LAND-SUMMARY.md (LAND-only): 132 before this land, 133 after this land.
- Count note: the 2678 run reported 131 LAND-only after its land; this run counts 132 distinct numeric LAND files before this land with the highest still 2678 and no duplicates — the 2678 count was off by one for an unknown reason. Recorded, not resolved by this run.

## 10. Next batch

- Next: **2680 WALK** (rotation continues WALK -> RUN -> DANCE -> GUARD). NOT started by this run.

## Frame note (recorded, NOT resolved by this run)

- The lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run did not touch that item, did not re-label or re-land any slot.
