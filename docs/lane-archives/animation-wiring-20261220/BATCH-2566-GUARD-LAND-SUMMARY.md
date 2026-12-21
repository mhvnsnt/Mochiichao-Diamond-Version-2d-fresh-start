# BATCH 2566 — GUARD — LAND SUMMARY

- Batch: 2566 GUARD (settled rotation: 2565 DANCE -> 2566 GUARD -> 2567 SIT).
- Run start: 2026-11-21 18:57 CST / 2026-11-22 00:57 UTC. Run end (land): 2026-11-21 ~19:05 CST / ~01:05 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 59 ENDED via VM reboot #55. Boot Nov 22 00:45 UTC (reboot #55), unchanged at end of run. Clearance was gate-verified firsthand by this run's own probes below (animw-1857a FULL-OK all four paths + 5,500 B bulk, verified on disk). No new collapse during this run. Disk 75% used / 38G free at start and end. Reboot #55 wiped /tmp: all event-59 check-only records (2565 DANCE x4 passes, 2566 GUARD) were destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2566 GUARD per the settled rotation proved by landed files (2565 DANCE landed immediately before this dispatch; 2568/2569/2570-SUMMARY.md rotation lines read "2565 DANCE -> 2566 GUARD -> 2567 SIT -> 2568 WALK"; LAND headers read 2559 GUARD, 2560 SIT, 2561 WALK, 2562 IDLE, 2563 RUN, 2564 ATTACK-PUNCH, 2565 DANCE). The event-59 parent flush's "2566 ATTACK-PUNCH and 2567 DANCE" owed numbering matches the workers' offset cycle adjudicated WRONG at ~16:22 CST on 2026-11-21 (it predicts 2568 GUARD, contradicted by landed BATCH-2568-SUMMARY.md WALK). The ACTION of this run (a GUARD-label land run) is the settled rotation's next step after the 2565 DANCE land; only the slot number differs from the parent flush, and the landed-file evidence for 2566 is cited here. This run renames nothing.
- Prior batch: 2565 DANCE LANDED immediately before this dispatch — BATCH-2565-LAND-SUMMARY.md, 11,805 B, md5 eaacd5ff072361e45dec8cbcd77124cd, mtime 00:55 UTC, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,429 before this land -> 2,430 after.
- Queue note (firsthand enumeration this run): LAND summaries on home total 21 before this land (range 2545-2565), 22 after. Batch 2567 has NEITHER a LAND nor a SUMMARY file on home; batches 2568, 2569, 2570 have SUMMARY files but no LAND files (their headers claim "PASS, LANDED" — recorded as firsthand fact, not re-adjudicated here); batches 2571-2583 have NO home file at all (their check-only records were /tmp-only, destroyed by reboots #54/#55). This run takes the oldest owed in the settled rotation, 2566 GUARD. The queue-frame dispute (worker 2567 vs parent +2571-2583) is NOT reconciled by this run — same as prior runs.

## 1. Gate probes (worker series animw-1857a, firsthand, ~01:00 UTC)
- /tmp create + append: /tmp/probe-animw-1857a.txt — rc=0 / rc=0, tail verified ("animw-1857a tmp probe" / "animw-1857a tmp end append").
- Home-root create + append: ~/probe-animw-1857a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-1857a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-animw-1857a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2566.txt — exactly 5,500 B, rc=0, md5 90ccf01d7a44584a408c529991f2e23e, verified ON DISK with `ls -la` + `md5sum` (same md5 as the 2563/2564/2565 bulks — same 'A'-fill gate bulk).
- who -b at run start: system boot Nov 22 00:45 UTC, uptime 15 min — reboot #55, ending collapse event 59. Prior boot was Nov 21 22:43 UTC (reboot #54).
- No concurrent 2566 worker: subagent list at run start showed no active agents; the last 2566 worker (f3ee3594, check-only) finished ~15:08 CST. No 2566 file existed on home or /tmp at dispatch.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-59 clearance confirmed firsthand post-reboot #55.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~01:01 UTC)
- Fresh fetch script: wh_batch2566_check_run.py (adapted from wh_batch2565_check_run.py by sed 2565->2566 / 2564->2565, docstring corrected to GUARD + reboot #55, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). Exit 0.
- Fresh upstream JSON saved to hidden_files/wh_batch2566_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2565 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2565, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280, 2026-11-21T22:47:15Z, "Merge pull request #1819 from mhvnsnt/no-temp-storage-law-20261121 — Add NO-TEMP-STORAGE law to AGENTS.md (owner 2026-11-21)". HEAD UNCHANGED since the 2565 baseline (same sha, same date, same docs-only merge) — no animation content touched.
- Open PRs: 46, unchanged vs 2565 baseline (same list incl. 1817, 1818). Full list saved in hidden_files/wh_batch2566_head_prs.json (739 B).
- Note: the 2565 baseline's head/PR block is preserved in wh_batch2565_land_fresh_upstream.json + wh_batch2565_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45 — matches the CMU 13_17 source named by the loader (see section 4) and the INVENTORY.md size for 13_17.bvh.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2566_land_loader_check.mts (adapted from the 2565 script, docstring corrected to GUARD, kept in the lane home). Log: wh_batch2566_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2565 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, 1687+ chars, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- GUARD family in the manifest (action guard / guard-sword): 3 clips, 3 distinct previews, all present on disk. All 3 viewed this run.
- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
- previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
- previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
- Extra (NOT in the manifest): previews/guard.png — md5 ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure in a boxing guard, arms up in front of the face, staggered stance, knees bent. Clearly a guard pose. This file is referenced by no manifest clip; it is an unreferenced alternate guard render, viewed because earlier runs counted it as a GUARD eye.
- GUARD-family eye-check: 3/3 manifest previews PASS + 1 unreferenced extra PASS. Count note: the 2573 check-only run claimed "5/5 GUARD manifest clips" — NOT adopted. The manifest holds exactly 3 guard-family clips (action guard/guard-sword); this run accounts for 4 eyes total (3 manifest + 1 unreferenced extra). No 5th guard preview is identified in the manifest or in previews/; the 2566 check-only run itself listed 4/4 (the same 4 md5s verified here).
- Contrast check (firsthand): GUARD previews show raised-arm defensive holds, clearly distinct from walk (foot on floor mid-stride), idle (standing still, arms down), run (airborne sprint lean), dance (raised-arm flourish/step), and attack-punch (single fist extended forward).

## 6. Sprite-run record for batch 2566 (absence inspected explicitly, not assumed)
- No sprite-run record naming batch 2566 was found: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2566" (grep -c returned 0). The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## 7. Live Pages (firsthand this run)
- curl ~01:03 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — standing blocker, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Republish is parent-owned, NOT this worker's job.

## 8. Landing
- Pre-land duplicate check (~01:00 UTC): no BATCH-2566* file on home and none in /tmp — clear to land under the DISTINCT filename BATCH-2566-LAND-SUMMARY.md.
- Landed: BATCH-2566-LAND-SUMMARY.md on home (this file). Size + md5 verified after writing (see section 9).
- Home BATCH-*-SUMMARY.md count: 2,429 -> 2,430. LAND summaries on home: 21 -> 22.

## 9. End probes + boot check
- End probe appends (worker series animw-1857a, ~01:05 UTC): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 00:45 UTC (reboot #55) — UNCHANGED. No new collapse.
- Disk: 75% used / 38G free at end. No EDQUOT during this run.

## 10. Next dispatch (settled)
- Next batch: 2567 SIT (settled rotation: 2566 GUARD -> 2567 SIT -> 2568 WALK). Re-land queue after this landing, worker frame: 2567 owed (2567 SIT), oldest first, fresh re-run from sources — never copy-backs from destroyed /tmp records. Parent frame additionally counts 2571-2583 (no home files) — NOT reconciled here.
- Slot-number dispute note for the parent: this run landed 2566 GUARD per the settled rotation proved by landed files (see the slot-number note above). If the parent's event-59 "2566 ATTACK-PUNCH" numbering is the one to follow, the correction should say which landed file to rename and why the 2565/2568/2569/2570 rotation lines (parent dispatch) read otherwise — this run does not rename anything on its own.
