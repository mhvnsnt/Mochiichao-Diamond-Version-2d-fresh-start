# Batch 2240 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 21:07-21:10 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. HOME WRITES BLOCKED (QUOTA #48) — this summary lives in /tmp only; do NOT treat its absence from home disk as a missing run.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via hidden_files/wh_batch2240_check_run.py (pre-authored by the 2239 run). Diff vs the 2239 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 213th consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238-2239). Record landed /tmp only: /tmp/wh_batch2240_fresh_upstream.json (home write failed EDQUOT).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073-2239).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in pending_not_wired (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in batch4_not_wired = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired. (Standing dispute carried: worker claim genuinely-unwired pending is 4 not 5 — Idle_No_Loop wired in batch 7 as ual2-reaction-no; record stays 5 distinct until verified.)
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — walk): previews/b5-walk-0201-173-side.png intact (640x640, 319,455 bytes, sha256 ff90477d5ce64db369f845d80cf999f3493495cc61ccad07bca489bc7dda182f) — stick mannequin mid-stride side view, one leg forward extended, one trailing back, arms counter-swing, consistent with CMU 02_01 walk frame 173, and distinct from the idle family checked in run 2239, wave in 2238, drink in 2237, front-kick in 2236, sword-heavy in 2235, roll in 2234, consume in 2233, tree-chopping in 2232, react_laugh in 2231, hit in 2230. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).
- Next run's check script NOT pre-authored: wh_batch2241_check_run.py could not land (home creates blocked). Next run should re-run wh_batch2240_check_run.py (still on home disk) or author the 2241 script once creates clear.

## 3. Quota / /tmp state

- QUOTA #48 block persists, flapping since ~13:47 (~7h20m at this run); collapse count stays 6, /tmp wipes stay 28. Home CREATE failed EDQUOT in both home dirs probed (hidden_files + western-heart-anims); even an append to the existing ~/memory/2026-11-16.md failed EDQUOT this run (flap currently in fail phase). /tmp writes OK (probe + upstream record + this summary). /tmp at 735 files / 46% at run time; no wipe observed during this run's window.
- df at run time: /home/hatch 76% (37G free) — quota, not space.

## 4. Bookkeeping anomalies (non-blocking, carried)

- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28, /tmp copy lost to wipe #10); its upstream record DID land. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- BATCH-2073-SUMMARY.md never landed; only its memlog line survives.
- wh_batch2029_fresh_upstream.json remains absent from hidden_files/ even though the 2029 summary states it was written there.
- This run adds: BATCH-2240-SUMMARY.md + wh_batch2240_fresh_upstream.json exist in /tmp only (not on home); the memory-log append for this run also failed EDQUOT, so this /tmp summary + the run's final message are the only records. No 2240 record is fabricated on home disk.
