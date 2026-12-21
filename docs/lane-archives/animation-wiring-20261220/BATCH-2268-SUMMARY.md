# Batch 2268 summary — animation wiring check (no-op; upstream unchanged, clearance holding)

- Date: 2026-11-16 ~23:37–23:41 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2268_check_run.py` (authored by the 2267 run). Diff vs the 2266 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 239th consecutive identical record (2267's record is also on home with the same md5; see §5). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2267). Record landed on home: `hidden_files/wh_batch2268_fresh_upstream.json`. Also diffed 2268 vs 2267 explicitly: identical.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — NEW clearance ~23:35–23:37 (8th episode collapse ~23:07–23:09 ended the ~21:29 clearance)

- CORRECTION to the clearance framing: the ~21:29–21:30 clearance did NOT hold continuously to this run. Parent-verified: QUOTA COLLAPSE ~23:07–23:09 — home writes blocked again after the ~21:29 clearance held ~1h38–1h40m (the LONGEST hold of Nov 16), confirmed by two consecutive FULL-FAIL probe pairs (2309 + 2310, all three home paths EDQUOT; batch 2267's probes went OK then 3 consecutive FULL-FAIL across 3 home paths). Collapse count stays SIX (widening count); collapse events on Nov 16 now EIGHT. Episode count is disputed between parallel parents (one records this as the 8th episode, the other holds episode count at SIX with adjudication reserved to the parallel parents) — no adjudication is made here; both parent entries are preserved in MEMORY.md.
- NEW CLEARANCE ~23:35–23:37 (parent-verified): home writes back after the ~27–28-min block, confirmed by two consecutive FULL-OK probe pairs (2331 + 2333, all three home paths), corroborated by lane-parent probes 2345 + 2346 and a parent probe pair 2338a/b FULL-OK ~23:38. This run's probes (2268a hidden_files + 2268b workspace root, both create+append FULL-OK, tail-verified, ~23:39) are a further corroboration of the new clearance, ~2–4 min in. Attempt-33 gate OPEN again; dispatch stays with the parallel parents.
- WIPE #30 struck /tmp at the clearance boundary (both parents agree; reported pre-wipe counts differ by observer — 144 → ~3 files per one parent, 79 files → 7 entries per the other; this run observed 5 entries at ~23:37, then 14 during the run from post-wipe regrowth). The block's /tmp-staged records (2310, 2315, 2320, 2332 run logs) were destroyed as files — substance survives in goal entries, handoffs, and main posts. The 2267 run's home artifacts survived, which is why this run could proceed without re-authoring. No new wipe this run — wipe count stays THIRTY. Main 76adf22d, 12 PRs, Pages 404 unchanged throughout.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose). batch4_not_wired lists only A_TPose (UAL2) — the 2258 Idle_No_Loop correction holds.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205). 0 missing preview refs.
- Eye-check (this run's rotated family — sword-attack): previews/b3-quat-Sword_Attack.png intact (640x640 RGBA, 378,507 B, sha256 5e14003b1c286f8d5473a4cde6cc9fb0e4f7658d0fa5e3187b53793aefc0d486) — orange jointed mannequin in a deep lunge, torso twisted, sword arm raised high with the sword prop visible, consistent with clip quat-attack-sword / Sword_Attack (verified-direct-preview), and distinct from the sit-couch family checked in run 2266, crouch in 2265, wave in 2264, laugh in 2263, pistol-aim in 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. No new render placed in the game path.
- Loader re-verified with Node v24.22.1 type-stripping (manifest unchanged since 2258): `playClip(manifest, human-player, attack-sword)` → clip object {id:"quat-attack-sword", path:"staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf"}; `playClip(manifest, human-player, faint)` → clip object {id:"quat-faint"}; `playClip` returns null for intro and attack-kick (bare key); `pendingReason(manifest, action)` (2-arg signature, exact action keys) returns reasons for all 4 pending actions — intro, 'attack-kick (from 143_24)', Pistol_Shoot, A_TPose; `pendingReason(attack-sword)` null; 87 actions for human-player.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2269_check_run.py (diffs vs the 2267 record first, then 2266–2240; syntax-checked).

## 5. Bookkeeping anomalies (non-blocking, carried)

- BATCH-2267-SUMMARY.md never landed on home disk: the 2267 run (~23:07–23:08 CST) left its upstream record (wh_batch2267_fresh_upstream.json, md5 81dbbd3c, identical to 2266/2268), its loader check (wh_batch2267_loader_check.mts), and the pre-authored 2268 script on home, but no 2267 summary exists in either the anims dir or hidden_files — most likely /tmp-only and lost to wipe #30 (~23:35). No 2267 summary is fabricated here; the 2267 upstream conclusion (identical, md5 81dbbd3c) is preserved by its home record.
- Wipe #29 losses stand (see batch 2258 §3): /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) unrecoverable as files; upstream records survive on home disk and all runs reported the identical upstream md5 81dbbd3c, so no upstream conclusion is lost. /tmp memlog entries for 2240–2257 are also gone except the daily-log entries for 2240 and 2257. Nothing reconstructed here.
- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs); both lost to wipe #29. No upstream conclusion depends on the count.
- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28, /tmp copy lost to wipe #10); only its memlog line survives. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
