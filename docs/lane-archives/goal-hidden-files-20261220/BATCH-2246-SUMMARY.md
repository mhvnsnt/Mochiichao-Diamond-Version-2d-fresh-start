# Batch 2246 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 17:27–17:36 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All outputs /tmp-only — home disk EDQUOT-blocked, owed re-landing on clearance.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2246_check_run.py (pre-authored by the 2245 run). Diff vs the 2239 record (latest record on home disk; the 2240–2245 records are all /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 218th consecutive identical record (2246 == 2245 == ... == 2028; 2245 was the 217th). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2245–2152), /tmp-only: /tmp/wh_batch2246_fresh_upstream.json (8,196 B). The check script's home-write attempt failed with Errno 122 Disk quota exceeded, confirming the block from a second path.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- NOTE on this run's first fetch: before finding the 2245/2246 records, this run executed the still-present /tmp/wh_batch2241_check_run.py. It re-fetched the same 6 dirs and rewrote /tmp/wh_batch2241_fresh_upstream.json with byte-identical content (md5 81dbbd3c... unchanged, 8,196 B) — no record harmed; the 2246 script above then produced the 2246 record. The 2241 summary in /tmp is the 15:37 run's, not this run's.

## 2. Quota state (QUOTA #48 still blocked)

- Home-write probe this run (hidden_files): batch2241-probe-a FULL-FAIL (create rc=1 + append rc=1, both EDQUOT, ~17:27 CST). /tmp control probe FULL-OK. Home writes blocked at run time; no clearance claimed.
- The 17:25 parent run-log (/tmp/run-log-20261116-1725-collapse.md) records a collapse onset ~17:24–17:25 with last good home write ~17:24 (mtime-based, with the same-size-overwrite caveat flagged as unresolved in that log). The 2245 summary retains the continuous-block reading (blocked since ~15:37; the ~15:31 clearance held only ~5–6 min), supported by the unbroken FULL-FAIL probe chain 15:37 (2241), 16:27 (2244), 16:47 (2245), 17:17 (2240 addendum), 17:25 (parent), 17:27 (this run). This run does not adjudicate between the two framings; it reports only its own FULL-FAIL probe. Collapse count stays SIX (per the 15:25 run-log adjudication; no #49 numbering). The 17:25 parent log's "collapse #7 of the day arc" phrasing is that log's own day-arc count, not an incident renumbering.
- df at run time: /home/hatch 76% (37G free) — per-user quota, not space.
- /tmp at 247 files at run start, 265 mid-run (regrowth from other lanes); no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).

## 3. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2245).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions (independently corroborated this run — see §4): 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (A_TPose (UAL2), Idle_No_Loop (UAL2) — the Idle_No_Loop entry is STALE, see §4).
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — talk): previews/b5-talk-1808-1251.png intact (640x640, 337,716 bytes, sha256 6072490da888449d418c7b87735ede52cf189a63dc21377c3e0d8540f5c31f34) — FK stick figure standing upright, both arms raised with hands up at shoulder/head height in a gesturing pose, consistent with a talk_gesture frame (CMU 18_08), and distinct from the punch family checked in run 2245, the sit family in 2244, the guard family in 2243, the walk-carry family in 2242, the run family in 2241, the idle family in 2239, the wave family in 2238, and the drink family in 2237. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored to /tmp (home blocked): /tmp/wh_batch2247_check_run.py — diffs vs the latest landed record (2246 if it lands on home, else the /tmp 2246 record, else 2245–2239).

## 4. Pending-count corroboration (independent, this run)

