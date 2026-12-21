# Batch 2256 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 ~20:57–21:01 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All artifacts /tmp-only (home EDQUOT-blocked, see §3); owed re-landing on clearance.
- Numbering note: this run is batch 2256, not 2250 — the 20:07 run already completed batch 2250 (kick-family eye-check, /tmp/BATCH-2250-SUMMARY.md) and batches 2251–2255 ran 20:17–20:52 in parallel slots. This run began by executing the 2250 script (same identical result) before finding the 2250–2255 summaries; the 2256 script (pre-authored by the 2255 run) was then executed as the run's own check. No conclusion depends on the duplicate execution — both fetches returned the same md5.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2256_check_run.py (pre-authored by the 2255 run). Diff vs the 2239 record (last record on home disk; the 2240–2255 records are /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 227th consecutive identical record by the 2250-run chain (2250 was the 222nd; the 2255 summary records 226th — a one-count ambiguity from the duplicate 2251 numbering, see §5; the md5 identity is unaffected). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2255–2152), /tmp-only: /tmp/wh_batch2256_fresh_upstream.json (8,196 B).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2255).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (A_TPose (UAL2) + stale Idle_No_Loop (UAL2) — genuinely unwired distinct actions = 4, verified firsthand in 2249 and re-verified in 2251–2255; the stale-entry correction is still owed, see §4).
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (this run's rotated family — jump): previews/b3-quat-Jump_Loop.png intact (640x640 RGBA, 380,011 bytes, sha256 4ad7ae3c65354ba3d78ff2bf7dedc134bf721cbe3cd8a158f15feb0042e0e6f0) — orange jointed mannequin mid-air, knees bent, arms out to the sides, feet clearly off the ground plane, consistent with a jump-loop airborne frame, and distinct from the sit family checked in run 2255, the walk family in 2254, the run family in 2253, the guard family in 2252, the talk family in 2251, the kick family in 2250, the reaction-no family in 2249, and the idle family in 2239. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored: /tmp/wh_batch2257_check_run.py (diffs vs the 2256 record first, then 2255–2239; syntax-checked).

## 3. Quota / /tmp state

- QUOTA #48 block PERSISTS (onset ~13:47, collapse count stays SIX; the ~15:31 "clearance" was a flap). This run's probes: two consecutive FULL-FAIL pairs (create + append both EDQUOT ~20:57–20:58); the 2256 check script's home-write attempt failed Errno 122 from a third path; the daily-log home append was attempted once and failed EDQUOT. Two-consecutive-FULL-OK-pairs clearance gate NOT met. No verified home-write clearance since ~15:31 (flap).
- Probe-label slip (this run, no file harmed): the two probe pairs were written under the batch-2250 label (2250a/2250b) because this run began as batch 2250 before the 2250–2255 summaries were found. Neither probe file landed (both EDQUOT), so no file on disk carries the wrong label; the substance is two FULL-FAIL pairs at ~20:57–20:58, recorded here under batch 2256.
- /tmp 710 files at run start, 714+ at run end (regrowth from other lanes); no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).
- df at run time: /home/hatch 76% (37G free) — per-user quota, not space.

## 4. Pending-count discrepancy — carried (verified in 2249, correction still owed)

- Genuinely unwired distinct actions = 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose); manifest `counts.pending_actions` = 4. The `batch4_not_wired` Idle_No_Loop (UAL2) entry is stale — clip `ual2-reaction-no` IS wired (batch 7, preview b7-ual2-Idle_No_Loop-14-front.png).
- STALE-ENTRY CORRECTION STILL OWED (not done in this run): remove the stale Idle_No_Loop entry from `batch4_not_wired` in wiring-manifest.json and fix the `wiring-loader.ts` comments ("Idle_No_Loop not wired" / "5 entries") — verified-ready, but left unedited because home writes are EDQUOT-blocked and parallel runs re-verify manifest md5 e8424d87 every 10 minutes; the edit belongs in a run that can re-verify and announce the new md5. No manifest/inventory files were edited this run.

## 5. Bookkeeping anomalies (non-blocking, carried)

- Duplicate 2251 numbering: two batch-2251 summaries exist in /tmp (18:54 and 20:17 runs). This is why the consecutive-identical-record count differs by one between the 2250 chain (2256 = 227th) and the 2255 summary (2255 = 226th). No upstream conclusion depends on the count; md5 81dbbd3c is identical across all records.
- This run overwrote /tmp/wh_batch2251_check_run.py at ~20:59 CST with a sed-derived copy (batch number + PREV chain updated from the 2250 script). The 2251 run had already completed (20:17) using its own script path, and the 2252+ scripts were authored by later runs, so no run consumed the overwritten copy; the replacement is functionally equivalent (same 6 dirs, same PREV chain 2250→2239). No record was harmed.
- `BATCH-2127-SUMMARY.md` never landed on home disk (see 2239 §4); only its memlog line survives. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
- Batch 2240–2255 artifacts are all /tmp-only (summaries, fresh upstream records, check scripts) and owed re-landing to home on a verified clearance, along with this run's: /tmp/BATCH-2256-SUMMARY.md, /tmp/wh_batch2256_fresh_upstream.json, /tmp/wh_batch2257_check_run.py, /tmp/wh_batch2256_memlog_entry.md. Daily-log entry for this run (~/memory/2026-11-16.md) — home append attempted once and failed EDQUOT; substance is in /tmp/wh_batch2256_memlog_entry.md + this summary + the run's final message.
