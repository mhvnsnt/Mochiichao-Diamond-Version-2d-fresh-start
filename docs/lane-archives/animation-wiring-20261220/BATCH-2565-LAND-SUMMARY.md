# BATCH 2565 — DANCE — LAND SUMMARY

- Batch: 2565 DANCE (settled rotation: 2564 ATTACK-PUNCH -> 2565 DANCE -> 2566 GUARD -> 2567 SIT).
- Run start: 2026-11-21 18:47 CST / 00:47 UTC. Run end (land): 2026-11-21 ~18:55 CST / ~00:55 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 59 ENDED via VM reboot #55. Boot Nov 22 00:45 UTC (reboot #55), unchanged at end of run. Clearance was gate-verified firsthand by this run's own probes below (animw-1847a FULL-OK all three paths + 5,500 B bulk, verified on disk). No new collapse during this run. Disk 75% used / 38G free at start and end. Reboot #55 wiped /tmp: all event-59 check-only records (2565 DANCE x4 passes, 2566 GUARD) were destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): the event-59 parent flush (~18:08 CST) directed "a DANCE-label land run -> lands 2567 DANCE" and listed owed slots as "2566 ATTACK-PUNCH and 2567 DANCE". That numbering matches the workers' offset cycle adjudicated WRONG at ~16:22 CST on 2026-11-21 (it predicts 2568 GUARD, contradicted by landed BATCH-2568-SUMMARY.md WALK). The landed files prove the settled rotation: BATCH-2568/2569/2570-SUMMARY.md rotation lines (parent dispatch) read "2565 DANCE -> 2566 GUARD -> 2567 SIT -> 2568 WALK"; LAND headers read 2559 GUARD, 2560 SIT, 2561 WALK, 2562 IDLE, 2563 RUN, 2564 ATTACK-PUNCH. This run lands 2565 DANCE per the settled rotation and the 2564 summary's explicit next dispatch. The ACTION (a DANCE-label land run next) matches the parent flush; only the slot number differs, and the landed-file evidence for 2565 is cited here.
- Prior batch: 2564 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2564-LAND-SUMMARY.md, 11,821 B, md5 900e29c3660fbd620092775a58af9890, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,428 before this land -> 2,429 after.
- Queue note (firsthand enumeration this run): LAND summaries on home total 20 before this land (range 2545-2564), 21 after. Batches 2566-2567 have NEITHER a LAND nor a SUMMARY file on home; batches 2568, 2569, 2570 have SUMMARY files but no LAND files (their headers claim "PASS, LANDED" — recorded as firsthand fact, not re-adjudicated here); batches 2571-2583 have NO home file at all (their check-only records were /tmp-only, destroyed by reboots #54/#55). This run takes the oldest owed in the settled rotation, 2565 DANCE. The queue-frame dispute (worker 2566-2567 vs parent +2571-2583) is NOT reconciled by this run — same as prior runs.

## 1. Gate probes (worker series animw-1847a, firsthand, ~00:47-00:49 UTC)
- Home-root create + append: ~/.probe-animw-1847a.txt — rc=0 / rc=0, tail verified ("animw-1847a home-root probe" / "animw-1847a home end append").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-1847a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-animw-1847a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2567.txt — exactly 5,500 B, rc=0, md5 90ccf01d7a44584a408c529991f2e23e, verified ON DISK with `ls -la` + `md5sum` (written with python exact-byte write). Real file on disk, not a memory-only value. (Bulk filename carries the 2567 slot number from the run's working label; the file is the standard 5,500 B 'A'-fill gate bulk, same md5 as the 2563/2564 bulks.)
- New boot detected at run start: `who -b` Nov 22 00:45 UTC, uptime 3 min — reboot #55, ending collapse event 59. Prior boot was Nov 21 22:43 UTC (reboot #54).
- No concurrent 2565 worker: `ps` check at run start showed no batch/wh_batch/bun/python worker for 2565.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-59 clearance confirmed firsthand post-reboot #55.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~00:52 UTC)
- Fresh fetch script: wh_batch2565_check_run.py (adapted from wh_batch2564_check_run.py by sed 2564->2565 / 2563->2564, docstring corrected to DANCE + reboot #55, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots).
- Fresh upstream JSON saved to hidden_files/wh_batch2565_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2564 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2564, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280, 2026-11-21T22:47:15Z, "Merge pull request #1819 from mhvnsnt/no-temp-storage-law-20261121 — Add NO-TEMP-STORAGE law to AGENTS.md (owner 2026-11-21)". HEAD UNCHANGED since the 2564 baseline (same sha, same date, same docs-only merge) — no animation content touched.
- Open PRs: 46, unchanged vs 2564 baseline (same list incl. 1817, 1818). Full list saved in hidden_files/wh_batch2565_head_prs.json (739 B).
- Note: the 2564 baseline's head/PR block is preserved in wh_batch2564_land_fresh_upstream.json + wh_batch2564_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change.
- Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef — matches the CMU lambada source named by the loader (see section 4).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2565_land_loader_check.mts (adapted from the 2564 script, docstring corrected to DANCE, kept in the lane home). Log: wh_batch2565_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2564 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, 1687+ chars, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- DANCE family in the manifest: 5 clips, 5 distinct previews, all present on disk. All 5 viewed this run.
- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure mid-dance: one arm raised high overhead, other arm out to the side, legs in a crossed stepping pose, torso leaning — a clear dance/lambada step. Matches the 2572 + event-59 2565 check-only eyes (same md5).
- previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS (faithful render; subtle groove, noted honestly). Orange mannequin, knees slightly bent, both fists held up at chest/waist height, head tilted down — a contained dance-groove frame, not an expansive step. Faithful frame of the named Dance_Loop clip.
- previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, same groove; right fist slightly lower/out than the base frame — small inter-frame delta, as expected for a 25% loop sample.
- previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, same groove; left arm slightly more extended than the base frame — small inter-frame delta, as expected for a 75% loop sample.
- previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS (diagnostic FK stick plot, not a Blender render — recorded as such). Two-panel joint plot, "15_04 dance window, source frame 12800 (FK stick render, no Blender)": arms raised, legs in a wide dance stance, front + side views.
- Honest note: the three Quaternius Dance_Loop frames are near-identical in pose (fists at chest, slight knee bend), differing mainly in head tilt and small arm-angle changes. That is a subtle dance groove loop, not a posing error; the lambada frame carries the expansive dance step for the family. Recorded, not hidden.
- Contrast check (firsthand): DANCE previews show raised-arm dance steps / groove poses, clearly distinct from walk (foot on floor mid-stride), idle (standing still), run (airborne sprint lean), and attack-punch (punch extension).
- DANCE-family eye-check: 5/5 previews faithful renders.

## 6. Landing
- Pre-land duplicate check (~00:54 UTC): no BATCH-2565-LAND-SUMMARY.md and no BATCH-2565-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2565-LAND-SUMMARY.md on home (this file). Size + md5 verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,428 -> 2,429.

## 7. End probes + boot check
- End probe appends (worker series animw-1847a, ~00:54 UTC): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 00:45 UTC (reboot #55) — UNCHANGED. No new collapse.
- Disk: 75% used / 38G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2566 GUARD (settled rotation: 2565 DANCE -> 2566 GUARD -> 2567 SIT). Re-land queue after this landing, worker frame: 2566-2567 owed land runs (2566 GUARD, 2567 SIT), oldest first, fresh re-runs from sources — never copy-backs from destroyed /tmp records. Parent frame additionally counts 2571-2583 (no home files) — NOT reconciled here.
- Slot-number dispute note for the parent: this run landed 2565 DANCE per the settled rotation proved by landed files (see the slot-number note above). If the parent's event-59 "2567 DANCE" numbering is the one to follow, the correction should say which landed file to rename and why the 2568/2569/2570 rotation lines (parent dispatch) read otherwise — this run does not rename anything on its own.
