# Batch 2263 summary — animation wiring check (no-op; upstream unchanged, clearance holding)

- Date: 2026-11-16 ~22:27–22:31 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2263_check_run.py` (authored by the 2262 run). Diff vs the 2262 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 234th consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2262). Record landed on home: `hidden_files/wh_batch2263_fresh_upstream.json`.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota clearance — HOLDING

- QUOTA #48 CLEARED ~21:29–21:30 (parent-verified, entry goal_update_99b2b9c77cc3, delivered to main) after a ~7h42m block (~13:47 → ~21:29). This run's probes: run-start probe pair 2263a (hidden_files) + 2263b (western-heart-anims), both create+append FULL-OK — clearance gate met firsthand, holding at ~22:28. /tmp at 42 files at run start, 48 at run end, regrowing after wipe #29; no wipe struck during this run. Collapse events on Nov 16 = 7 within 6 episodes; episode count stays SIX; wipe count stays TWENTY-NINE.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose). batch4_not_wired lists only A_TPose (UAL2) — the 2258 Idle_No_Loop correction holds.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205). 0 missing preview refs.
- Eye-check (this run's rotated family — laugh): previews/b2-laugh-1314-1168.png intact (640x640 RGBA, 336,588 bytes, md5 c7badb485fe03775ad3789fbb162da62) — stick-figure mannequin with both arms raised high, head tilted, consistent with the manifest note for clip cj-reaction-laugh-13-14 (13_14, verified-direct-preview: "Arms-up exuberant gesture at frame 1168 (left hand above head height), head tilted"), and distinct from the pistol-aim family checked in run 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. No new render placed in the game path.
- Loader re-verified with Node 24 type-stripping (manifest unchanged since 2258): `playClip(manifest, human-player, reaction-laugh)` → clip object {id:"cj-reaction-laugh-13-14", path:"staging-cape-jones/3d-assets/animation/mocap-cmu/13_14.bvh"}; `playClip(manifest, human-player, faint)` → clip object {id:"quat-faint"}; `playClip` returns null for intro and attack-kick (bare key); `pendingReason(manifest, action)` (2-arg signature, exact action keys) returns reasons for all 4 pending actions — intro, 'attack-kick (from 143_24)', Pistol_Shoot, A_TPose; `pendingReason(reaction-laugh)` → null; 87 actions for human-player. (Note: the bare key 'attack-kick' returns null from both playClip and pendingReason — the manifest key carries the '(from 143_24)' suffix; the exact-key call returns the full reason. Not a loader fault.)
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2264_check_run.py (diffs vs the 2263 record first; syntax-checked). NOTE for the next run: the 2264 script's PREV list now starts at wh_batch2263_fresh_upstream.json, and its DIFF print label was fixed from the stale "2263=" to "2264=".

## 5. Bookkeeping anomalies (non-blocking, carried)

- Wipe #29 losses stand (see batch 2258 §3): /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) unrecoverable as files; upstream records survive on home disk and all runs reported the identical upstream md5 81dbbd3c, so no upstream conclusion is lost. /tmp memlog entries for 2240–2257 are also gone except the daily-log entries for 2240 and 2257. Nothing reconstructed here.
- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs); both lost to wipe #29. No upstream conclusion depends on the count.
- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28, /tmp copy lost to wipe #10); only its memlog line survives. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- BATCH-2073-SUMMARY.md never landed; only its memlog line survives. No 2073 summary is fabricated here.
- wh_batch2029_fresh_upstream.json remains absent from hidden_files/ even though the 2029 summary states it was written there.
- The stale Idle_No_Loop correction is DONE (batch 2258) — removed from future runs' carried-owed lists.
