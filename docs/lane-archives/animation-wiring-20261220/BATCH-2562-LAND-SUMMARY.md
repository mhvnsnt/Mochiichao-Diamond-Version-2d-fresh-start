# BATCH 2562 — IDLE — LAND SUMMARY

- Batch: 2562 IDLE (lane settled rotation: 2561 WALK -> 2562 IDLE).
- LABEL NOTE (recorded): the parent frame's adjudication for this label is pending this file's content — in that frame 2562 = SIT (already landed) and an IDLE-content file would adopt as 2557 IDLE. This file claims only what it verified firsthand: the IDLE loader/eye evidence below reproduces the IDLE baselines (quat-idle / Idle_Loop / frames 0-60, idle.png md5 7805f8f2). No slot adoption is asserted here; the parent adjudicates.
- Run start: 2026-11-21 10:46 CST / 16:46 UTC. Run end (land): 2026-11-21 10:50 CST / 16:50 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 56 ENDED via VM reboot #51. Boot Nov 21 16:42 UTC (reboot #51), unchanged at end of run. Event 56 was still active at ~14:52 UTC (parent probes FULL-FAIL, EDQUOT). The earlier in-flight 2562 worker (started ~05:44 CST) left only a fresh-upstream file (11:45 UTC) and no land file — interrupted by the collapse; this run is a fresh re-run post-clearance. Disk 75% used / 38G free at start and end. No new collapse during this run.
- Prior batch: 2561 WALK LANDED immediately before this dispatch — BATCH-2561-LAND-SUMMARY.md, 9,354 B, md5 c13df3b9df676f56d563fa5cb4c11e09, head "# BATCH 2561 — WALK — LAND SUMMARY". Home BATCH-*-SUMMARY.md count 2,425 before this land -> 2,426 after.

