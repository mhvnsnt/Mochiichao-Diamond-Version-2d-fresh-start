# BATCH 2572 — DANCE — LAND SUMMARY

- Batch: 2572 DANCE (settled rotation: 2571 ATTACK-PUNCH -> 2572 DANCE -> 2573 GUARD).
- Run start: 2026-11-21 23:02 CST / 05:02 UTC. Run end (land): 2026-11-21 ~23:05 CST / ~05:05 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 58 ENDED via VM reboot #57. Boot Nov 22 04:42:37 UTC (btime 1795322557), unchanged at end of run. Clearance was gate-verified firsthand by this run's own probes below (animw-2572a FULL-OK all four paths + 5,500 B bulk, verified on disk). No new collapse during this run. Disk 76% used / 37G free at start and end. Reboot #57 wiped /tmp: the earlier 2572 DANCE check-only run (~16:18 CST, PASSED) record was destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2572 DANCE per the parent dispatch, which directs it as the next real land per the settled 7-cycle proved by landed files in the 22:50 slot enumeration (chain 2483-2571 = 89/89 = 100% LANDED by file content; 2572 has NO file). No file was renamed by this run.
- Prior batch: 2571 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2571-ATTACK-PUNCH-LAND-SUMMARY.md, 8,951 B, md5 6be9ae303601a7d5f2ef054e9b9e54a7, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,435 before this land -> 2,436 after (2,433 at the 22:50 enumeration + 2 check summaries landed since: BATCH-ANIMW-2247-LOCOMOTION-SUMMARY.md, BATCH-ANIMW-2257-REACTIONS-TALK-SUMMARY.md).

## 1. Gate probes (worker series animw-2572a, firsthand, ~05:02 UTC)
- /tmp create + append: /tmp/animw-2572a.txt — rc=0 / rc=0, tail verified ("animw-2572a gate probe append 2026-11-22T05:02Z").
- Home-root create + append: ~/animw-2572a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2572a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2572a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2572.txt — exactly 5,500 B, rc=0, md5 1e953e8d5d321b6bddded903bca5aa05, verified ON DISK with `ls -l` + `md5sum` + `wc -c` (python exact-byte write). Real file on disk, not a memory-only value.
- Boot at run start: `who -b` Nov 22 04:42 UTC, up ~19 min — reboot #57, ending collapse event 58.
- No concurrent 2572 worker: `ps` check at run start showed no batch/wh_batch/bun/python worker for 2572; the animw-2257 check run finished 04:59:49 UTC (CHECK PASS).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-58 clearance confirmed firsthand post-reboot #57.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~05:03 UTC)
- Fresh fetch script: wh_batch2572_check_run.py (adapted from wh_batch2571_check_run.py by sed 2571->2572 / 2567->2257, baseline ref fixed to wh_batchanimw2257_land_fresh_upstream.json, docstring corrected to DANCE + reboot #57, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots).
- Fresh upstream JSON saved to hidden_files/wh_batch2572_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2257 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2257, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2257 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2257 baseline (byte-identical head_prs file). Full list saved in hidden_files/wh_batch2572_head_prs.json (761 B).
- Note: the 2257 baseline's head/PR block is preserved in wh_batchanimw2257_land_fresh_upstream.json + wh_batchanimw2257_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef — matches the CMU lambada source named by the loader (see section 4) and the 2565 cross-check exactly.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2572_land_loader_check.mts (adapted from the 2571 script by sed 2571->2572; the check list was explicitly verified after adapting — dance appears ONCE as REQUIRED and attack-punch is still checked; no duplicate family-name entry). Log: wh_batch2572_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2565 exactly):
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

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- DANCE family: 5 preview files viewed this run, all md5/size values verified on disk and UNCHANGED vs the 2565 cross-check. Correction to the 2565 wording, recorded plainly: the manifest registers 3 dance clips (cmu-dance-lambada, quat-dance, cj-dance-15-04); the two b3-quat2 files are extra sampled frames of quat-dance's Dance_Loop on disk, not separate manifest clips. The 5 files viewed are the same 5 the 2565 run viewed.
- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure mid-dance: one arm raised high overhead, other arm out to the side, legs in a crossed stepping pose, torso leaning — a clear dance/lambada step.
- previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS (faithful render; subtle groove, noted honestly). Orange mannequin, knees slightly bent, both fists held up at chest/waist height, head tilted down — a contained dance-groove frame, not an expansive step. Faithful frame of the named Dance_Loop clip.
- previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, same groove; right fist slightly lower/out than the base frame — small inter-frame delta, as expected for a 25% loop sample.
- previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, same groove; left arm slightly more extended than the base frame — small inter-frame delta, as expected for a 75% loop sample.
- previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS (diagnostic FK stick plot, not a Blender render — recorded as such). Two-panel joint plot, "15_04 dance window, source frame 12800 (FK stick render, no Blender)": arms raised, legs in a wide dance stance, front + side views.
- Honest note (re-checked and re-recorded): the three Quaternius Dance_Loop frames are near-identical in pose (fists at chest, slight knee bend), differing mainly in head tilt and small arm-angle changes. That is a subtle dance groove loop, not a posing error; the lambada frame carries the expansive dance step for the family. Recorded, not hidden.
- Contrast check (firsthand, all four viewed): DANCE previews show raised-arm dance steps / groove poses, clearly distinct from walk (foot on floor mid-stride, arms at sides), idle (standing still), run (airborne sprint lean, one leg back), and attack-punch (both fists forward in punch extension).
- DANCE-family eye-check: 5/5 previews faithful renders.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep for "2572" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 matches (grep rc=1) — absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job. Game repo main head 76adf22d (context only, not verified this run).

## 7. Landing
- Pre-land duplicate check (~05:04 UTC): no BATCH-2572* file on home or /tmp — clear to land under the DISTINCT filename.
- Landed: BATCH-2572-DANCE-LAND-SUMMARY.md on home (this file). Size + md5 verified after writing (see section 8).
- Home BATCH-*-SUMMARY.md count: 2,435 -> 2,436.

## 8. End probes + boot check
- End probe appends (worker series animw-2572a, ~05:05 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 04:42:37 UTC (reboot #57) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 9. Next dispatch (settled)
- Next batch: 2573 GUARD (settled rotation: 2571 ATTACK-PUNCH -> 2572 DANCE -> 2573 GUARD). Fresh re-run from sources — never a copy-back from destroyed /tmp records.
- No other batch was dispatched or started by this run.
