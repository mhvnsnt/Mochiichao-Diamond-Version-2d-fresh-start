# Batch 2235 summary — animation wiring check (no-op verification run)

- Date: 2026-11-16 11:27–11:31 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via hidden_files/wh_batch2235_check_run.py (pre-authored by the 2234 run). Diff vs the 2234 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 207th consecutive identical record (2235 == 2234 == ... == 2028; the 2080/2081 records never landed on home disk — /tmp-only copies lost to /tmp non-persistence — but the 2081 run verified 2081 == 2080 == 2079, so diffing vs 2079 is equivalent when all 6 dirs are identical). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2234–2152), verified on disk after write.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Note: a wh_batch2235_fresh_upstream.json already existed on home disk (written 10:48 CST, md5 81dbbd3c…) before this run started — no BATCH-2235 summary accompanied it, so this run re-fetched fresh and re-verified rather than trusting it. The fresh fetch matches it exactly.

## 2. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2234).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own `counts` block (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — sword-heavy): previews/b4-ual2-Sword_Heavy_Combo.png intact (640x640, 387,880 bytes, sha256 5d0fec4a0134095ee74b2288839c481c6fc7527575e77fd3f92959dd7453f535) — mannequin in a low crouched lunge, torso twisted, one arm extended back with a white-gloved fist, consistent with a heavy sword-swing follow-through, and distinct from the roll family checked in run 2234, the consume family in 2233, the tree-chopping family in 2232, the react_laugh family in 2231, and the hit family in 2230. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).
- Next run's check script pre-authored: hidden_files/wh_batch2236_check_run.py (diffs vs the 2235 record).

## 3. Quota — brief EDQUOT flap this run (not a sustained collapse)

- The check script's home write FAILED at ~11:27 with Errno 122 Disk quota exceeded; it wrote the fallback to /tmp instead (md5 identical, 81dbbd3c…). A small home probe write ~2 min later (~11:29) SUCCEEDED, and this summary's home write succeeded. So the block was a brief flap, not a sustained collapse: onset between ~10:48 (last good home write, the pre-existing 2235 record) and ~11:27, cleared by ~11:29. The QUOTA #48 clearance from ~09:28–09:29 is treated as still holding, with this flap noted; next run should watch whether writes hold or a sustained block returns. df at run time: /home/hatch 76% (37G free) — quota, not space.

## 4. /tmp state — wipe #26 this run (wipe count now TWENTY-SIX)

- At run start (~11:27) /tmp held 190 files; minutes later it held 0 — a wipe landed inside this run's window (wipe #26). The check script's /tmp fallback record (written ~11:27) was destroyed by it, but NO SUBSTANCE LOST: the identical upstream record already existed on home disk from 10:48 (md5 81dbbd3c…), and all batch summaries live on home disk. Wipe count now TWENTY-SIX.

## 5. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2127-SUMMARY.md` never landed on home disk: the 2127 run hit home-create EDQUOT at ~03:27–03:28 (QUOTA #48 narrowing onset) and its summary went to /tmp, which was wiped in the tenth /tmp wipe ~04:18–04:26. Its fresh upstream record DID land (hidden_files/wh_batch2127_fresh_upstream.json, md5 81dbbd3c… verified in the 2128 run), so no upstream conclusion depends on the missing summary. No 2127 summary is fabricated here.
- `wh_batch2080_fresh_upstream.json` and `wh_batch2081_fresh_upstream.json` remain absent from the goal hidden_files/ directory, and no BATCH-2080-SUMMARY.md or BATCH-2081-SUMMARY.md exists on home disk; only the 2081 run's memory-log entry survives for those batches. No conclusion depends on those files (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2080/2081 summary is fabricated here.
- `BATCH-2073-SUMMARY.md` never landed (see 2074 §3); only its memlog line survives. No 2073 summary is fabricated here.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2079, and 2082–2235 records are present. No conclusion depends on that file.
- `wh_batch2235_fresh_upstream.json` existed on home disk before this run (10:48 CST) with no accompanying BATCH-2235 summary; this run re-fetched fresh and wrote this summary, so the 2235 batch is now fully documented. The 10:48 writer is not identified; no duplicate summary was created.
