# Batch 2253 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 19:57–20:00 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2253_check_run.py (pre-authored by the 2252 run). Diff vs the 2239 landed record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 224th consecutive identical verified record (2253 == 2252 == ... == 2028; the 2250 run's record is ABSENT — see §4 — so the chain counts verified records only: 2252 was the 223rd, this is the 224th). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2252–2152), verified on disk after write (in /tmp; home write failed EDQUOT).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- QUOTA #48 block PERSISTS: home create probe FAILED EDQUOT at ~19:57 (this run, worker-probe-2240a.txt — misnamed probe file, failure is real); check-script home write failed Errno 122. Two independent home-write failures this run. No verified clearance since the ~15:31 flap; block onset ~13:47, collapse count stays SIX. This run's artifacts are /tmp-only and owed re-landing on clearance.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2252).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired. PENDING-COUNT RE-VERIFIED FIRSTHAND AGAIN THIS RUN (same as 2249, 2251, 2252): Idle_No_Loop IS wired as clip ual2-reaction-no, so genuinely unwired pending is 4, not 5 — the "5 distinct" standing record double-counts Idle_No_Loop via the stale batch4_not_wired entry; manifest counts.pending_actions = 4. Stale-entry removal is verified-ready but NOT done in this run (home writes blocked; the edit belongs in a run that can write the manifest, re-verify, and announce the new md5).
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — run): previews/b5-run-0203-88-side.png intact (640x640, 332,679 bytes, sha256 2eeec6f88040723b2c4b7944f7b7c861760c164961e77a2c9370e931df90d11b) — FK stick-figure mannequin in a mid-stride run pose, one leg forward bent, one leg trailing extended, arms pumping bent at the elbows; consistent with the CMU 02_03 run take (clip cj-run-02-03, verified-direct-preview) and distinct from the guard family checked in run 2252, the talk family in 2251, the reaction-no bowed-head pose in 2249, the idle pose in 2239, the wave family in 2238, and the drink family in 2237. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).
- Next run's check script pre-authored: /tmp/wh_batch2254_check_run.py (diffs vs the 2253 /tmp record; home landing owed).

## 3. Quota / /tmp state

- Home writes blocked (EDQUOT); df at run time: /home/hatch 76% (37G free) — quota, not space.
- /tmp at 569 files at run start (498 at the 2252 check ~19:27; regrowth from other lanes' runs); 577 at run end; no new wipe observed during this run's window (wipe count stays TWENTY-EIGHT; 2249/2251/2252/2253 /tmp files all intact).
- Owed re-landing on clearance (all /tmp-only): /tmp/BATCH-2253-SUMMARY.md, /tmp/wh_batch2253_fresh_upstream.json, /tmp/wh_batch2254_check_run.py, /tmp/wh_batch2253_memlog_entry.md (this entry). Plus the still-owed 2249, 2251, 2252 sets and the 2250 gap (see §4). Daily-log append to ~/memory/2026-11-16.md also owed (home writes blocked; append attempt not retried — it would fail the same way).

## 4. Bookkeeping anomalies (non-blocking, carried)

- `wh_batch2250_fresh_upstream.json` does NOT exist on home disk or in /tmp, and no BATCH-2250-SUMMARY.md or 2250 memlog entry exists anywhere; only /tmp/wh_batch2250_check_run.py (pre-authored by the 2249 run) survives. No wipe explains the absence (wipe count unchanged, 2249 files intact), so the 2250 run's outcome is UNKNOWN — it may have errored before/during the fetch or been interrupted. No 2250 summary or record is fabricated here. The consecutive-identical chain counts verified records only (2252 = 223rd, 2253 = 224th).
- `BATCH-2127-SUMMARY.md` never landed on home disk: the 2127 run hit home-create EDQUOT at ~03:27–03:28 (QUOTA #48 narrowing onset) and its summary went to /tmp, which was wiped in the tenth /tmp wipe ~04:18–04:26. Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json, md5 81dbbd3c… verified in the 2128 run), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
