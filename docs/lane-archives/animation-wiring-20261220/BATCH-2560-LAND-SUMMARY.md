# BATCH 2560 — SIT — LAND SUMMARY

- Batch: 2560 SIT (SETTLED label; rotation ... 2555 SIT -> 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE -> 2559 GUARD -> 2560 SIT, confirmed by the landed home files BATCH-2568-SUMMARY.md WALK, BATCH-2569-SUMMARY.md IDLE, BATCH-2570-SUMMARY.md RUN).
- LABEL NOTE (recorded): the "2559 SIT" claim is settled as rejected — SIT is 2560 in this stream, not 2559. The known parallel frame (pure 7-cycle, 2559 ATTACK-PUNCH / 2560 DANCE) is preserved, not merged; no ordinals were re-numbered to fit it. The SIT loader/eye evidence below reproduces the 2555 SIT baselines exactly (quat-sit / Sitting_Idle_Loop / frames 0-40, sit.png md5 e2b5b39e), so no label switch was needed.
- Run start: 2026-11-21 05:39 CST / 11:39 UTC. Run end (land): 2026-11-21 05:41 CST / 11:41 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #50. Boot Nov 21 11:08 UTC (reboot #50), unchanged at end of run. Disk 76% used / 37G free at start and end. No new collapse during this run.
- Prior batch: 2559 GUARD LANDED immediately before this dispatch — BATCH-2559-LAND-SUMMARY.md, 9,503 B, md5 b3088ece03eb34936b327676b8e7a3e2, head "# BATCH 2559 — GUARD — LAND SUMMARY". Home BATCH-*-SUMMARY.md count 2,423 before this land -> 2,424 after.

## 1. Gate probes (worker series 2560a/b, firsthand, ~11:39 UTC)
- Home-root create + append: ~/probe-2560a.txt — rc=0 / rc=0, tail verified ("probe-2560a home-root 2026-11-21T11:39Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/probe-2560a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2560a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/parent-bulk-2560.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (measured AFTER the final write).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Parent probes 0527a/b FULL-OK + 5,500 B bulk md5 23350b3e corroborate the clearance.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~11:39 UTC)
- Fresh fetch script: /tmp/batch2560_fetch_upstream.py (written fresh for this run). Fresh upstream JSON saved to hidden_files/wh_batch2560_land_fresh_upstream.json — 65,644 B, md5 b8a5590b8c2d8615159de01c1221df50 (byte-identical to the 2559 baseline file).
- Western-heart main head: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1, 2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)". CONFIRMED identical to the 2559 baseline (no correction needed).
- Open PRs: 43, identical list to baseline: 182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803.
- 6 animation dirs, normalized comparison (name/sha/size/type per entry) vs 2559 baseline hidden_files/wh_batch2559_land_fresh_upstream.json: ALL 6 IDENTICAL, 0 differences.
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
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B (matches the manifest bytes for quat-sit).

## 4. Loader check (firsthand, bun, exit 0)
- Script: /tmp/wh_batch2560_land_loader_check.mts (written fresh for this run). Log: /tmp/wh_batch2560_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason sit => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2559 exactly):
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null; attack-kick => null.
  - pendingReason attack-punch => null; pendingReason attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- previews/sit.png — md5 e2b5b39e92410ad78d3176a8ed98d044, 391,031 B — PASS. Orange mannequin seated, knees bent ~90°, hands resting on thighs, feet flat on the ground, torso upright. Reproduces the SIT baseline exactly (md5 matches the parent-verified baseline). Distinct from idle (standing, legs straight), walk/run (stride), attack-punch (fist extended), guard (fists raised).
- previews/b3-quat-Sitting_Enter.png — md5 41c1303f03d81eb2e35b836ad5e67603, 392,763 B — PASS. Orange mannequin bending forward to sit, torso pitched forward, knees bent, hands forward/down toward the thighs, feet flat: the lowering-into-seat transition into Sitting_Idle_Loop.
- previews/b3-quat-Sitting_Exit.png — md5 d871814d175dc0461d7ed4628c179c57, 391,050 B — PASS. Orange mannequin mid-rise, torso pitched forward, knees bent, hands on thighs, feet flat: the rise out of the seat, transition out of Sitting_Idle_Loop.
- previews/b3-quat-Sitting_Talking_Loop.png — md5 da83037610ddfea160d4a25322257344, 390,408 B — PASS. Orange mannequin seated, knees bent, torso upright, both hands raised forward at chest height in a gesturing pose: seated talking, the seated variant of talk.
- previews/b5-sit-1305-2501-side.png — md5 0d80b1223d095039c203291bd270aa94, 332,815 B — PASS. Grey stick figure, side view, seated hold: hips low, thigh horizontal forward, shin vertical down, foot on the ground plane, torso upright. Consistent with the cj-sit-13-05 manifest note.
- previews/b5-sitstand-1301-951-side.png — md5 d45fae451c07e3deb943f3d33e9ab249, 336,021 B — PASS. Grey stick figure, side view, mid-rise: torso leaning forward, knees bent, hips midway between the perched hold and standing, feet on the ground. Consistent with the cj-sit-stand-13-01 manifest note (rise frame 951).
- previews/b5-sitstand-1329-3951-side.png — md5 af57fe7f55ff8c25fc36d88d6de4acfd, 336,342 B — PASS. Grey stick figure, side view, seated hold: hips low, thigh horizontal forward, legs folded. The stick render overlaps limbs, but the pose reads seated, not standing — consistent with the cj-sit-stand-13-29 manifest note (seated hold 3951, hips ~9.3 vs ~18.5 standing).
- previews/b6-sitcouch-11315-106-side.png — md5 3019183259b893c27bd6a7673acab420, 335,395 B — PASS. Grey stick figure, side view, clean seated hold: hips low, thighs horizontal forward, shins vertical, feet on the ground plane, torso upright, arms forward resting. Consistent with the cj-sit-couch-113-15 manifest note (seated hold ~71-150).
- Contrast check (firsthand): previews/idle.png (md5 7805f8f2dfd9ce1098ca8c436e633457) shows the orange mannequin standing upright, legs straight, arms at its sides — clearly distinct from every seated SIT preview above. Walk/run md5s (2cadfb9a / 448f38ba), attack-punch (9060908c), and guard (572dbcce) all match their prior baselines.
- SIT-family eye-check: 8/8 manifest clip previews PASS (4 Quaternius + 4 cape-jones/CMU).

## 6. Landing
- Pre-land duplicate check (~11:40 UTC): no BATCH-2560-LAND-SUMMARY.md and no BATCH-2560-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2560-LAND-SUMMARY.md on home (this file). Size + md5 + head verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,423 -> 2,424.

## 7. End probes + boot check
- End probe appends (worker series 2560a/b): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 21 11:08 UTC (reboot #50) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2561 WALK (settled rotation: 2560 SIT -> 2561 WALK). Re-land queue after this landing: 2561-2567 owed land runs.
