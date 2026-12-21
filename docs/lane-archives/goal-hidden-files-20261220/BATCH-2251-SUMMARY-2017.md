# Batch 2251 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 ~20:17–20:21 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified. All artifacts /tmp-only (home EDQUOT-blocked, see §3); owed re-landing on clearance.
- NUMBERING NOTE: /tmp already held BATCH-2251/2252/2253 summaries from 18:54/19:30/19:59 CST runs (a second interleaved sequence; the 2250 run at 20:07–20:15 also pre-authored a wh_batch2251_check_run.py at 02:15 UTC, overwriting the 18:54 run's version of that script — the script is regenerable and its diff target is md5-identical, so no data was lost). This run's artifacts use -2017 suffixed names so nothing already in /tmp is clobbered.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via /tmp/wh_batch2251_check_run.py (pre-authored by the 2250 run). Before running it, the pre-existing /tmp/wh_batch2251_fresh_upstream.json (18:54 run's record) was preserved as /tmp/wh_batch2251_fresh_upstream-1854.json (md5 81dbbd3c..., verified after copy), so the script's fallback write to the standard /tmp path destroyed nothing. Diff vs the 2239 record (last record on home disk; the 2240–2250 records are /tmp-only), verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 223rd consecutive identical record (2251 == 2250 == ... == 2028; 2250 was the 222nd). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2250–2152), /tmp-only: /tmp/wh_batch2251_fresh_upstream.json (8,196 B).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2250).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (A_TPose (UAL2), Idle_No_Loop (UAL2) — the Idle_No_Loop entry is STALE, see §4).
- Eye-check (this run's rotated family — sword-heavy, not covered since 2235): previews/b4-ual2-Sword_Heavy_Combo.png intact (640x640 RGBA, 387,880 bytes, sha256 5d0fec4a0134095ee74b2288839c481c6fc7527575e77fd3f92959dd7453f535) — mannequin mid-swing, torso twisted, one arm extended back, knees bent in a lunge, small blade in the lower hand; consistent with the wired ual2-attack-sword-heavy clip (Sword_Heavy_Combo, verified-direct-preview), and distinct from the kick family (2250), reaction-no family (2249), talk family (2248), block family (2247), punch family (2245), sit family (2244), guard family (2243), walk-carry family (2242), run family (2241), idle family (2239), wave family (2238), and drink family (2237). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored: /tmp/wh_batch2252_check_run-2017.py (diffs vs this run's 2251 record first, then 2250/2249/2239; backs up any pre-existing /tmp/wh_batch2252_fresh_upstream.json before writing the fallback, since that name is already held by the 19:30 run's record; syntax-checked).

## 3. Quota / /tmp state

- QUOTA #48 block PERSISTS (flapping, onset ~13:47, collapse count stays SIX; the ~15:31 "clearance" was a flap, not a clearance — per the 17:42/18:00/18:06 runs). This run's probes: three FULL-FAIL pairs, all create + append EDQUOT, no file landed — (a) parent-probe-2241 (hidden_files), (b) parent-probe-2241b (hidden_files), (c) parent-probe-2251 (hidden_files, clean batch-2251 label). The (a)/(b) labels were a mislabel in this run's first probe round (reused the stale 2241 label from the 2247 summary's probe names); nothing landed under those labels, so no file carries the wrong label — the (c) pair is the clean batch-2251 record. Two-consecutive-FULL-OK-pairs clearance gate NOT met. No verified home-write clearance since ~15:31 (flap).
- The check script's home-write attempt failed Errno 122 (Disk quota exceeded) from a third path (hidden_files/wh_batch2251_fresh_upstream.json); record fell back to /tmp.
- The daily-log home append was attempted once this run and failed EDQUOT (see §5); the entry is /tmp-only: /tmp/wh_batch2251_memlog_entry-2017.md.
- /tmp 623 files at run end; no wipe observed during this run's window (wipe count stays TWENTY-EIGHT).
- df at run time: /home/hatch 76% (37G free) — per-user quota, not space.

## 4. Pending-count corroboration (carried, re-verified firsthand in 2249/2250)

- Genuinely unwired distinct actions = 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose), matching counts.pending_actions 4; verified by direct manifest read in 2249/2250 (clip id `ual2-reaction-no`, action `reaction-no`, IS in the manifest clips list, staged at `staging-ual2/public/motion/ual/UAL2_Standard.glb`, preview `previews/b7-ual2-Idle_No_Loop-14-front.png`, verification `partial-direct-preview` — wired in batch 7). This run re-read the counts (pending_not_wired 4, batch4_not_wired 2) and confirms the same shape; it is not a new claim.
- STALE-ENTRY CORRECTION STILL OWED (file correction, not verification): `wiring-manifest.json` `batch4_not_wired` still lists Idle_No_Loop (UAL2) as unwired, and `wiring-loader.ts` comments still say "Idle_No_Loop not wired" / "Pending list is now complete and explicit (5 entries)". NO files were edited this run — home writes are EDQUOT-blocked, and parallel runs re-verify manifest md5 e8424d87 every 10 minutes, so the edit belongs in a run that can re-verify and announce the new md5. No count changes are needed (counts already say 4).

## 5. Owed re-landing (on next verified clearance)

- All items in the 2250 summary §5, plus this run's:
- /tmp/wh_batch2251_fresh_upstream-1854.json (18:54 run's record, preserved) -> hidden_files/wh_batch2251_fresh_upstream-1854.json (or merged into the re-landing note; the fresh 2251 record below is the authoritative one — same md5)
- /tmp/wh_batch2251_fresh_upstream.json (this run's fresh record, md5 81dbbd3c...) -> hidden_files/wh_batch2251_fresh_upstream.json
- /tmp/BATCH-2251-SUMMARY-2017.md -> western-heart-anims/BATCH-2251-SUMMARY-2017.md (distinct name — /tmp/BATCH-2251-SUMMARY.md is the 18:54 run's summary and must not be overwritten by this one; on re-landing, keep both)
- /tmp/wh_batch2252_check_run-2017.py -> hidden_files/wh_batch2252_check_run-2017.py
- Daily-log entry for this run (~/memory/2026-11-16.md) — home append attempted once and failed EDQUOT; substance is in /tmp/wh_batch2251_memlog_entry-2017.md + this summary + the run's final message.
- Batches 2240–2250 artifacts remain /tmp-only (summaries, fresh upstream records, check scripts) and are owed the same re-landing.

## 6. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2127-SUMMARY.md` never landed on home disk (see 2239 §4); only its memlog line survives. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080/2081 summaries exist on home disk. No conclusion depends on those files.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2239 records are present. No conclusion depends on that file.
- Batch 2240–2250 artifacts are all /tmp-only (summaries, fresh upstream records, check scripts) and owed re-landing to home on a verified clearance, along with this run's: /tmp/BATCH-2251-SUMMARY-2017.md, /tmp/wh_batch2251_fresh_upstream.json, /tmp/wh_batch2251_fresh_upstream-1854.json, /tmp/wh_batch2252_check_run-2017.py, /tmp/wh_batch2251_memlog_entry-2017.md.
- Numbering collision carried: /tmp holds two interleaved batch sequences (18:54/19:30/19:59 runs numbered 2251/2252/2253, and the 20:07 run numbered 2250 with this 20:17 run as 2251). The -2017 suffixes on this run's artifacts keep both sequences intact; a future run should note which sequence it is continuing.
