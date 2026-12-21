# BATCH 2591 — GUARD — LAND SUMMARY

- Batch: 2591 GUARD (settled rotation: 2590 DANCE -> 2591 GUARD -> 2592 SIT).
- Run start: 2026-11-22 05:57 CST / 11:57 UTC. Run end (land): 2026-11-22 ~05:58 CST / ~11:58 UTC.
- Verdict: LAND PASS.
- Collapse context: a FIRST 2591 attempt dispatched ~04:30 CST hit a new write collapse (Disk quota exceeded, EDQUOT, rc=1) and landed nothing. That collapse is now CLEARED: the VM rebooted at btime 1795348314 (2026-11-22 11:51:54 UTC). Boot btime 1795348314 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2591 GUARD per the settled rotation (2590 DANCE -> 2591 GUARD -> 2592 SIT; 2590 land summary §9 names 2591 GUARD as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2590 DANCE LANDED immediately before this dispatch — BATCH-2590-DANCE-LAND-SUMMARY.md, verified firsthand by read-back this run (15,095 B, md5 b557abca9751562d04fafd8f92a173cb). Home BATCH-*-SUMMARY.md count 2,454 before this land -> 2,455 after.
- Duplicate guard: pre-land collision check found NO BATCH-2591* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~11:57 UTC and re-checked immediately before landing, ~11:58 UTC — still clear; the only 2591-named files present were this run's own probe/script files). This run is the first and only 2591 land.

## 1. Gate probes (worker series animw-2591a, firsthand, ~11:57 UTC)
- /tmp create + append: /tmp/animw-2591a.txt — rc=0 / rc=0, tail verified ("animw-2591a gate create 2026-11-22T11:57:12Z worker batch 2591 GUARD" / "animw-2591a gate append 2026-11-22T11:57:12Z worker batch 2591 GUARD end").
- Home-root create + append: ~/animw-2591a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2591a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2591a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2591.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the parent bulk this run — same content, as expected.)
- Parent bulk cross-check (firsthand): hidden_files/parent-bulk-2592.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — matches the dispatch value exactly.
- Note: this run's worker probe files are new files (no pre-existing animw-2591a probe file existed on any path before the create — the duplicate guard covered BATCH-2591* and the probe creates found no prior file). Nothing was overwritten. Plain filenames used (animw-2591a.txt, no dotfile/hidden variants), per dispatch.
- Boot at run start: btime 1795348314 — the post-collapse reboot (2026-11-22 11:51:54 UTC). No new reboot.
- No concurrent 2591 worker: no BATCH-2591* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~11:57 UTC)
- Fresh fetch script: wh_batch2591_check_run.py (adapted from wh_batch2590_check_run.py by sed 2590->2591 / 2589->2590 / DANCE->GUARD; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). One sed artifact found and fixed by hand after adapting: the loader-check list (not this script) had a duplicated "guard" entry — see section 4. This script verified clean by grep after adapting (OUT/PREV/HEAD_OUT paths and DIFF labels all 2591 vs 2590 baseline).
- Fresh upstream JSON saved to hidden_files/wh_batch2591_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2590 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2590 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2590 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2590 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2591_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2590 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- GUARD family in the manifest: 3 clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches (CMU 13_17 BVH + Quaternius Punch_Enter + UAL2 Sword_Block).
- Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45 — matches the manifest bytes (3,675,245) for cmu-guard-13-17 and the loader source named in section 4.
- Reference cross-check: BATCH-2585-GUARD-LAND-SUMMARY.md (loader guard => cmu-guard-13-17, frames 3176-3296 TRIM, preview 3236; eye-check 3/3) agrees with this run's own fresh loader run below — not trusted on the reference alone. All 3 manifest-clip preview md5s/sizes in §5 match the 2585 values exactly (0 changes).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2591_land_loader_check.mts (adapted from the 2590 script by sed 2590->2591 / DANCE->GUARD / dance->guard; the check list itself was verified after adapting — guard is the REQUIRED resolution and dance is still checked as a spot-check). Sed artifact found and fixed: the sed turned the "dance" list entry into a second "guard", giving a duplicate guard entry; fixed by hand back to "dance" before running. Log: wh_batch2591_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2590 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check — GUARD family, 5 preview files viewed firsthand
The manifest registers 3 guard clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword); the two extra files are on-disk renders of the same guard source take (guard.png, a second 13_17-frame render, and b2-intro-1317-100.png, the frame-100 sample of the same take), not separate manifest clips. The 3 manifest-clip md5s/sizes match the 2585 cross-check values exactly (0 changes):
1. previews/b2-guard-1317-3236.png — 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
2. previews/b3-quat-Punch_Enter.png — 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
3. previews/b4-ual2-Sword_Block.png — 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
4. previews/guard.png — ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure, same render style as frame 3236: arms raised and held up in front of the torso in a guard frame, legs in a staggered stance, torso leaning forward. A guard read from the same 13_17 source take, a different frame from the 3236 hold (arms more extended forward/down).
5. previews/b2-intro-1317-100.png — 40452b43d7d3985524993c4eed2802da, 345,674 B — PASS. Grey FK stick figure, frame 100 of the same 13_17 take: both arms raised up in front of the face, legs in a narrow staggered stance — an early-take guard/stance frame (the intro check sampled this frame as stance/guard, no bow/walk-in/taunt). Honest note: the arms sit higher and straighter than in the 3236 hold, so it reads as an opening stance rather than the settled hold — the 3236 trim remains the held guard.
- Honest note (recorded, not hidden): the three grey FK stick renders (#1, #4, #5) are near-identical in style (same stick renderer, same take) and differ mainly in arm height/extension and stance width — expected for frames of one boxing take, and the two orange-mannequin clips carry the distinct guard-entry / block-stance reads for the family.
- Contrast check (firsthand): GUARD previews show raised-arm defensive holds / block-ready crouches, clearly distinct from walk (foot on floor mid-stride, arms at sides), idle (standing still), run (airborne sprint lean), dance (raised-arm dance steps / groove poses), and attack-punch (both fists forward in punch extension). Contrast previews md5-checked this run against known values: walk 2cadfb9a, idle 7805f8f2, run 448f38ba, sit e2b5b39e, dance 8605a798, attack-punch 9060908c (all match 2590).
- Eye-check: 5/5 viewed firsthand, all PASS.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2591" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2591 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Parent bulk cross-check md5 23350b3ee6f02028c2d68babc7aa78b9 matches dispatch. Boot unchanged (1795348314). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2590 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; all 10 spot-checks match 2590.
- Eye-check: 5/5 viewed firsthand, all PASS, manifest-clip md5s/sizes match the 2585 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2591a, ~11:58 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- Boot: btime 1795348314 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2591-GUARD-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,454 -> 2,455.

## 9. Next batch
- Next batch: 2592 SIT (settled rotation: 2591 GUARD -> 2592 SIT -> 2593 WALK). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2591_check_run.py (new, adapted from 2590 script)
- wh_batch2591_land_loader_check.mts (new, adapted from 2590 script; duplicate-guard sed artifact fixed by hand)
- wh_batch2591_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2591-GUARD-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2591_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2591_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2591.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: /tmp/animw-2591a.txt, ~/animw-2591a.txt, lane-home animw-2591a.txt, hidden_files/animw-2591a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