## 1. Gate probes (worker series 2562w, firsthand, ~16:46 UTC)
- Home-root create + append: ~/probe-2562w.txt — rc=0 / rc=0, tail verified ("probe 2562w home append 2026-11-21T16:46:10Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-2562w — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-2562w — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2562.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022, verified ON DISK with `ls -la` + `md5sum` AFTER the final write. Real file on disk, not a memory-only value.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-56 clearance confirmed firsthand post-reboot #51.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~16:47 UTC)
- Fresh fetch script: /tmp/batch2562_fetch_upstream.py (written fresh for this run). Fresh upstream JSON saved to hidden_files/wh_batch2562_land_fresh_upstream.json — 65,665 B, md5 61e6d399045a3ddceeee877c9c5a8c5a. (This overwrote the stale 11:45 UTC file from the interrupted worker, 65,652 B, md5 db8c36d1 — that file had the old head e82d76bf and 44 PRs.)
- Western-heart main head: cfaa3489f6b5f702f1809298e9ad4ee4ae88a3c3, 2026-11-21T12:51:47Z, "Merge pull request #1815 from mhvnsnt/muse/community-cracked-rule — Docs: add the community-cracked rule to AGENTS.md". HEAD MOVED since the 2561 baseline (e82d76bf, PR #1812 merge, 11:23:46Z) — a docs-only merge (AGENTS.md), no animation content touched.
- Open PRs: 45, added vs baseline: 1814, 1816; none closed. Full list: 182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803, 1814, 1816.
- 6 animation dirs, normalized comparison (name/sha/size/type per entry) vs 2561 baseline hidden_files/wh_batch2561_land_fresh_upstream.json: ALL 6 IDENTICAL, 0 differences. The head move changed no animation file.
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
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B (matches the manifest bytes for quat-idle).

## 4. Loader check (firsthand, bun, exit 0)
- Script: /tmp/wh_batch2562_land_loader_check.mts (written fresh for this run; run from a copy in the lane home, removed after the run). Log: /tmp/wh_batch2562_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason idle => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2561 exactly):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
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
- previews/idle.png — md5 7805f8f2dfd9ce1098ca8c436e633457, 379,394 B — PASS. Orange mannequin standing upright, legs straight together, arms at its sides, both feet on the ground. Reproduces the IDLE baseline exactly (md5 matches the parent-verified baseline).
- previews/b3-quat-Idle_Torch_Loop.png — md5 88424b7999f5a6c4974cfd1e61a73c06, 374,530 B — PASS. Orange mannequin standing idle holding an object in front: one hand raised cupped at chest height, other at side. Torch prop itself is not in the render; hand pose only.
- previews/b4-ual2-Idle_FoldArms_Loop.png — md5 756d86b4ebca081e7f3bf219e361c202, 375,261 B — PASS. Orange mannequin standing, arms folded across the chest, head slightly bowed.
- previews/b4-ual2-Idle_Lantern_Loop.png — md5 70fae520702f8a7189945ade96d96ed2, 383,162 B — PASS. Orange mannequin standing, one arm extended forward at chest height as if holding a lantern out, other arm at side.
- previews/b4-ual2-Idle_Rail_Loop.png — md5 1497af42557eb7cf55fd384c07744fc7, 385,373 B — PASS. Orange mannequin standing leaning forward, both hands forward/down as if resting on a rail.
- previews/b4-ual2-Idle_Shield_Loop.png — md5 a1f8fb2447573d1ce6d4a14983e38a0a, 376,071 B — PASS. Orange mannequin standing, both arms forward at chest height as if holding a shield, legs in a slight stance.
- previews/b4-ual2-NinjaJump_Idle_Loop.png — md5 d1b4363e552b972f48ace47f2757c60b, 376,085 B — PASS (with note). Orange mannequin in a low crouched ninja ready pose: one leg bent with the foot lifted, torso twisted, one arm extended out to the side, the other near the face. This is a stylized ninja idle, not a neutral stand — it is the clip's own batch-4 verification frame for idle-ninja, and the pose reads as a ready crouch, distinct from plain idle.
- previews/b4-ual2-Zombie_Idle_Loop.png — md5 e7b9f4c5584822627e392f94bc2bc3b4, 393,721 B — PASS. Orange mannequin in a hunched zombie idle: head bowed forward, arms hanging forward/down, legs in a wide staggered stance.
- previews/b5-idle-14006-1782.png — md5 9fd49e42b13fec488e5972404fbf8b12, 343,531 B — PASS. Grey stick figure, standing idle with a slight forward lean, arms hanging, legs in a relaxed stance. Consistent with the cj-idle-140-06 manifest note (frame 1782).
- previews/b5-idle-14007-619.png — md5 c47c9f5c33c5d64b7933f84848fc8762, 346,865 B — PASS. Grey stick figure, standing idle, near-identical relaxed stance to 140_06 (slight lean, arms down). Consistent with the cj-idle-140-07 manifest note (frame 619).
- Contrast check (firsthand): previews/walk.png (md5 2cadfb9a) shows the orange mannequin mid-stride, one leg forward one back — clearly distinct from idle's standing still. previews/run.png (md5 448f38ba) shows the airborne sprint lean, distinct from idle. previews/sit.png (md5 e2b5b39e) is seated, distinct from idle.
- IDLE-family eye-check: 10/10 manifest clip previews PASS (8 Quaternius/UAL2 orange-mannequin + 2 cape-jones/CMU stick renders).

## 6. Landing
- Pre-land duplicate check (~16:49 UTC): no BATCH-2562-LAND-SUMMARY.md and no BATCH-2562-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2562-LAND-SUMMARY.md on home (this file). Size + md5 + head verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,425 -> 2,426.

## 7. End probes + boot check
- End probe appends (worker series 2562w): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 21 16:42 UTC (reboot #51) — UNCHANGED. No new collapse.
- Disk: 75% used / 38G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2563 RUN (settled rotation: 2562 IDLE -> 2563 RUN). Re-land queue after this landing: 2563-2567 owed land runs.
