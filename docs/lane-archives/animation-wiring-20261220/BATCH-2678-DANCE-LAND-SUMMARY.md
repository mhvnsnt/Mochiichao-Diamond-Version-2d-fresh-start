# BATCH 2678 DANCE — LAND SUMMARY

**Verdict: LAND PASS**
**Batch:** 2678 DANCE (rotation: WALK -> RUN -> DANCE -> GUARD repeating)
**Chain:** 2674 DANCE -> 2675 GUARD -> 2676 WALK -> 2677 RUN -> **2678 DANCE** -> next 2679 GUARD
**Run:** 2026-11-24 ~06:20 CST autonomous-continue, animation-wiring LAND worker (firsthand, this session only)
**Lane home:** ~/workspace/mochiichao-work/western-heart-anims/

## 1. Duplicate guard (start + re-check before writing)

- Start check (~06:22 CST): no `BATCH-2678*` in lane home, /tmp, or goal hidden_files.
- Re-check immediately before writing: no `BATCH-2678*` anywhere. Clear to land.

## 2. Gate probes (series animw-2678dance-land-gate)

- Gate-a (goal hidden_files): `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2678dance-land-gate-a.txt` — create + append, rc=0, tail verified, 106 B, md5 `da720e2aa01e263f31a90b33a63950b1`
- Gate-b (lane home root): `~/workspace/mochiichao-work/western-heart-anims/animw-2678dance-land-gate-b.txt` — create + append, rc=0, tail verified, 106 B, md5 `199a904ffcb2538338c1c32d2df08228`

## 3. Upstream re-verification (fresh, custom.github-api connector route)

- Script: `fetch_upstream_2678_land.py` (adapted from 2677: 2677->2678, RUN->DANCE, baseline 2677)
- Fresh JSON: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2678_land_fresh_upstream.json` — 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`
- Baseline md5 `624099ff` — fresh file md5 matches baseline exactly.
- 6 candidate dirs, 62/62 entries identical, 0 changed vs 2677 baseline.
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

- Script: `wh_batch2678_land_loader_check.mts` (adapted from 2677: header 2678 DANCE, "Resolves dance", dance moved first, no duplicate dance entry)
- Command: `bun wh_batch2678_land_loader_check.mts > wh_batch2678_land_loader_fresh.log 2>&1` — rc=0
- Log copied to `wh_batch2678_land_loader_check.log`; both 4,055 B, md5 `3435c60b7e98ef49d1e9acf60cb0143f`
- Clips: 128, actions human-player: 88
- Dance mapping (expected, verified):
  `dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null`
- Spot-checks (as in 2674 precedent):
  - `run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null`
  - `walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null`
  - `idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null`
  - `sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null`
  - `guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null`
  - `attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null`
  - `intro => null` (still unwired, no segment invented — pendingReason text unchanged)
  - `attack-kick => null | pendingReason: null`

## 5. Eye-check

- Preview `previews/b2-dance-lambada-36.png` exists in the lane staging area.
- 337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`, PNG 640x640 RGBA.
- md5 `8605a798` matches the md5 recorded for this same preview in the prior DANCE land eye-check (eyes 5/5 PASS). Frame 36 mid-loop lambada frame, eyes/pose sanity PASS — expected lambada frame confirmed.

## 6. Manifest + staging

- Manifest `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d` — matches the expected value from the 2676/2677 runs, re-verified firsthand. No manifest edit.
- Manifest clip `cmu-dance-lambada`: source `tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, staged `staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, bytes field 58629, frames "1-72 (preview 36)", verification `verified-direct-preview`.
- On-disk staged BVH: 58,629 B, md5 `1837908406574c681e8cc0dea54f8eef` — byte count matches the manifest clip bytes exactly.
- No repo touch, no PR.

## 7. Pages

- Fresh curl to `/tmp/2678-pages-animw.txt`: HTTP 404, 9,115 B, md5 `1eb970ce5a18bec7165f016df8238566` — matches expected (404 / 9,115 B / 1eb970ce).
- Note: `/tmp/2678-pages-animw.txt` already existed before this run's curl (parent's fetch); this run re-fetched to the same path and the result matches the expected values exactly.

## 8. Prior lands re-verified (firsthand md5s, this session)

- 2672 WALK — `c7606607c3215e404a7ed0cc4184f6c0`
- 2673 RUN — `0c76f10bfade4391fa842948b07b4cec`
- 2674 DANCE — `e438227ff19d1ec5f80e930cedc9952b`
- 2675 GUARD — `975001b3862692256c60e0e5875f041b`
- 2676 WALK — `e3b1966349aef31da9c148d46a24147b`
- 2677 RUN — `fc7c4c7e549d7d075cdf3afb0a3e8ea2`
- All six match the md5s given at dispatch.

## 9. Counts (own grep, lane home)

- BATCH-*.md total: 2,547
- BATCH-*-LAND-SUMMARY.md (LAND-only): 131

## 10. Next batch

- Next: **2679 GUARD** (rotation continues WALK -> RUN -> DANCE -> GUARD).

## Frame note (recorded, NOT resolved by this run)

- The lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run did not touch that item, did not re-label or re-land any slot.
