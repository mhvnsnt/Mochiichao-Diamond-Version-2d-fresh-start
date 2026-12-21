# BATCH 2584 — DANCE — LAND SUMMARY

- Batch: 2584 DANCE (settled rotation: 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD).
- Run start: 2026-11-22 03:57 CST / 09:57 UTC. Run end (land): 2026-11-22 ~03:59 CST / ~09:59 UTC.
- Verdict: LAND PASS.
- Collapse context: NEW BOOT detected this run — btime 1795341058, boot Nov 22 09:50:58 UTC (reboot #60 worker frame / #58 parent frame by counting from the 2583 run's #59/#57; the parent adjudicates the numbering). Previous boot was 1795333823 (Nov 22 07:50:23 UTC, the boot the 2583 run recorded). The reboot happened between the 2583 land (~08:19 UTC) and this run's start (~09:57 UTC); /tmp was wiped by it (the 2583 run's /tmp records are gone; lane-home and goal files survive). Cause of the reboot is NOT established from this run's evidence — no collapse is claimed and none is ruled out; what is established firsthand is that writes are FULL-OK after it (gate probes below). Boot unchanged at start and end of this run. Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2584 DANCE per the settled 7-cycle rotation (2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD; 2583 land summary §9 names 2584 DANCE as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE. This run follows the most recent firsthand run (2583 §9) and the settled rotation; the 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2583 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2583-ATTACK-PUNCH-LAND-SUMMARY.md, verified firsthand by read-back this run (14,688 B, md5 800dae69417fe5476e28cb25faa9cf9f). Home BATCH-*-SUMMARY.md count 2,447 before this land -> 2,448 after.
- Duplicate guard: pre-land collision check found NO BATCH-2584* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~09:57 UTC and re-checked immediately before landing, ~09:58 UTC — still clear). This run is the first and only 2584 land.

## 1. Gate probes (worker series animw-2584a, firsthand, ~09:57 UTC)
- /tmp create + append: /tmp/animw-2584a.txt — rc=0 / rc=0, tail verified ("animw-2584a gate probe append 2026-11-22T09:57:00Z").
- Home-root create + append: ~/animw-2584a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2584a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2584a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2584.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'B' x 5500). Real file on disk, not a memory-only value. (Same md5 as the 2578/2579/2580/2581/2582/2583 bulks — same content, as expected.)
- Boot at run start: btime 1795341058 — new boot Nov 22 09:50:58 UTC (see collapse context above).
- No concurrent 2584 worker: no BATCH-2584* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.
- Honest timestamp note: the first end-probe append line I wrote carried a forward-dated stamp ("10:01:00Z") while the actual time was ~09:58 UTC. A corrected end-probe line with the real timestamp (2026-11-22T09:58:57Z) was appended to all four probe files immediately after; both lines are on disk and the correction is recorded here, not hidden.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~09:58 UTC)
- Fresh fetch script: wh_batch2584_check_run.py (adapted from wh_batch2583_check_run.py by sed 2583->2584 / 2582->2583 / ATTACK-PUNCH->DANCE in the docstring; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2584_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2583 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2583 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2583 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2583 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2584_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2583 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- DANCE family in the manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches (CMU lambada BVH + Quaternius Dance_Loop + CMU 15_04 FK plot).
- Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef — matches the CMU lambada source named by the loader (see section 4) and the 2572/2578 cross-check exactly.
- Reference cross-check: BATCH-2578-DANCE-LAND-SUMMARY.md (loader dance => cmu-dance-lambada, frames 1-72, preview 36; eye-check 5/5) agrees with this run's own fresh loader run below — not trusted on the reference alone.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2584_land_loader_check.mts (adapted from the 2583 script by sed 2583->2584 / ATTACK-PUNCH->DANCE in the header, plus "Resolves attack-punch" -> "Resolves dance"; the check list was explicitly verified after adapting — dance appears exactly once as REQUIRED and attack-punch is still checked; no duplicate family-name entry). Log: wh_batch2584_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2583 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check — DANCE family, 5 preview files viewed firsthand
The manifest registers 3 dance clips (cmu-dance-lambada, quat-dance, cj-dance-15-04); the two b3-quat2 files are extra sampled frames of quat-dance's Dance_Loop on disk, not separate manifest clips. All 5 md5s/sizes match the 2578 cross-check values exactly (0 changes):
1. previews/b2-dance-lambada-36.png — 8605a798, 337,824 B — PASS. Grey FK stick figure mid-dance: one arm raised high overhead, other arm out to the side, legs in a crossed stepping pose, torso leaning — a clear dance/lambada step.
2. previews/b3-quat-Dance_Loop.png — f1500b40, 382,405 B — PASS. Orange mannequin, knees slightly bent, both fists held up at chest/waist height, head tilted down — a contained dance-groove frame, not an expansive step. Faithful frame of the named Dance_Loop clip.
3. previews/b3-quat2-Dance_Loop-0_25.png — ea1992b7, 389,154 B — PASS. Orange mannequin, same groove; right fist slightly lower/out than the base frame — small inter-frame delta, as expected for a 25% loop sample.
4. previews/b3-quat2-Dance_Loop-0_75.png — 1019c899, 389,479 B — PASS. Orange mannequin, same groove; left arm slightly more extended than the base frame — small inter-frame delta, as expected for a 75% loop sample.
5. previews/b1073-dance-1504-12800.png — 07a02d3d, 58,265 B — PASS (diagnostic FK stick plot, not a Blender render — recorded as such). Two-panel joint plot, "15_04 dance window, source frame 12800 (FK stick render, no Blender)": arms raised, legs in a wide dance stance, front + side views.
- Honest note (re-checked and re-recorded, as in 2572/2578): the three Quaternius Dance_Loop frames are near-identical in pose (fists at chest, slight knee bend), differing mainly in head tilt and small arm-angle changes. That is a subtle dance groove loop, not a posing error; the lambada frame carries the expansive dance step for the family. Recorded, not hidden.
- Contrast check (firsthand): DANCE previews show raised-arm dance steps / groove poses, clearly distinct from walk (foot on floor mid-stride, arms at sides), idle (standing still), run (airborne sprint lean), and attack-punch (both fists forward in punch extension).
- Eye-check: 5/5 viewed firsthand.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2584" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2584 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 aea4136523edd9484b1cd6bf5f95a022, verified on disk. New boot 09:50:58 UTC detected and recorded; cause not established, no collapse claimed.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2583 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; all 9 spot-checks match 2583.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2578 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2584a, ~09:58 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified (with the forward-dated first line corrected by a second line carrying the real timestamp, see §1).
- Boot: btime 1795341058 — new boot Nov 22 09:50:58 UTC — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2584-DANCE-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see below).
- Home BATCH-*-SUMMARY.md count: 2,447 -> 2,448.

## 9. Next batch
- Next batch: 2585 GUARD (settled rotation: 2584 DANCE -> 2585 GUARD -> 2586 SIT). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2584_check_run.py (new, adapted from 2583 script)
- wh_batch2584_land_loader_check.mts (new, adapted from 2583 script)
- wh_batch2584_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2584-DANCE-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2584_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2584_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2584.txt (new, 5,500 B)
- Gate probe files: /tmp/animw-2584a.txt, ~/animw-2584a.txt, lane-home animw-2584a.txt, hidden_files/animw-2584a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
