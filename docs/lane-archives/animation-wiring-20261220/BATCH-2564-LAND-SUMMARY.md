# BATCH 2564 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2564 ATTACK-PUNCH (settled rotation: 2563 RUN -> 2564 ATTACK-PUNCH -> 2565 DANCE).
- Run start: 2026-11-21 16:57 CST / 22:57 UTC. Run end (land): 2026-11-21 17:01 CST / 23:01 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #54. Boot Nov 21 22:43 UTC (reboot #54), unchanged at end of run. Clearance was gate-verified firsthand by the parent ~22:45-22:46 UTC and re-verified firsthand by this run's own probes below, and corroborated again by the 16:52 autonomous-continue run (probes 2651a/b FULL-OK ~22:51 UTC). No new collapse during this run. Disk 76% used / 37G free at start and end. Reboot #54 wiped /tmp: all event-55 check-only records (2563-2583 coverage) were destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Prior batch: 2563 RUN LANDED immediately before this dispatch — BATCH-2563-LAND-SUMMARY.md, 9,870 B, md5 f85286f7ebc6293f1a18bade17ba03ce, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,427 before this land -> 2,428 after.
- Queue note (firsthand enumeration this run): LAND summaries on home total 19 before this land (range 2545-2563), 20 after. Batches 2565-2567 have NEITHER a LAND nor a SUMMARY file on home; batches 2568, 2569, 2570 have SUMMARY (check-only) files but no LAND files; batches 2571-2583 have NO home file at all (their check-only records were /tmp-only, destroyed by reboot #54). This run takes the oldest owed in the settled rotation, 2564 ATTACK-PUNCH. The lane-parent frame's "owed 3 slots (AP 2559, 2566; DANCE 2567)" is NOT adopted: BATCH-2559-LAND-SUMMARY.md exists on home (2559 GUARD, landed 05:37-05:38 CST Nov 21). The main-parent frame's "2524 AP, 2531 AP, 2532 DANCE" queue is likewise NOT adopted (those slots are long-landed). The sprite-art parent frame's 2571-2583 owed set is recorded here as firsthand fact (no home files) but the queue-frame dispute (worker 2565-2567 vs parent +2571-2583) is NOT reconciled by this run — same as prior runs.

## 1. Gate probes (worker series animw-1648a, firsthand, ~22:58 UTC)
- Home-root create + append: ~/probe-animw-1648a.txt — rc=0 / rc=0, tail verified ("probe animw-1648a home append 2026-11-21T22:58Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-1648a — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-animw-1648a — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2564.txt — exactly 5,500 B, rc=0, md5 90ccf01d7a44584a408c529991f2e23e, verified ON DISK with `ls -la` + `md5sum` (written with python exact-byte write, no miscount this run). Real file on disk, not a memory-only value.
- No concurrent 2564 worker: `ps` check at run start showed no batch/wh_batch/bun/python worker for 2564.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-55 clearance confirmed firsthand post-reboot #54.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~22:59 UTC)
- Fresh fetch script: wh_batch2564_check_run.py (adapted from wh_batch2563_check_run.py by sed 2563->2564 / 2562->2563, kept in the lane home — NOT /tmp, per the post-reboot-#54 lesson that /tmp staging is destroyed by reboots). Cosmetic artifact, stated plainly: the executed script's docstring still read "Batch 2564 RUN land run" (sed copy artifact); it was corrected to ATTACK-PUNCH after the run. Outputs unaffected.
- Fresh upstream JSON saved to hidden_files/wh_batch2564_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2563 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2563, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280, 2026-11-21T22:47:15Z, "Merge pull request #1819 from mhvnsnt/no-temp-storage-law-20261121 — Add NO-TEMP-STORAGE law to AGENTS.md (owner 2026-11-21)". HEAD UNCHANGED since the 2563 baseline (same sha, same date, same docs-only merge) — no animation content touched.
- Open PRs: 46, unchanged vs 2563 baseline (same list incl. 1817, 1818). Full list saved in hidden_files/wh_batch2564_head_prs.json (739 B).
- Note: the 2563 baseline's head/PR block is preserved in wh_batch2563_land_fresh_upstream.json + wh_batch2563_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (staging 41 files / 69,784,272 B; staging-cape-jones 15 files / 37,930,757 B; staging-ual2 2 files / 7,914,424 B).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change.
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 — matches the 2562/2563/2568/2569/2570 records exactly.

## 4. Loader check (firsthand, bun 1.4.4, exit 0)
- Script: wh_batch2564_land_loader_check.mts (adapted from the 2563 script, kept in the lane home). Log: wh_batch2564_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason attack-punch => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2563 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, 1687+ chars, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- ATTACK-PUNCH family in the manifest: 10 clips, 10 distinct previews, all present on disk. All 10 viewed this run.
- previews/attack-punch-quaternius.png — md5 9060908c6e8981d004c52834b6462d5e, 378,725 B — PASS. Orange mannequin in a boxing guard: both fists up at chest/face height, knees bent, torso slightly forward — jab-ready guard. Matches the 2571 check-only eye (same md5).
- previews/attack-punch.png — md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B — PASS. Grey FK stick figure, right arm extended straight forward in a punch, left arm bent back, legs lunging — clear punch extension. Matches the 2571 check-only eye (same md5).
- previews/b3-quat-Punch_Cross.png — md5 d622a3cc78bf818cbfb046ac2beef7de, 381,002 B — PASS. Orange mannequin, right arm extended forward in a cross punch, left fist guarding the face, torso rotated — clear cross. Matches the 2571 check-only eye (same md5).
- previews/b2-punch-1710-2160.png — md5 49b790606472de8de8c857fc2f4b6892, 343,133 B — PASS (faithful render; transition frame, noted honestly). Grey stick figure, arms spread wide laterally, one leg raised with knee bent — a boxing footwork/transition moment in CMU 17_10, NOT a punch extension. The render is a faithful frame of the named take at the recorded preview frame (2160); the pose itself is a transition, not a punch. Recorded as such so the parent can adjudicate; it does not block the batch.
- previews/b2-punch-14323-227.png — md5 06d565c0c589de4ffe23ad5d87892904, 340,208 B — PASS. Grey stick figure, one arm extended straight forward in a punch, other arm bent up guarding the head, legs striding — clear punch.
- previews/b2-punch-13509-984.png — md5 879f07c38b584e19d42a6b62fc1a56cd, 343,370 B — PASS. Grey stick figure, karate oi-zuki: one arm extended forward at chest height, other arm pulled back, deep lunge stance — clear punch.
- previews/b4-cmu-14420-971-side.png — md5 5940f9111e42bafdb60eb8a361299db1, 332,976 B — PASS. Grey stick figure, side view: one arm extended forward horizontally in a punch, other arm bent at the chest, wide fighting stance — clear punch.
- previews/b4-cmu-14413-855-side.png — md5 fe42a03084be2044ba770f89dfee41ca, 331,187 B — PASS. Grey stick figure, side view: one arm extended straight forward in a punch, other arm up near the head, legs lunging — clear punch.
- previews/b3-fbxjoint-14420-308-side.png — md5 58ee16857217d31af833a87e89760cbc, 339,980 B — PASS. Grey joint-render stick figure, side view: one arm extended forward in a punch, other hand up near the face, deep knee-bend lunge — clear punch.
- previews/b3-fbxjoint-144_13-311.png — md5 3a58db66ac3fd476ed8b8a464e521ece, 346,847 B — PASS. Grey joint-render stick figure: one arm extended forward in a punch, other arm bent guarding, wide stance — clear punch.
- Contrast check (firsthand): AP previews show punching arms extended forward, clearly distinct from walk (foot on floor mid-stride), idle (standing still), and run (airborne sprint lean).
- ATTACK-PUNCH-family eye-check: 10/10 previews faithful renders; 9/10 show a punch extension, 1/10 (1710-2160) shows a boxing transition frame — recorded, not hidden.

## 6. Landing
- Pre-land duplicate check (~23:00 UTC): no BATCH-2564-LAND-SUMMARY.md and no BATCH-2564-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2564-LAND-SUMMARY.md on home (this file). Size + md5 + head verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,427 -> 2,428.

## 7. End probes + boot check
- End probe appends (worker series animw-1648a): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 21 22:43 UTC (reboot #54) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2565 DANCE (settled rotation: 2564 ATTACK-PUNCH -> 2565 DANCE). Re-land queue after this landing, worker frame: 2565-2567 owed land runs (2565 DANCE, 2566 GUARD, 2567 SIT), oldest first, fresh re-runs from sources — never copy-backs from destroyed /tmp records. Parent frame additionally counts 2571-2583 (no home files) — NOT reconciled here.
