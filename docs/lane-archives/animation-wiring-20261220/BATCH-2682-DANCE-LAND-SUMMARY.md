# BATCH 2682 DANCE — LAND SUMMARY

**Verdict: LAND PASS**
**Batch:** 2682 DANCE (rotation: WALK -> RUN -> DANCE -> GUARD repeating)
**Chain:** 2678 DANCE -> 2679 GUARD -> 2680 WALK -> 2681 RUN -> **2682 DANCE** -> next 2683 GUARD
**Run:** 2026-11-24 ~08:12 CST autonomous-continue, animation-wiring LAND worker (firsthand, this session only)
**Lane home:** ~/workspace/mochiichao-work/western-heart-anims/

## 1. Duplicate guard (start + re-check before writing)

- Start check (~08:15 CST): no `BATCH-2682*` in lane home, /tmp, or goal hidden_files. (`parent-probe-2682.txt` / `parent-probe-2682a.txt` in hidden_files are the parent's gate probes, not batch land files — guard is for `BATCH-2682*` only, and none exists.)
- Re-check immediately before writing (~08:20 CST): no `BATCH-2682*` anywhere. Clear to land.

## 2. Gate probes (series animw-2682dance-land-gate)

- Gate-a (lane home root): `~/workspace/mochiichao-work/western-heart-anims/animw-2682dance-land-gate-a.txt` — create + append, rc=0, tail verified, 61 B, md5 `296e638d4fff32cde94ef20555df2ec7`
- Gate-b (goal hidden_files): `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2682dance-land-gate-b.txt` — create + append, rc=0, tail verified, 61 B, md5 `3b11110ae3d6849e1447d47e38466797`
- VM boot at end of run: btime 1795528234 (reboot 07:50:34 CST, unchanged through this run). No collapse in this session. Disk 76% used, 37G free.

## 3. Upstream re-verification (fresh, custom.github-api connector route)

- Script: `fetch_upstream_2682_land.py` (adapted from 2681: 2681->2682, RUN->DANCE, baseline 2680->2681)
- Correction made this run: the 2681 script's BASELINE constant still pointed at the 2680 fresh-upstream file (its docstring said "2680 baseline") — the pattern had drifted one step behind. Fixed in the 2682 script so the diff is genuinely vs the 2681 baseline. The fresh file md5 is identical across 2680/2681/2682, so the comparison result is unchanged by the fix.
- Fresh JSON: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2682_land_fresh_upstream.json` — md5 `624099ffcbf609e540dd7239aad7c87d`
- Baseline md5 `624099ff` — fresh file md5 matches the 2681 baseline exactly.
- 6 candidate dirs, 62/62 entries identical, 0 changed vs 2681 baseline.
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

- Script: `wh_batch2682_land_loader_check.mts` (adapted from 2681 RUN: header 2682 DANCE)
- Command: `bun wh_batch2682_land_loader_check.mts > wh_batch2682_land_loader_check.log 2>&1` — rc=0
- Log copied to `wh_batch2682_land_loader_fresh.log`; both 4,055 B, md5 `a6532035c22ecede5c64f6008fcdc6a0`
- Clips: 128, actions human-player: 88
- Dance mapping (expected, verified):
  `dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null`
- Spot-checks (as in 2681 RUN precedent):
  - `run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null`
  - `walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null`
  - `idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null`
  - `sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null`
  - `guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null`
  - `attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null`
  - `intro => null` (still unwired, no segment invented — pendingReason text unchanged)
  - `attack-kick => null | pendingReason: null`

## 5. Eye-check

- Preview `previews/b2-dance-lambada-36.png` viewed firsthand in this session.
- 337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`, PNG 640x640 RGBA.
- Frame 36 of the lambada loop: grey BVH stick-figure render (not the golden Quaternius mannequin of the run/walk previews) — one arm raised high, other arm extended out to the side, legs in a stepping split, torso upright. Reads as a dance. Eyes/pose sanity PASS, 1/1 viewed firsthand.
- Contrast: clearly distinct from walk (upright mid-stride), run (forward-leaning sprint), idle (standing, arms down, feet together), sit (hips low, knees bent), guard (both forearms raised in front of torso/face), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 6. Manifest + staging

- Manifest `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d` — matches the expected value from the 2675/2676/2677/2678/2679/2680/2681 runs, re-verified firsthand. No manifest edit.
- Manifest clip `cmu-dance-lambada`: source `staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, frames "1-72", verification `verified-direct-preview`.
- No repo touch, no PR.

## 7. Pages

- Fresh curl to `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/2682-pages-animw.txt` (kept in hidden_files so a reboot cannot wipe it): HTTP 404, 9,115 B, md5 `1eb970ce5a18bec7165f016df8238566` — matches expected (404 / 9,115 B / 1eb970ce). Standing blocker; no republish attempted — not this run's job.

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
- 2681 RUN — `f536926fcbad54f0f7daa14aa9d70156`
- All ten match the md5s given at dispatch (2681's own md5 first measured by this run — the 2681 file does not record its own md5).

## 9. Counts (own ls, lane home)

- BATCH-*.md total: 2,551 before this land, 2,552 after this land.
- BATCH-*-LAND-SUMMARY.md (LAND-only): 135 before this land, 136 after this land.
- Count note: both before-counts match the 2681 run's after-counts exactly (2,551 / 135) — no off-by-one this run.

## 10. Next batch

- Next: **2683 GUARD** (rotation continues WALK -> RUN -> DANCE -> GUARD). NOT started by this run.

## Frame note (recorded, NOT resolved by this run)

- The lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run did not touch that item, did not re-label or re-land any slot.
