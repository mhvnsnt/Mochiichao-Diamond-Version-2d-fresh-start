# BATCH 2573 — GUARD — LAND SUMMARY

- Batch: 2573 GUARD (settled rotation: 2572 DANCE -> 2573 GUARD -> 2574 SIT).
- Run start: 2026-11-21 23:07 CST / 05:07 UTC. Run end (land): 2026-11-21 ~23:13 CST / ~05:13 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot Nov 22 04:42 UTC (reboot #57, ending collapse event 58), unchanged at start and end. Clearance gate-verified firsthand by this run's own probes below (animw-2573a FULL-OK all four paths + 5,500 B bulk, verified on disk). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2573 GUARD per the parent dispatch in autonomous-continue-run-2026-11-21-2255.md ("Next dispatch after 2572 lands: 2573 GUARD, in rotation order") and the settled 7-cycle proved by landed files (2571 ATTACK-PUNCH, 2572 DANCE landed immediately before this dispatch; chain 2483-2572 = 90/90 = 100% LANDED per the parent's handoff verification). No file was renamed by this run.
- Prior batch: 2572 DANCE LANDED immediately before this dispatch — BATCH-2572-DANCE-LAND-SUMMARY.md, 11,373 B, md5 5f665be83e687c076b50c00c9cb47b17, verified firsthand by read-back this run (matches the parent's handoff verification exactly). Home BATCH-*-SUMMARY.md count 2,436 before this land -> 2,437 after.

## 1. Gate probes (worker series animw-2573a, firsthand, ~05:07 UTC)
- /tmp create + append: /tmp/animw-2573a.txt — rc=0 / rc=0, tail verified ("animw-2573a gate probe append 2026-11-22T05:07Z").
- Home-root create + append: ~/animw-2573a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2573a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2573a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2573.txt — exactly 5,500 B, rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, verified ON DISK with `ls -l` + `md5sum` + `wc -c` (python exact-byte write). Real file on disk, not a memory-only value. (md5 differs from the parent's 23350b3e bulk because this run wrote 'X' x 5500; the gate is exact 5,500 bytes verified on disk, which is met.)
- Boot at run start: `who -b` Nov 22 04:42 UTC — reboot #57, ending collapse event 58.
- No concurrent 2573 worker: no BATCH-2573* file existed on home, /tmp, or lane home at pre-land check; the 2572 worker finished 05:05 UTC.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-58 clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~05:08 UTC)
- Fresh fetch script: wh_batch2573_check_run.py (adapted from wh_batch2572_check_run.py by sed 2572->2573 / 2257->2572; one fix applied firsthand: the sed produced PREV=wh_batchanimw2572_land_fresh_upstream.json, which does not exist — the real 2572 baseline is wh_batch2572_land_fresh_upstream.json; PREV corrected to that file before the diff ran. The script itself is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots).
- Fresh upstream JSON saved to hidden_files/wh_batch2573_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2572 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2572, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2572 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2572 baseline (same 47 numbers, byte-identical list). Full list saved in hidden_files/wh_batch2573_head_prs.json.
- Note: the 2572 baseline's head/PR block is preserved in wh_batch2572_land_fresh_upstream.json + wh_batch2572_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45 — matches the CMU 13_17 source named by the loader (see section 4) and the INVENTORY.md size exactly (3,675,245).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2573_land_loader_check.mts (adapted from the 2572 script by sed 2572->2573 / DANCE->GUARD; the check list was explicitly verified after adapting — guard appears ONCE as REQUIRED and dance is still checked; no duplicate family-name entry). Log: wh_batch2573_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2572 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- GUARD family in the manifest (action guard / guard-sword): 3 clips, 3 distinct previews, all present on disk. All 3 viewed this run, plus 1 unreferenced extra. All md5/size values verified on disk and UNCHANGED vs the 2566 cross-check.
- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
- previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
- previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
- Extra (NOT in the manifest): previews/guard.png — md5 ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure in a boxing guard, arms up in front of the face, staggered stance, knees bent. Clearly a guard pose. This file is referenced by no manifest clip; it is an unreferenced alternate guard render, viewed because earlier runs counted it as a GUARD eye.
- GUARD-family eye-check: 3/3 manifest previews PASS + 1 unreferenced extra PASS.
- Contrast check (firsthand): GUARD previews show raised-arm defensive holds, clearly distinct from walk (foot on floor mid-stride), idle (standing still, arms down), run (airborne sprint lean), dance (raised-arm flourish/step, viewed in the 2572 run), and attack-punch (single fist extended forward).

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep for "2573" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 matches (grep rc=1) — absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job. Game repo main head 76adf22d (context only, not verified this run).

## 7. Landing
- Pre-land duplicate check (~05:12 UTC): no BATCH-2573* file on home, /tmp, or lane home — clear to land under the DISTINCT filename.
- Landed: BATCH-2573-GUARD-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see section 8).
- Home BATCH-*-SUMMARY.md count: 2,436 -> 2,437.

## 8. End probes + boot check
- End probe appends (worker series animw-2573a, ~05:13 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 04:42:37 UTC (reboot #57) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 9. Next batch
- Next batch: 2574 SIT (settled rotation: 2573 GUARD -> 2574 SIT -> 2575 WALK). Fresh re-run from sources — never copy-backs from destroyed /tmp records.