- This run re-verified the 2240-addendum (17:17) resolution from the manifest directly, before reading that addendum: clip `ual2-reaction-no` (action `reaction-no`, clip_name `Idle_No_Loop`, source `staging-ual2/public/motion/ual/UAL2_Standard.glb`, verification `partial-direct-preview`, preview `previews/b7-ual2-Idle_No_Loop-14-front.png`) IS wired — exactly one clip has action `reaction-no`, and `reaction-no` / `Idle_No_Loop` appears in NO pending entry. The draft loader (`wiring-loader.ts`) loads the manifest's clips array at runtime, so `reaction-no` resolves through the loader by construction; only comments carry the stale text. Genuinely unwired distinct actions = 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose); the manifest's own `counts.pending_actions` already says 4. This run's verification agrees with the 2240 addendum and the 2244/2245 summaries — no new claim.
- STALE TEXT STILL OWED (file correction, not verification): `wiring-manifest.json` `batch4_not_wired` still lists Idle_No_Loop (UAL2) as unwired, and `wiring-loader.ts` comments still say "Idle_No_Loop not wired" / "Pending list is now complete and explicit (5 entries)" (lines 21/31/42). NO files were edited this run — home writes are EDQUOT-blocked, so the correction cannot land now. A clearance run should delete the stale `batch4_not_wired` Idle_No_Loop entry, fix the loader comments, and note the new manifest md5 (it will change from e8424d87...); no count changes are needed (counts already say 4).

## 5. Owed re-landing (on next clearance)

- /tmp/wh_batch2241_fresh_upstream.json -> hidden_files/wh_batch2241_fresh_upstream.json (still owed from 2241; re-fetched byte-identical this run)
- /tmp/BATCH-2241-SUMMARY.md -> western-heart-anims/BATCH-2241-SUMMARY.md (still owed from 2241)
- /tmp/wh_batch2242_check_run.py -> hidden_files/wh_batch2242_check_run.py (still owed from 2241)
- /tmp/wh_batch2242_fresh_upstream.json -> hidden_files/wh_batch2242_fresh_upstream.json
- /tmp/BATCH-2242-SUMMARY.md -> western-heart-anims/BATCH-2242-SUMMARY.md
- /tmp/wh_batch2243_check_run.py -> hidden_files/wh_batch2243_check_run.py
- /tmp/wh_batch2243_fresh_upstream.json -> hidden_files/wh_batch2243_fresh_upstream.json
- /tmp/BATCH-2243-SUMMARY.md -> western-heart-anims/BATCH-2243-SUMMARY.md
- /tmp/wh_batch2244_check_run.py -> hidden_files/wh_batch2244_check_run.py
- /tmp/wh_batch2244_fresh_upstream.json -> hidden_files/wh_batch2244_fresh_upstream.json
- /tmp/BATCH-2244-SUMMARY.md -> western-heart-anims/BATCH-2244-SUMMARY.md
- /tmp/wh_batch2245_check_run.py -> hidden_files/wh_batch2245_check_run.py
- /tmp/wh_batch2245_fresh_upstream.json -> hidden_files/wh_batch2245_fresh_upstream.json
- /tmp/BATCH-2245-SUMMARY.md -> western-heart-anims/BATCH-2245-SUMMARY.md
- /tmp/wh_batch2246_check_run.py -> hidden_files/wh_batch2246_check_run.py
- /tmp/wh_batch2246_fresh_upstream.json -> hidden_files/wh_batch2246_fresh_upstream.json
- /tmp/BATCH-2246-SUMMARY.md -> western-heart-anims/BATCH-2246-SUMMARY.md
- /tmp/wh_batch2247_check_run.py -> hidden_files/wh_batch2247_check_run.py
- Daily-log entry for this run (~/memory/2026-11-16.md) — home append blocked; substance is in this summary + the run's final message. (The 2240 addendum at 17:17 is also /tmp-only: /tmp/BATCH-2240-ADDENDUM-1717.md.)

## 6. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2240-SUMMARY.md` never landed on home disk: the 2240 run hit home-create EDQUOT and its summary went to /tmp, which was wiped in /tmp wipe #28 ~15:29–15:30. Its fresh upstream record was likewise /tmp-only and wiped. No 2240 summary is fabricated here; the 2240 run's verdict (212th consecutive identical record, local state verified) survives in the daily log + goal entries. A /tmp copy of a 2240 summary re-appeared at 17:09 UTC (23:09 UTC file, 6,590 B) from a later re-run; it is /tmp-only.
- `BATCH-2241-SUMMARY.md` + `wh_batch2241_fresh_upstream.json` + `wh_batch2242_check_run.py` remain /tmp-only (home EDQUOT at 2241 run time); re-landing is owed on clearance — see §5.
- `BATCH-2127-SUMMARY.md` never landed on home disk (EDQUOT ~03:27–03:28, /tmp copy lost to wipe #10). Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json), so no upstream conclusion depends on the missing summary.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present.
