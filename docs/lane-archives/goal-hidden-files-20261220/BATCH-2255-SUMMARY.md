# Batch 2255 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 20:47–20:52 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2255_check_run.py (pre-authored by the 2254 run). Diff vs the 2239 landed record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 226th consecutive identical verified record (2255 == 2254 == ... == 2028; the chain is unbroken through 2250 as well). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2254–2152), verified on disk after write (in /tmp; home write failed EDQUOT, Errno 122).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- QUOTA #48 block PERSISTS: home create probes FAILED EDQUOT twice this run (worker-probe-2047a, worker-probe-2047b, ~20:47–20:48 CST); the check script's home write failed Errno 122 the same minute. Three independent home-write failures this run. The ~15:31–15:32 clearance held only ~5–6 min (2241 run verdict; probes ~15:37–15:38 already FULL-FAIL); block onset ~15:37–15:38, now holding ~5h10m. Collapse count stays SIX (same #48 arc, flapping — no #49 numbering per the 15:25 run-log adjudication). This run's artifacts are /tmp-only and owed re-landing on clearance.
- FLAP EVIDENCE (NOT clearance, same class as the 06:52 CREATE_OK / 14:46 same-size-overwrite precedents): a parallel run's gh_check_2045.out.json landed on home at 20:47:42 CST and parent-probe-1825.txt was appended at 20:47:31 CST (sprite-art probes 2046a/b in the tail) while this run's probes failed ~1 minute later. Whether the gh_check file was a fresh create or an overwrite of an existing file cannot be distinguished from its mtime alone; either way it is a home write landing inside the block window, not clearance evidence. No two consecutive FULL-OK probe pairs from any run this window.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2254).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired. PENDING-COUNT RE-VERIFIED FIRSTHAND AGAIN THIS RUN (same as 2249, 2251, 2252, 2253, 2254): Idle_No_Loop IS wired as clip ual2-reaction-no, so genuinely unwired pending is 4, not 5 — the "5 distinct" standing record double-counts Idle_No_Loop via the stale batch4_not_wired entry; manifest counts.pending_actions = 4. Stale-entry removal is verified-ready but NOT done in this run (home writes blocked; the edit belongs in a run that can write the manifest, re-verify, and announce the new md5).
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — sit): previews/b5-sit-1305-2501-side.png intact (640x640, 332,815 bytes, sha256 0e69b7035e9251b65c3adade8bce5905009909ab2819d51ee4a8a89b5fd15570) — FK stick-figure mannequin in a seated side-view pose, torso upright, hips bent ~90°, one leg extended forward/down with foot visible, the other bent under, arms resting; consistent with the CMU 13_05 sit take and distinct from the walk family checked in run 2254, the run family in 2253, the guard family in 2252, the talk family in 2251, the reaction-no bowed-head pose in 2249, the idle pose in 2239, the wave family in 2238, and the drink family in 2237. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).
- Next run's check script pre-authored: /tmp/wh_batch2256_check_run.py (diffs vs the 2255 /tmp record; home landing owed).

## 3. Repo / Pages (read from the parallel 20:45 run's fresh record — not re-fetched by this run)

- hidden_files/gh_check_2045.out.json (landed on home 20:47:42 CST, the flap write above): main 76adf22d, 2026-11-13T16:43:40Z, "Merge pull request #427 ... Wire Mythar R5-047", pushed_at unchanged 2026-11-13T16:43:40Z. Open PRs 12, same set: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. No PR merged since the last check. Pages 404 (API /pages 404; gh-pages branch 404).

## 4. Quota / /tmp state

- Home writes blocked (EDQUOT); df at run time: /home/hatch 76% (37G free) — quota, not space.
- /tmp at 686 files at run start; no new wipe observed during this run's window (wipe count stays TWENTY-EIGHT; 2249/2250/2251/2252/2253/2254 /tmp files all intact).
- Owed re-landing on clearance (all /tmp-only): /tmp/BATCH-2255-SUMMARY.md, /tmp/wh_batch2255_fresh_upstream.json, /tmp/wh_batch2256_check_run.py, /tmp/wh_batch2255_memlog_entry.md (this entry). Plus the still-owed 2241–2254 sets and the 2250 record. Daily-log append to ~/memory/2026-11-16.md also owed (home writes blocked; append attempt not retried — it would fail the same way).
- No goal timeline entry from this run — state unchanged since the 2254 run 6 minutes earlier already covered it; this is a no-op verification run, suppressed per precedent.

## 5. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2240-SUMMARY.md` never landed on home disk: the 2240 run hit home-create EDQUOT and its summary went to /tmp, which was wiped in /tmp wipe #28 ~15:29–15:30. Its fresh upstream record was likewise /tmp-only and wiped. No 2240 summary is fabricated here; the 2240 run's verdict (212th consecutive identical record, local state verified) survives in the daily log + goal entries.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
- `BATCH-2127-SUMMARY.md` never landed on home disk (EDQUOT ~03:27–03:28, /tmp copy lost to wipe #10). Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
