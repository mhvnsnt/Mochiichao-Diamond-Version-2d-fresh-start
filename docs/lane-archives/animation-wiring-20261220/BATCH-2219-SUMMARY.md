# Batch 2219 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 07:27–07:30 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via hidden_files/wh_batch2219_check_run.py. Diff vs the 2218 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 191st consecutive identical record (2219 == 2218 == ... == 2028; the 2080/2081 records never landed on home disk — /tmp-only copies lost to /tmp non-persistence — but the 2081 run verified 2081 == 2080 == 2079, so diffing vs 2079 is equivalent when all 6 dirs are identical). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2218–2152), verified on disk after write.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Home write of the fresh record SUCCEEDED this run (wh_batch2219_fresh_upstream.json on home disk, md5 verified after write). Quota holding so far this run; no EDQUOT encountered.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2218).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — wave): previews/b2-wave-1326-1350.png intact (640x640, 336,440 bytes, sha256 89c990220352c4fe6bde1f063dcc65c1daa186647840001dc3d7af5b80c2de32) — FK stick rig standing upright, one arm raised high in a wave, the other arm extended out to the side, legs straight in a relaxed stance, consistent with the wired wave clip (CMU 13_26, frame 1350), and distinct from the guard family checked in run 2218, the crouch family in 2217, the talk family in 2216, the punch family in 2215, the sit family in 2214, the idle family in 2213, the run family in 2212, the walk family in 2211, the dance family in 2210, the lay/rise family in 2209, the kneel/fixing family in 2208, the throw family in 2207, the attack-block family in 2206, the faint family in 2205, the yes/nod family in 2204, the pistol family in 2203, the shield family in 2202, the spell family in 2201, the melee family in 2200, the farm family in 2199, the climb family in 2198, the swim family in 2197, the driving family in 2196, the roll family in 2195, the sword family in 2194, the call family in 2193, the slide family in 2192, the crouch family in 2191, the block family in 2190, the jump family in 2189, the zombie-walk family in 2188, the kick family in 2187, the punch family in 2186, the sit family in 2185, the hit family in 2184, the react_anger family in 2183, the drink family in 2182, the talk family in 2181, the wave family in 2180, the guard family in 2179, the run family in 2178, the walk family in 2177, the dance family in 2176, the react_laugh family in 2175, the prefight_intro family in 2174, the sit_stand family in 2173, and the idle family in 2172. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Quota (QUOTA #48 — collapsed ~04:57, cleared ~05:27–05:29; holding this run)

- No EDQUOT encountered this run: the check script's home write succeeded (~07:28), a direct home probe write succeeded (~07:27), and all home reads/writes held, consistent with the clearance since ~05:27–05:29 holding (~2h00m so far). df at run time: /home/hatch 76% (37G free) — quota, not space. Next run should watch whether writes hold or the block returns.
- CORRECTION: batch 2218 §3's "new clearance holding (~3h01m so far)" conflates two clearances — the ~03:25–03:30 clearance ended ~04:57–04:58 (parent-verified collapse), and the current clearance began ~05:27–05:29. The correct holding time at 2218 was ~1h00m, and at this run ~2h00m.

## 4. /tmp state — TWENTY-FOURTH wipe, between ~06:29 and ~07:27

- At run start (~07:27) /tmp held 0 files; batch 2218 ended ~06:29 with 80 files (lane probe files + run logs 05:58–06:18). The wipe window is therefore ~06:29–07:27. No substance lost: home run logs intact; /tmp losses are transient curl outputs + lane probe files. Wipe count now TWENTY-FOUR (23rd was ~05:27–05:29, parent-verified). The 2219 check script and fresh upstream record landed on home disk directly, not /tmp, so nothing this run depends on /tmp.

## 5. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2127-SUMMARY.md` never landed on home disk: the 2127 run hit home-create EDQUOT at ~03:27–03:28 (QUOTA #48 narrowing onset) and its summary went to /tmp, which was wiped in the tenth /tmp wipe ~04:18–04:26. Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json, md5 81dbbd3c… verified in the 2128 run), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2219 records are present. No conclusion depends on that file.
