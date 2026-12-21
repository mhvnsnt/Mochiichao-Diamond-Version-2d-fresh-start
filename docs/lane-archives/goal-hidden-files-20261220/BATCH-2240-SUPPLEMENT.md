# Batch 2240 supplement — second verification pass (19:47–19:55 CST) + bookkeeping correction

- This run is a second, independent verification pass of batch 2240 (scheduled 19:47:10 CST, attempt 1), run after a parallel batch-2240 pass at 19:37–19:45 CST whose /tmp summary (`/tmp/BATCH-2240-SUMMARY.md`) this supplement accompanies. Every check below was re-run independently, not copied from the parallel pass.

## 1. Fresh upstream check (re-fetched live, verified directly)

- Re-ran hidden_files/wh_batch2240_check_run.py (pre-authored by the 2239 run). All 6 dirs IDENTICAL vs the 2239 record (name/sha/size/type) — 213th consecutive identical verification (the parallel pass counted 212th). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2239–2152). Record landed in /tmp only (`/tmp/wh_batch2240_fresh_upstream.json`, md5 verified on disk); the home write failed EDQUOT.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2239).
- Staging totals, recomputed from disk this run (find + du, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4. All 127 clips still retarget_status pending, 0 non-pending.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — guard, independently re-viewed this pass): previews/b2-guard-1317-3236.png intact (640x640, 343,278 bytes, sha256 62b25bd8aacc2827715a58aeb02c8dcd1aec8febfdbe9c6c2ed301e905baf042) — stick mannequin in a boxing guard stance, fists up near the face, elbows tucked, legs in a staggered fighting stance, consistent with the CMU 13_17 guard trim (frames 3176–3296), and distinct from the idle family checked in run 2239. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Quota state — CORRECTION to the clearance framing (block ongoing since ~13:47, not a new collapse)

- Two more FULL-FAIL probe pairs this run (worker-probe-2240a/b, ~19:48 CST: home create + append both EDQUOT, Errno 122). The parallel pass's probes ~19:37–19:38 also FULL-FAIL.
- The ~15:31–15:32 apparent clearance was a FLAP, not a clearance — established by the 18:00 autonomous-continue run (probes FAIL/FAIL/FAIL/OK/FAIL within ~5 min; two-consecutive-FULL-OK-pairs clearance gate never met) and the 17:48 UI-art run (a 4,643 B copy failed EDQUOT twice in the same minute an 11 B probe create + one-line append succeeded). QUOTA #48 block is ONGOING since ~13:47; collapse count stays SIX. Any "collapsed again ~19:44–19:48" framing (including this supplement's first draft) is SUPERSEDED by the ongoing-block reading — this pass is a continuation of the same block, not a seventh collapse.
- Memory-log append attempted this pass and FAILED (EDQUOT, ~19:54 CST); the parallel pass's attempt ~19:45 also failed. Substance is in this run's final message and this /tmp supplement.
- df at run time: /home/hatch 76% (37G free) — quota, not space.
- /tmp at 565 files at run end; no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).

## 4. Bookkeeping correction (verified this run — supersedes the "5 distinct pending" line in summaries 2230–2239 and the parallel 2240 pass)

- Genuinely unwired pending actions are **4, not 5**. Idle_No_Loop IS wired: clip `ual2-reaction-no`, action `reaction-no`, clip_name `Idle_No_Loop`, staged from `staging-ual2/public/motion/ual/UAL2_Standard.glb`, verification `partial-direct-preview`, preview `previews/b7-ual2-Idle_No_Loop-14-front.png` present on disk (second render `b7-ual2-Idle_No_Loop-20-front.png` also present). The `batch4_not_wired` entry for Idle_No_Loop is STALE — it predates the batch-7 wiring (head-yaw motion proof) and was never cleaned up. The manifest's own counts block already says `pending_actions: 4`, which agrees.
- Distinct genuinely-unwired actions (4): intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose. (A_TPose appears in both `pending_not_wired` and `batch4_not_wired` but is one distinct action.)
- The manifest itself was NOT edited this run (home writes blocked; and a manifest edit belongs in a clearance window, not a /tmp-only edit). A future run during a verified clearance should remove or annotate the stale `batch4_not_wired` Idle_No_Loop entry so the two lists agree.

## 5. Next-run prep and re-landing owed

- Next run's check script already pre-authored by the parallel pass: `/tmp/wh_batch2241_check_run.py` (3,070 B, verified present this pass; diffs vs the 2239 record). No new script authored this pass.
- Re-land on home disk on the next verified clearance: `/tmp/wh_batch2240_fresh_upstream.json`, `/tmp/BATCH-2240-SUMMARY.md` (parallel pass), this supplement.
- Bookkeeping anomalies carried from the 2239 summary §4 (2127 / 2080-2081 / 2073 / 2029 missing records) still stand; no conclusion depends on them.
