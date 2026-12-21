# Batch 2247 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 17:37–17:45 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All outputs /tmp-only — home disk EDQUOT-blocked, owed re-landing on clearance.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2247_check_run.py (pre-authored by the 2246 run). Diff vs the 2239 record (latest record on home disk; the 2240–2246 records are all /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 219th consecutive identical record (2247 == 2246 == ... == 2028; 2246 was the 218th). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2246–2152), /tmp-only: /tmp/wh_batch2247_fresh_upstream.json (8,196 B). The check script's home-write attempt failed with Errno 122 Disk quota exceeded, confirming the block from a third path (after the two probe pairs below).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota state (QUOTA #48 still blocked)

- Home-write probes this run, two FULL-FAIL pairs: probe-2241 (hidden_files, create EDQUOT) and probe-2241b (hidden_files, create rc=1 + append rc=1, both EDQUOT, no file landed), plus probe-2241c (western-heart-anims dir, create rc=1 EDQUOT) — block is quota-wide, not directory-specific. No clearance claimed.
- The 2246 summary's continuous-block reading stands (blocked since ~15:37; the ~15:31 clearance held only ~5–6 min), supported by the unbroken FULL-FAIL probe chain 15:37 (2241), 16:27 (2244), 16:47 (2245), 17:17 (2240 addendum), 17:25 (parent), 17:27 (2246), 17:37–17:38 (this run). Collapse count stays SIX (no #49 numbering). This run does not adjudicate the 17:25 parent log's alternate onset framing; it reports only its own FULL-FAIL probes.
- df at run time: /home/hatch 76% (37G free) — per-user quota, not space.
- /tmp at 277 files at this run's check; no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).

## 3. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2246).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (A_TPose (UAL2), Idle_No_Loop (UAL2) — the Idle_No_Loop entry is STALE, see §4).
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — block): previews/attack-block.png intact (640x640, 347,291 bytes, sha256 4f8452a313046b7a98ebf2ce5b97a758a6d42e94280223bcc33ef622dcf0d2dc) — FK stick figure standing upright, one arm raised and bent in front of the body in a blocking posture, legs in a fighting stance, consistent with a block frame (CMU 144_07/144_26), and distinct from the talk family checked in run 2246, the punch family in 2245, the sit family in 2244, the guard family in 2243, the walk-carry family in 2242, the run family in 2241, the idle family in 2239, the wave family in 2238, and the drink family in 2237. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored to /tmp (home blocked): /tmp/wh_batch2248_check_run.py — diffs vs the latest landed record (2247 if it lands on home, else the /tmp 2247 record, else 2246–2239).

## 4. Pending-count corroboration (carried, not re-litigated)

- Genuinely unwired distinct actions = 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose), matching counts.pending_actions 4; verified independently in 2244/2245/2246 and in the 2240 addendum (Idle_No_Loop IS wired as ual2-reaction-no, batch 7, partial-direct-preview). No new claim this run.
- STALE TEXT STILL OWED (file correction, not verification): `wiring-manifest.json` `batch4_not_wired` still lists Idle_No_Loop (UAL2) as unwired, and `wiring-loader.ts` comments still say "Idle_No_Loop not wired" / "Pending list is now complete and explicit (5 entries)". NO files were edited this run — home writes are EDQUOT-blocked, so the correction cannot land now. A clearance run should delete the stale `batch4_not_wired` Idle_No_Loop entry, fix the loader comments, and note the new manifest md5 (it will change from e8424d87...); no count changes are needed (counts already say 4).

## 5. Owed re-landing (on next clearance)

- All items in the 2246 summary §5, plus this run's:
- /tmp/wh_batch2247_fresh_upstream.json -> hidden_files/wh_batch2247_fresh_upstream.json
- /tmp/BATCH-2247-SUMMARY.md -> western-heart-anims/BATCH-2247-SUMMARY.md
- /tmp/wh_batch2248_check_run.py -> hidden_files/wh_batch2248_check_run.py
- Daily-log entry for this run (~/memory/2026-11-16.md) — home append attempted this run and failed EDQUOT (see below); substance is in this summary + the run's final message. (The 2240 addendum at 17:17 is also /tmp-only: /tmp/BATCH-2240-ADDENDUM-1717.md.)

## 6. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2240-SUMMARY.md` never landed on home disk: the 2240 run hit home-create EDQUOT and its summary went to /tmp, which was wiped in /tmp wipe #28 ~15:29–15:30. Its fresh upstream record was likewise /tmp-only and wiped. A /tmp copy of a 2240 summary re-appeared at 23:09 UTC (6,590 B) from a later re-run; it is /tmp-only.
- `BATCH-2241-SUMMARY.md` + `wh_batch2241_fresh_upstream.json` + `wh_batch2242_check_run.py` remain /tmp-only (home EDQUOT at 2241 run time); re-landing is owed on clearance — see §5. Same for the 2242–2247 records and summaries.
- `BATCH-2127-SUMMARY.md` never landed on home disk (EDQUOT ~03:27–03:28, /tmp copy lost to wipe #10). Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json), so no upstream conclusion depends on the missing summary.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present.
