# BATCH 2585 — GUARD — LAND SUMMARY

- Batch: 2585 GUARD (settled rotation: 2584 DANCE -> 2585 GUARD -> 2586 SIT).
- Run start: 2026-11-22 04:07 CST / 10:07 UTC. Run end (land): 2026-11-22 ~04:09 CST / ~10:09 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse this run. Boot btime 1795341058 (Nov 22 09:50:58 UTC, the boot the 2584 run recorded) — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2585 GUARD per the settled 7-cycle rotation (2584 DANCE -> 2585 GUARD -> 2586 SIT; 2584 land summary §9 names 2585 GUARD as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD. This run follows the most recent firsthand run (2584 §9) and the settled rotation; the 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2584 DANCE LANDED immediately before this dispatch — BATCH-2584-DANCE-LAND-SUMMARY.md, verified firsthand by read-back this run (14,896 B, md5 d20e4d269a323fcfa4901232cce53dba). Home BATCH-*-SUMMARY.md count 2,448 before this land -> 2,449 after.
- Duplicate guard: pre-land collision check found NO BATCH-2585* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~10:07 UTC and re-checked immediately before landing, ~10:09 UTC — still clear). This run is the first and only 2585 land.

## 1. Gate probes (worker series animw-2585a, firsthand, ~10:07 UTC)
- /tmp create + append: /tmp/animw-2585a.txt — rc=0 / rc=0, tail verified ("animw-2585a gate probe append 2026-11-22T10:07:00Z").
- Home-root create + append: ~/animw-2585a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2585a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2585a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2585.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'B' x 5500). Real file on disk, not a memory-only value. (Same md5 as the 2578/2579/2580/2581/2582/2583/2584 bulks — same content, as expected.)
- Boot at run start: btime 1795341058 — same boot the 2584 run recorded (Nov 22 09:50:58 UTC). No new reboot.
- No concurrent 2585 worker: no BATCH-2585* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~10:07 UTC)
- Fresh fetch script: wh_batch2585_check_run.py (adapted from wh_batch2584_check_run.py by sed 2584->2585 / 2583->2584 / DANCE->GUARD in the docstring; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2585_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2584 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2584 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2584 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2584 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2585_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2584 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run. (The check script was run twice this run — once for the full output, once to extract the diff/head lines — both fresh fetches, same result; no duplicate land.)

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- GUARD family in the manifest: 3 clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches (CMU 13_17 BVH + Quaternius Punch_Enter + UAL2 Sword_Block).
- Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45 — matches the CMU 13_17 source named by the loader (see section 4) and the 2573/2579 cross-check exactly.
- Reference cross-check: BATCH-2579-GUARD-LAND-SUMMARY.md (loader guard => cmu-guard-13-17, frames 3176-3296 TRIM, preview 3236; eye-check 3/3) agrees with this run's own fresh loader run below — not trusted on the reference alone.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2585_land_loader_check.mts (adapted from the 2584 script by sed 2584->2585 / DANCE->GUARD in the header; the check list was explicitly verified after adapting — guard appears exactly once as REQUIRED and dance is still checked; no duplicate family-name entry). Log: wh_batch2585_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2584 exactly):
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

## 5. Eye-check — GUARD family, 3 preview files viewed firsthand
The manifest registers 3 guard clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword). All 3 md5s/sizes match the 2573/2579 cross-check values exactly (0 changes):
1. previews/b2-guard-1317-3236.png — 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
2. previews/b3-quat-Punch_Enter.png — 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
3. previews/b4-ual2-Sword_Block.png — 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
- Contrast check (firsthand): GUARD previews show raised-arm defensive holds / block-ready crouches, clearly distinct from walk (foot on floor mid-stride, arms at sides), idle (standing still), run (airborne sprint lean), attack-punch (both fists forward in punch extension), and dance (raised-arm dance steps / groove poses).
- Eye-check: 3/3 viewed firsthand.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2585" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2585 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 aea4136523edd9484b1cd6bf5f95a022, verified on disk. Boot unchanged (1795341058). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2584 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; all 9 spot-checks match 2584.
- Eye-check: 3/3 viewed firsthand, all PASS, md5s/sizes match the 2573/2579 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2585a, ~10:09 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- Boot: btime 1795341058 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2585-GUARD-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see below).
- Home BATCH-*-SUMMARY.md count: 2,448 -> 2,449.

## 9. Next batch
- Next batch: 2586 SIT (settled rotation: 2585 GUARD -> 2586 SIT -> 2587 WALK). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2585_check_run.py (new, adapted from 2584 script)
- wh_batch2585_land_loader_check.mts (new, adapted from 2584 script)
- wh_batch2585_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2585-GUARD-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2585_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2585_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2585.txt (new, 5,500 B)
- Gate probe files: /tmp/animw-2585a.txt, ~/animw-2585a.txt, lane-home animw-2585a.txt, hidden_files/animw-2585a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
