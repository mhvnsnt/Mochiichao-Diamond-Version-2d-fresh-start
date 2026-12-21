# Batch 2204 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 03:37–03:39 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via hidden_files/wh_batch2204_check_run.py. Diff vs the 2203 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 176th consecutive identical record (2204 == 2203 == ... == 2028; the 2080/2081 records never landed on home disk — /tmp-only copies lost to /tmp non-persistence — but the 2081 run verified 2081 == 2080 == 2079, so diffing vs 2079 is equivalent when all 6 dirs are identical). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2203–2152), verified on disk after write.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Home write of the fresh record SUCCEEDED this run (wh_batch2204_fresh_upstream.json on home disk, md5 verified after write). Quota holding so far this run; no EDQUOT encountered.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2203).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — yes/nod): previews/b4-ual2-Yes.png intact (640x640, 373,633 bytes, md5 8470e43fc6e8142a34308e0285442dd6) — orange jointed mannequin standing, head bowed slightly down in a nod, right hand raised near the face/chest, left arm relaxed at the side, legs in a neutral stance, consistent with the wired Quaternius Yes nod/agree clip, and distinct from the pistol family checked in run 2203, the shield family in 2202, the spell family in 2201, the melee family in 2200, the farm family in 2199, the climb family in 2198, the swim family in 2197, the driving family in 2196, the roll family in 2195, the sword family in 2194, the call family in 2193, the slide family in 2192, the crouch family in 2191, the block family in 2190, the jump family in 2189, the zombie-walk family in 2188, the kick family in 2187, the punch family in 2186, the sit family in 2185, the hit family in 2184, the react_anger family in 2183, the drink family in 2182, the talk family in 2181, the wave family in 2180, the guard family in 2179, the run family in 2178, the walk family in 2177, the dance family in 2176, the react_laugh family in 2175, the prefight_intro family in 2174, the sit_stand family in 2173, and the idle family in 2172. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Quota (QUOTA #48 — collapsed ~03:20, cleared ~03:25–03:30; holding this run)

- Parent-verified correction received during this run (MEMORY.md update): QUOTA #48 COLLAPSED ~03:20 on 2026-11-16 (three FULL-FAIL pairs; parent probe 0324 FULL-FAIL, last good home write ~03:17–03:18) and CLEARED ~03:25–03:30 (three consecutive FULL-OK pairs: parallel-parent probe 0330, worker 0335, parent 0337). The ~23:26 clearance ended ~03:18–03:20 after holding ~3h52m–3h54m; the block lasted only ~7 min. The 03:35 worker's "clearance holding ~4h09m since ~23:26" is WRONG — the current clearance is new, ~03:25–03:30.
- No EDQUOT encountered this run: the check script's home write succeeded (~03:38), and all home reads/writes held, consistent with the new clearance holding. df at run time: /home/hatch 75% (38G free) — quota, not space. Next run should watch whether writes hold or the block returns.

## 4. /tmp wipe — TWENTY-SECOND, ~03:24–03:27 CST 2026-11-16 (parent-verified correction)

- Parent-verified: /tmp 96 files at 03:24 (incl. the 0320 collapse records), 9 files at 03:37, socket dirs 09:27 UTC. The wipe window is ~03:24–03:27 — this CORRECTS the ~03:09–03:27 window recorded in 2203 (which only bounded it by the 2202 run's last sighting). /tmp collapse records + a /tmp copy of wh_batch2203_summary.md were lost; no substance lost (both 0320 files read in full before the wipe; substance in conversation + goal entries). The home-disk BATCH-2203-SUMMARY.md survived and was read this run.
- No wipe observed in this run's own window (~03:37–03:39): /tmp populated at run start and still populated at run end with the same files.

## 5. Bookkeeping anomalies (non-blocking, carried)

- /tmp wipe count discrepancy, carried unresolved: this lane's summaries now record twenty-two wipes per parent-verified numbering (21st ~01:20–01:25, 22nd ~03:24–03:27, both 2026-11-16 — window corrected this run from 2203's ~03:09–03:27); flagged for the parent to reconcile.
- `BATCH-2127-SUMMARY.md` never landed on home disk: the 2127 run hit home-create EDQUOT at ~03:27–03:28 (QUOTA #48 narrowing onset) and its summary went to /tmp, which was wiped in the tenth /tmp wipe ~04:18–04:26. Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json, md5 81dbbd3c… verified in the 2128 run), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2204 records are present. No conclusion depends on that file.
- `BATCH-2039-SUMMARY.md` was never written (carried from 2040). No information is lost (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2039 summary is fabricated here.
- This run is numbered 2204 per the batch sequence (2203 ran ~03:27–03:29 CST 2026-11-16; this run scheduled 03:37:10 CST 2026-11-16).

## 6. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2205_check_run.py is ready (OUT 2205, PREV 2204, home paths primary with /tmp fallback; fetch + diff in one script).
