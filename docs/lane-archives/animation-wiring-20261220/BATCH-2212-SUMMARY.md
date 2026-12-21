# Batch 2212 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 05:27–05:29 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via hidden_files/wh_batch2212_check_run.py. Diff vs the 2211 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 184th consecutive identical record (2212 == 2211 == ... == 2028; the 2080/2081 records never landed on home disk — /tmp-only copies lost to /tmp non-persistence — but the 2081 run verified 2081 == 2080 == 2079, so diffing vs 2079 is equivalent when all 6 dirs are identical). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2211–2152), verified on disk after write.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Home write of the fresh record SUCCEEDED this run (wh_batch2212_fresh_upstream.json on home disk, md5 verified after write). Quota holding so far this run; no EDQUOT encountered.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2211).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — run): previews/run.png intact (640x640, 375,270 bytes, sha256 0a45247c325e9adea99487f93b14c3c006b221ae6f758022453905649c5cd8ac) — Quaternius rig in a mid-run stride, one leg forward / one trailing, arms pumping, forward lean, consistent with the wired run clip, and distinct from the walk family checked in run 2211, the dance family in 2210, the lay/rise family in 2209, the kneel/fixing family in 2208, the throw family in 2207, the attack-block family in 2206, the faint family in 2205, the yes/nod family in 2204, the pistol family in 2203, the shield family in 2202, the spell family in 2201, the melee family in 2200, the farm family in 2199, the climb family in 2198, the swim family in 2197, the driving family in 2196, the roll family in 2195, the sword family in 2194, the call family in 2193, the slide family in 2192, the crouch family in 2191, the block family in 2190, the jump family in 2189, the zombie-walk family in 2188, the kick family in 2187, the punch family in 2186, the sit family in 2185, the hit family in 2184, the react_anger family in 2183, the drink family in 2182, the talk family in 2181, the wave family in 2180, the guard family in 2179, the run family in 2178, the walk family in 2177, the dance family in 2176, the react_laugh family in 2175, the prefight_intro family in 2174, the sit_stand family in 2173, and the idle family in 2172. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Quota (QUOTA #48 — collapsed ~03:20, cleared ~03:25–03:30; holding this run)

- No EDQUOT encountered this run: the check script's home write succeeded (~05:28), and all home reads/writes held, consistent with the new clearance holding (~2h02m–2h03m so far). df at run time: /home/hatch 75% (38G free) — quota, not space. Next run should watch whether writes hold or the block returns.

## 4. /tmp state — near-empty at run start (possible TWENTY-THIRD wipe, ~04:50–05:27, unconfirmed cause)

- At run start (~05:27) /tmp held only system socket dirs (.ICE-unix, .X11-unix, .XIM-unix, .font-unix) and 3 apt files, all timestamped 11:27 UTC (05:27 CST) — i.e. created at this run's start, consistent with a fresh session start. Batch 2211 (~04:47–04:50) saw /tmp populated with 72 files. The prior content is gone; cause cannot be distinguished from this evidence alone (wipe vs VM/session restart — the fresh socket-dir timestamps point toward a session restart, but no restart is confirmed).
- No substance lost for this lane as far as can be told: home run-logs intact; /tmp in this era held only transient curl outputs + lane probe files. Recorded here as a candidate 23rd /tmp wipe, window ~04:50–05:27, for the parent to reconcile; wipe count stays TWENTY-TWO per parent-verified numbering until confirmed.

## 5. Bookkeeping anomalies (non-blocking, carried)

- /tmp wipe count discrepancy, carried unresolved: this lane's summaries now record twenty-two wipes per parent-verified numbering (21st ~01:20–01:25, 22nd ~03:24–03:27, both 2026-11-16); a candidate 23rd is flagged in §4 above for the parent to reconcile.
- `BATCH-2127-SUMMARY.md` never landed on home disk: the 2127 run hit home-create EDQUOT at ~03:27–03:28 (QUOTA #48 narrowing onset) and its summary went to /tmp, which was wiped in the tenth /tmp wipe ~04:18–04:26. Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json, md5 81dbbd3c… verified in the 2128 run), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2212 records are present. No conclusion depends on that file.
- `BATCH-2039-SUMMARY.md` was never written (carried from 2040). No information is lost (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2039 summary is fabricated here.
- This run is numbered 2212 per the batch sequence (2211 ran ~04:47–04:50 CST 2026-11-16; this run scheduled 05:27:10 CST 2026-11-16).

## 6. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2213_check_run.py is ready (OUT 2213, PREV 2212, home paths primary with /tmp fallback; fetch + diff in one script).
