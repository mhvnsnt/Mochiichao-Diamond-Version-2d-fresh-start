# BATCH 2558 — DANCE — LAND SUMMARY

- Batch: 2558 DANCE (SETTLED label; the workers' offset-cycle label RUN for 2558 is WRONG, adjudicated 2026-11-20 ~23:49 CST — the offset cycle predicts 2568 GUARD, contradicted by the landed BATCH-2568-SUMMARY.md WALK. This run lands 2558 DANCE only.)
- Rotation context (settled): ... 2554 GUARD -> 2555 SIT -> 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE.
- Run start: 2026-11-21 05:32 CST / 11:32 UTC. Run end (land): 2026-11-21 05:34 CST / 11:34 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #50. Boot Nov 21 11:08 UTC (reboot #50), unchanged at end of run. Disk 76% used / 37G free at start. No new collapse during this run.
- Prior batch: 2557 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2557-LAND-SUMMARY.md, 16,099 B, md5 a10af0c9b85cdae6c181478e535cd710. Home BATCH-*-SUMMARY.md count 2,421 before this land -> 2,422 after.

## 1. Gate probes (worker series 2558a, firsthand, ~11:32 UTC)
- Home-root create + append: ~/worker-probe-2558a.txt — rc=0 / rc=0, tail verified ("2558a gate append 2026-11-21T11:32:48Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2558a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2558a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2558.txt — exactly 5,500 B, rc=0, md5 4debfb3ef259ae53a56b382c1b51bc80 (measured AFTER the final write; first write landed at 5,499 B and was re-written to the exact 5,500 B spec, then re-measured).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Parent probes 0527a/b FULL-OK + 5,500 B bulk md5 23350b3e corroborate the clearance.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~11:33 UTC)
- Fresh fetch script: /tmp/gh2558.py (same 6-dir pattern as 2557). Fresh upstream JSON saved to hidden_files/wh_batch2558_land_fresh_upstream.json — 65,644 B, md5 b8a5590b8c2d8615159de01c1221df50.
- Western-heart main head: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1, 2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)". CONFIRMED identical to the 2557 baseline (no correction needed).
- Open PRs: 43, identical list to baseline: 182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803.
- 6 animation dirs, normalized comparison (name/sha/size/type per entry) vs 2557 baseline hidden_files/wh_batch2557_land_fresh_upstream.json: ALL 6 IDENTICAL, 0 differences.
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
- Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh — 58,629 B, md5 1837908406574c681e8cc0dea54f8eef, matches the manifest entry for cmu-dance-lambada.

## 4. Loader check (firsthand, bun, exit 0)
- Script: /tmp/wh_batch2558_land_loader_check.mts (recreated from the 2557 pattern; /tmp scripts were wiped by reboot #50). Log: /tmp/wh_batch2558_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2557 exactly):
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - intro => null; attack-kick => null.
  - pendingReason attack-punch => null; pendingReason attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey stick figure, one arm raised high, other arm out to the side, legs in a stepping pose: a dance step, clearly distinct from walk/idle/sit/guard/run/attack-punch. Matches the DANCE baseline.
- previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS. Orange humanoid figure, head bowed, arms bent with fists near waist/chest, knees bent in a groove: a dance pose, distinct from the other families.
- previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Same orange figure mid-groove, fists at waist height, knees bent; a different frame from the 0_75 render (arm positions differ).
- previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Same figure, arms extended slightly further outward, same dance groove; visibly a later frame than 0_25.
- previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. Two-panel FK stick render titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)", front (x-y) and side (z-y): articulated stick figure with arms raised/asymmetric and legs in a wide stance — a dance-window pose, distinct from the other families' renders.
- DANCE-family eye-check: 5/5 PASS.

## 6. Landing
- Pre-land duplicate check (~11:33 UTC): no BATCH-2558-LAND-SUMMARY.md and no BATCH-2558-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2558-LAND-SUMMARY.md (this file).
- Home BATCH-*-SUMMARY.md count: 2,421 -> 2,422 (verified after write; see section 7).

## 7. End probes + boot check
- End probe appends (worker series 2558b) re-run ~11:34 UTC: home-root rc=0, lane-home rc=0, goal hidden_files rc=0; tails verified ("2558b end append 2026-11-21T11:34:23Z" on all three paths).
- `who -b`: system boot Nov 21 11:08 UTC — UNCHANGED (reboot #50). Disk 76% / 37G free at end. Bulk file re-measured: md5 4debfb3ef259ae53a56b382c1b51bc80, unchanged.
- Landing verified after write: BATCH-2558-LAND-SUMMARY.md, 8,186 B, md5 70c1ad772ef606a7c25cbfb793adde51, head "# BATCH 2558 — DANCE — LAND SUMMARY". Home count 2,421 -> 2,422.

## Notes / blockers
- None. No step failed. No manifest edit, no GitHub push, no work-clone git change, no src/assets/ change, no clobbering. Tekken-derived / unclear-origin material stayed local-only per hard limits. No payments, no Kaggle, no paid tools.
- /tmp note: reboot #50 did NOT fully wipe /tmp — /tmp/gh2557.py and the 2552–2557 loader scripts survived (mtimes 11:28–11:30 UTC, after the 11:08 UTC boot). The 2558 fetch and loader scripts were still written fresh for this run (not copied records); the upstream JSON and loader log for 2558 are fresh re-runs from sources, not copy-backs. The event-54/55 check-only /tmp records remain destroyed and were not used.
- Next dispatch (settled rotation): 2559 SIT.
