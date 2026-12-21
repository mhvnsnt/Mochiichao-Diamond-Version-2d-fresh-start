# Batch 2243 summary — animation wiring check (quota-blocked verification run)

- Date: 2026-11-16 16:17–16:20 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All outputs /tmp-only — home disk EDQUOT-blocked, owed re-landing on clearance.

## 1. Quota state (QUOTA #48 still collapsed / flapping)

- Home-write probes this run (hidden_files): 2243a FULL-FAIL, 2243b FULL-FAIL (both EDQUOT on create, ~16:18 CST). Two consecutive FULL-FAIL = collapse confirmed for this run.
- The ~15:31–15:32 clearance held only ~5–6 min (2241 run verdict); the 2242 run's probes at ~16:08 FULL-FAILed, and this run confirms home creates still fail at ~16:18. df at run time: /home/hatch 76% (37G free) — quota, not space.
- /tmp at 90 files at run start, 97 at run end (regrowth from other lanes); the 2241/2242 /tmp files still present, no wipe observed during this run's window (wipe count stays TWENTY-EIGHT). Collapse count stays SIX (per the 15:25 run-log adjudication, this arc is unstable flapping, not cleanly separated parent-verified collapses — no #49 numbering).

## 2. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2243_check_run.py (pre-authored by the 2242 run). Diff vs the 2239 record (last record on home disk; the 2241/2242 records were /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 215th consecutive identical record (2243 == 2242 == 2241 == 2240 == 2239 == ... == 2028). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2242–2152), /tmp-only: /tmp/wh_batch2243_fresh_upstream.json (8,196 B).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 3. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2242).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — guard): previews/b2-guard-1317-3236.png intact (640x640 RGBA, 343,278 bytes, sha256 62b25bd8aacc2827715a58aeb02c8dcd1aec8febfdbe9c6c2ed301e905baf042) — grey stick-figure mannequin in a guard stance, knees bent, one leg forward, arms raised in front of face/torso in a guard/block position, consistent with a guard pose, and distinct from the walk-carry family checked in run 2242, the run family in 2241, the idle family in 2239, the wave family in 2238, the drink family in 2237, the front-kick family in 2236, the sword-heavy family in 2235, the roll family in 2234, the consume family in 2233, the tree-chopping family in 2232, the react_laugh family in 2231, and the hit family in 2230. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored to /tmp (home blocked): /tmp/wh_batch2244_check_run.py — diffs vs the latest landed record (2243 if it lands on home, else 2242/2241/2239, else the /tmp 2243 record).

## 4. Owed re-landing (on next clearance)

- /tmp/wh_batch2241_fresh_upstream.json -> hidden_files/wh_batch2241_fresh_upstream.json (still owed from 2241)
- /tmp/BATCH-2241-SUMMARY.md -> western-heart-anims/BATCH-2241-SUMMARY.md (still owed from 2241)
- /tmp/wh_batch2242_check_run.py -> hidden_files/wh_batch2242_check_run.py (still owed from 2241)
- /tmp/wh_batch2242_fresh_upstream.json -> hidden_files/wh_batch2242_fresh_upstream.json
- /tmp/BATCH-2242-SUMMARY.md -> western-heart-anims/BATCH-2242-SUMMARY.md
- /tmp/wh_batch2243_check_run.py -> hidden_files/wh_batch2243_check_run.py
- /tmp/wh_batch2243_fresh_upstream.json -> hidden_files/wh_batch2243_fresh_upstream.json
- /tmp/BATCH-2243-SUMMARY.md -> western-heart-anims/BATCH-2243-SUMMARY.md
- /tmp/wh_batch2244_check_run.py -> hidden_files/wh_batch2244_check_run.py
- Daily-log entry for this run (~/memory/2026-11-16.md) — home append blocked; substance is in this summary + the run's final message.

## 5. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2240-SUMMARY.md` never landed on home disk: the 2240 run hit home-create EDQUOT and its summary went to /tmp, which was wiped in /tmp wipe #28 ~15:29–15:30. Its fresh upstream record was likewise /tmp-only and wiped. No 2240 summary is fabricated here; the 2240 run's verdict (212th consecutive identical record, local state verified) survives in the daily log + goal entries.
- `BATCH-2241-SUMMARY.md` + `wh_batch2241_fresh_upstream.json` + `wh_batch2242_check_run.py` remain /tmp-only (home EDQUOT at 2241 run time); re-landing is owed on clearance — see §4. No 2241 summary is fabricated here; the /tmp copy is the record.
- `BATCH-2127-SUMMARY.md` never landed on home disk (EDQUOT ~03:27–03:28, /tmp copy lost to wipe #10). Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json), so no upstream conclusion depends on the missing summary.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present.
