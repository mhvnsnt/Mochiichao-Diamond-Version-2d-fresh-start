# Batch 2250 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 ~20:07–20:15 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All artifacts /tmp-only (home EDQUOT-blocked, see §3); owed re-landing on clearance.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2250_check_run.py (pre-authored by the 2249 run). Diff vs the 2239 record (last record on home disk; the 2240–2249 records are /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 222nd consecutive identical record (2250 == 2249 == ... == 2028; 2249 was the 221st). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2249–2152), /tmp-only: /tmp/wh_batch2250_fresh_upstream.json (8,196 B).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- An independent inline fetch earlier in this run (before running the pre-authored script) also returned IDENTICAL vs the 2239 record with the same md5 — two independent fetches agree.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2249).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (A_TPose (UAL2), Idle_No_Loop (UAL2) — the Idle_No_Loop entry is STALE, see §4).
- Eye-check (this run's rotated family — kick / front-kick, not covered since 2236): previews/b2-fk-14409-1960-side.png intact (640x640, 331,632 bytes, sha256 6dffa217242e376cb94013a33c92a0cd6a21c97fc8526ac5c74f1981b69d4b25) — FK stick figure in a clear front-kick apex, one leg planted, the other leg extended high forward with a straight knee, torso upright, arms in guard; consistent with the wired cmu-attack-front-kick-144-09 clip (verified-direct-preview; calibrated footH 24.5 / ext 0.998 / knee 173deg). The sibling family frame previews/attack-front-kick-14409.png (640x640, 346,682 bytes, sha256 1b9d63fc38cdee0715f7637293828557669675f6b15d4b8ba997289a4e14b1dc) shows the same kick apex. Distinct from the reaction-no family (2249), talk family (2248), block family (2247), and the guard/run/walk/punch/sit families (2240). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored: /tmp/wh_batch2251_check_run.py (diffs vs the 2250 record first, then 2249–2239; syntax-checked).

## 3. Quota / /tmp state

- QUOTA #48 block PERSISTS (flapping, onset ~13:47, collapse count stays SIX; the ~15:31 "clearance" was a flap, not a clearance — per the 17:42/18:00/18:06 runs). This run's probes: three FULL-FAIL pairs, all create + append EDQUOT, no file landed — (a) worker-probe-2241 (hidden_files), (b) worker-probe-2241b (workspace root, quota-wide not directory-specific), (c) worker-probe-2250 (hidden_files, clean batch-2250 label). The (a)/(b) labels were a mislabel in this run's first probe round (reused the stale 2241 label from the 2247 summary's probe names); nothing landed under those labels, so no file carries the wrong label — the (c) pair is the clean batch-2250 record. Two-consecutive-FULL-OK-pairs clearance gate NOT met. No verified home-write clearance since ~15:31 (flap).
- The check script's home-write attempt failed Errno 122 (Disk quota exceeded) from a third path (hidden_files/wh_batch2250_fresh_upstream.json); record fell back to /tmp.
- The daily-log home append was attempted once this run and failed EDQUOT (see §5); the entry is /tmp-only: /tmp/wh_batch2250_memlog_entry.md.
- /tmp 606 files at run end (599 at run start — regrowth, not a wipe); no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).
- df at run time: /home/hatch 76% (37G free) — per-user quota, not space.
- Scratch note: /tmp/probe-2250a.err pre-existed this run (a parallel run's probe-error capture); this run's probe stderr was redirected into it and overwrote it. It holds only a duplicate printf EDQUOT line — no substance lost; the probes are recorded here.

## 4. Pending-count corroboration (carried, re-verified firsthand this run)

- Genuinely unwired distinct actions = 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose), matching counts.pending_actions 4; verified by direct manifest read this run (clip id `ual2-reaction-no`, action `reaction-no`, clip_name Idle_No_Loop, IS in the manifest clips list, staged at `staging-ual2/public/motion/ual/UAL2_Standard.glb`, preview `previews/b7-ual2-Idle_No_Loop-14-front.png`, verification `partial-direct-preview` — wired in batch 7). This corroborates the 2249 §4 verification and the 2240 addendum; it is not a new claim.
- STALE-ENTRY CORRECTION STILL OWED (file correction, not verification): `wiring-manifest.json` `batch4_not_wired` still lists Idle_No_Loop (UAL2) as unwired, and `wiring-loader.ts` comments still say "Idle_No_Loop not wired" / "Pending list is now complete and explicit (5 entries)". NO files were edited this run — home writes are EDQUOT-blocked, and parallel runs re-verify manifest md5 e8424d87 every 10 minutes, so the edit belongs in a run that can re-verify and announce the new md5. No count changes are needed (counts already say 4).

## 5. Owed re-landing (on next verified clearance)

- All items in the 2249 summary §5, plus this run's:
- /tmp/wh_batch2250_fresh_upstream.json -> hidden_files/wh_batch2250_fresh_upstream.json
- /tmp/BATCH-2250-SUMMARY.md -> western-heart-anims/BATCH-2250-SUMMARY.md
- /tmp/wh_batch2251_check_run.py -> hidden_files/wh_batch2251_check_run.py
- Daily-log entry for this run (~/memory/2026-11-16.md) — home append attempted once and failed EDQUOT; substance is in /tmp/wh_batch2250_memlog_entry.md + this summary + the run's final message.
- Batches 2240–2249 artifacts remain /tmp-only (summaries, fresh upstream records, check scripts) and are owed the same re-landing.

## 6. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2127-SUMMARY.md` never landed on home disk (see 2239 §4); only its memlog line survives. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
- Batch 2240–2249 artifacts are all /tmp-only (summaries, fresh upstream records, check scripts) and owed re-landing to home on a verified clearance, along with this run's: /tmp/BATCH-2250-SUMMARY.md, /tmp/wh_batch2250_fresh_upstream.json, /tmp/wh_batch2251_check_run.py, /tmp/wh_batch2250_memlog_entry.md.
