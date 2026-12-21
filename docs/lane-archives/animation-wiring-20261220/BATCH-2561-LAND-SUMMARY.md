# BATCH 2561 — WALK — LAND SUMMARY

- Batch: 2561 WALK (SETTLED label; rotation ... 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE -> 2559 GUARD -> 2560 SIT -> 2561 WALK, confirmed by the landed home files BATCH-2568-SUMMARY.md WALK, BATCH-2569-SUMMARY.md IDLE, BATCH-2570-SUMMARY.md RUN).
- LABEL NOTE (recorded): the known parallel frame (pure 7-cycle, 2556 WALK / 2557 IDLE / 2558 RUN / 2559 ATTACK-PUNCH / 2560 DANCE / 2561 GUARD) is preserved, not merged; no ordinals were re-numbered to fit it. The WALK loader/eye evidence below reproduces the 2542/2549 WALK baselines exactly (quat-walk / Walk_Loop / frames 0-32, walk.png md5 2cadfb9a), so no label switch was needed.
- Run start: 2026-11-21 05:42 CST / 11:42 UTC. Run end (land): 2026-11-21 05:43 CST / 11:43 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #50. Boot Nov 21 11:08 UTC (reboot #50), unchanged at end of run. Disk 76% used / 37G free at start and end. No new collapse during this run.
- Prior batch: 2560 SIT LANDED immediately before this dispatch — BATCH-2560-LAND-SUMMARY.md, 9,871 B, md5 42bcb1d39e2b1d1d0ac2a6e98e7a32d2, head "# BATCH 2560 — SIT — LAND SUMMARY". Home BATCH-*-SUMMARY.md count 2,424 before this land -> 2,425 after.

## 1. Gate probes (worker series 2561a/b, firsthand, ~11:42 UTC)
- Home-root create + append: ~/probe-2561a.txt — rc=0 / rc=0, tail verified ("probe-2561a home-root 2026-11-21T11:42:36Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-2561a and .probe-2561a-lane — rc=0 / rc=0 each, tails verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-2561b — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2561.txt — exactly 5,500 B, rc=0, md5 8c52f0aa8553e8862e198f7a911d2ef0, verified ON DISK with `ls -la` + `md5sum` AFTER the final write and re-verified immediately before landing (same size + md5). Real file on disk, not a memory-only value.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Parent probes 0527a/b FULL-OK + 5,500 B bulk md5 23350b3e corroborate the clearance.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~11:43 UTC)
- Fresh fetch script: /tmp/batch2561_fetch_upstream.py (written fresh for this run). Fresh upstream JSON saved to hidden_files/wh_batch2561_land_fresh_upstream.json — 65,644 B, md5 b8a5590b8c2d8615159de01c1221df50 (byte-identical to the 2560 baseline file).
- Western-heart main head: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1, 2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)". CONFIRMED identical to the 2560 baseline (no correction needed).
- Open PRs: 43, identical list to baseline: 182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803.
- 6 animation dirs, normalized comparison (name/sha/size/type per entry) vs 2560 baseline hidden_files/wh_batch2560_land_fresh_upstream.json: ALL 6 IDENTICAL, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (staging 41 files / 69,784,272 B; staging-cape-jones 15 files / 37,930,757 B; staging-ual2 2 files / 7,914,424 B).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change.
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B (matches the manifest bytes for quat-walk).

## 4. Loader check (firsthand, bun, exit 0)
- Script: /tmp/wh_batch2561_land_loader_check.mts (written fresh for this run; run from a copy in the lane home, removed after the run). Log: /tmp/wh_batch2561_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2560 exactly):
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null; attack-kick => null.
  - pendingReason attack-punch => null; pendingReason attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride: one leg forward extended, one leg back, arms swinging at the sides, torso upright, no airborne lean. Reproduces the WALK baseline exactly (md5 matches the parent-verified baseline).
- previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS. Orange mannequin mid-stride, upright formal walk: one leg forward, one back, arms at the sides, head level.
- previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin walking with both arms raised forward at chest height as if carrying something, legs in mid-stride (one forward, one back).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin in a hunched zombie shamble: head bowed forward, arms held forward/down, legs in a wide staggered stride, one foot forward one back.
- previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey stick figure, side view, mid-stride walk: one leg forward, one back, torso upright. Consistent with the cj-walk-02-01 manifest note (mid-stride, frame 173).
- previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS. Grey stick figure, side view, mid-stride walk: one leg forward, one back, torso upright. Consistent with the cj-walk-07-01 manifest note (frame 159).
- Contrast check (firsthand): previews/run.png (md5 448f38ba530accb837cbf80d920beece) shows the orange mannequin leaning hard forward, torso pitched, one knee driven up high, trailing leg extended back — an airborne sprint lean, clearly distinct from walk's upright stride. previews/idle.png (md5 7805f8f2dfd9ce1098ca8c436e633457) shows the orange mannequin standing upright, legs straight together, arms at its sides, both feet on the ground — standing still, clearly distinct from walk's stride. previews/sit.png (md5 e2b5b39e92410ad78d3176a8ed98d044) is seated, distinct from all walk previews.
- WALK-family eye-check: 6/6 manifest clip previews PASS (4 Quaternius/UAL2 orange-mannequin + 2 cape-jones/CMU stick renders).

## 6. Landing
- Pre-land duplicate check (~11:43 UTC): no BATCH-2561-LAND-SUMMARY.md and no BATCH-2561-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2561-LAND-SUMMARY.md on home (this file). Size + md5 + head verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,424 -> 2,425.

## 7. End probes + boot check
- End probe appends (worker series 2561a/b): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 21 11:08 UTC (reboot #50) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2562 IDLE (settled rotation: 2561 WALK -> 2562 IDLE). Re-land queue after this landing: 2562-2567 owed land runs.
