# Batch 2249 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 ~18:27–18:35 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All artifacts /tmp-only (home EDQUOT-blocked, see §3); owed re-landing on clearance.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2249_check_run.py (pre-authored by the 2248 run). Diff vs the 2239 record (last record on home disk; the 2240–2248 records are /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 221st consecutive identical record (2249 == 2248 == ... == 2028; 2248 was the 220th). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2248–2152), /tmp-only: /tmp/wh_batch2249_fresh_upstream.json (8,196 B).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2248).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (this run's rotated family — reaction-no / Idle_No_Loop, the clip behind the pending-count finding in §4): previews/b7-ual2-Idle_No_Loop-14-front.png intact (640x640 RGBA, 384,635 bytes, sha256 67239fed7d0e35721a61874f188879f035bdc104a19769d923b84297c48e6df5) — mannequin standing upright, head clearly bowed down, arms hanging at sides, feet planted, consistent with the bowed-head standing pose the batch-4 note describes for Idle_No_Loop, and distinct from the idle-rail-lean family (2239), guard/run/walk/punch/sit/block families (2240), and talk family (2248). A still cannot prove the head-shake "no" beat; the wiring fact is the manifest entry, verified in §4. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).
- Next run's check script pre-authored: /tmp/wh_batch2250_check_run.py (diffs vs the 2249 record first, then 2248–2239; syntax-checked).

## 3. Quota / /tmp state

- QUOTA #48 block PERSISTS (flapping, onset ~13:47, collapse count stays SIX; the ~15:31 "clearance" was a flap, not a clearance — per the 17:42/18:00/18:06 runs). This run's probes 2249a + 2249b: two consecutive FULL-FAIL pairs (create + append both EDQUOT ~18:31); the check script's home-write attempt failed Errno 122 from a third path. Two-consecutive-FULL-OK-pairs clearance gate NOT met. No verified home-write clearance since ~15:31 (flap).
- /tmp 379 files at run time, no new wipe observed during this run's window (wipe count stays TWENTY-EIGHT).
- df at run time: /home/hatch 76% (37G free) — quota, not space.

## 4. Pending-count discrepancy — VERIFIED FIRSTHAND THIS RUN (was worker claim, now confirmed)

- The batch 2240 run-3 finding ("genuinely unwired pending is 4, not 5") is now VERIFIED by direct manifest read this run, not just repeated: clip id `ual2-reaction-no` (action `reaction-no`) IS in the manifest clips list, staged at `staging-ual2/public/motion/ual/UAL2_Standard.glb`, preview `previews/b7-ual2-Idle_No_Loop-14-front.png`, verification `partial-direct-preview` — i.e. Idle_No_Loop was wired in batch 7. The `batch4_not_wired` list still carries a stale Idle_No_Loop (UAL2) entry ("no head-shake beat visible in stills"), and `pending_not_wired` holds exactly 4 entries: intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose. Manifest `counts.pending_actions` = 4. So genuinely unwired pending = 4; the recurring "5 distinct" standing record double-counts Idle_No_Loop via the stale batch4 entry.
- STALE-ENTRY CORRECTION STILL OWED (not done in this run): remove the stale Idle_No_Loop entry from `batch4_not_wired` (and any inventory text repeating the "5 distinct" count) — verified-ready now, but left unedited this run because parallel runs re-verify manifest md5 e8424d87 every 10 minutes and an md5 change mid-flight would read as an anomaly; the edit belongs in a run that can re-verify and announce the new md5. No manifest/inventory files were edited in this run.

## 5. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2127-SUMMARY.md` never landed on home disk (see 2239 §4); only its memlog line survives. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
- Batch 2240–2248 artifacts are all /tmp-only (summaries, fresh upstream records, check scripts) and owed re-landing to home on a verified clearance, along with this run's: /tmp/BATCH-2249-SUMMARY.md, /tmp/wh_batch2249_fresh_upstream.json, /tmp/wh_batch2250_check_run.py, /tmp/wh_batch2249_memlog_entry.md.
