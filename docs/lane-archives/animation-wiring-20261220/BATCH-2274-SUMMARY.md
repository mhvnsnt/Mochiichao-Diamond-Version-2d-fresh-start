# Batch 2274 — CHECK-ONLY, no new batch (upstream identical, 242nd consecutive)

- Date: 2026-11-17 ~01:47–01:50 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2274_check_run.py` (authored by the 2273 run). Diff vs the 2273 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 242nd consecutive identical record (2274's record is also on home with the same md5; see §5). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2273). Record landed on home: `hidden_files/wh_batch2274_fresh_upstream.json`. Also diffed 2274 vs 2273 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — NEW clearance ~01:38–01:41 Nov 17 HOLDING

- Probes 2274a + 2274b: two consecutive FULL-OK pairs across 3 home paths (hidden_files, western-heart-anims, memory; create rc=0, append rc=0, tail-verified). NEW clearance ~01:38–01:41 HOLDING ~9–12 min at ~01:50. CORRECTION (parent-verified, landed 01:49 while this run was closing): the ~23:35–23:37 Nov 16 clearance did NOT hold continuously — it collapsed ~00:21–00:26 Nov 17 (9th episode of Nov 16–17 / 1st of Nov 17, parent probes 0030 + 0031 plus 19 further FULL-FAIL pairs through ~01:37) and cleared again ~01:38–01:41 (worker 0140a/b + parent 0141a/b). The ~01:36 FULL-FAILs were the last failures of that sustained block, not a flap in a holding clearance. The first draft of this summary said "~23:35 HOLDING ~2h12m" — that framing was wrong and is corrected here before delivery. Collapse count stays SIX (widening count); collapse events on Nov 16 stay EIGHT; Nov 17 has ONE episode so far.
- /tmp 12–15 files at ~01:50 (6 at ~01:41 — post-wipe #31 regrowth, no new wipe). Wipe count stays THIRTY-ONE. Main 76adf22d, 12 PRs, Pages 404 unchanged throughout (standing, last verified 01:45 run Nov 17).

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose). batch4_not_wired lists only A_TPose (UAL2) — the 2258 Idle_No_Loop correction holds.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205). 0 missing preview refs.
- Eye-check (this run's rotated family — farm): previews/b4-ual2-Farm_Harvest.png intact (640x640, 405,208 B, sha256 8e11c720aaf431eb15ff2b6969dbe2806f08db24f0a843b8dae41857e65d95d2) — orange jointed mannequin bent deeply forward at the waist, torso horizontal, head down, both arms reaching down toward the ground between the legs, one leg forward in a harvest stance, consistent with clip ual2-farm-harvest / farm-harvest notes ("Harvest bend: deep forward bend, hands down pulling at ground level", verified-direct-preview), and distinct from the climb family checked in run 2273, swim in 2272, anger in 2271, call in 2270, roll in 2269, sword-attack in 2268, sit-couch in 2266, crouch in 2265, wave in 2264, laugh in 2263, pistol-aim in 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. No new render placed in the game path.
- Loader re-verified with Node v24.22.1 type-stripping (manifest unchanged since 2258): `playClip` returns `{path, clip}` — `playClip(manifest, human-player, farm-harvest)` → clip id "ual2-farm-harvest" (verified-direct-preview, preview previews/b4-ual2-Farm_Harvest.png), `farm-plant` → "ual2-farm-plant", `farm-water` → "ual2-farm-water" (partial-direct-preview), `farm-chop` → "ual2-farm-chop" (verified-direct-preview, 0.75 frame); `playClip` returns null for intro and attack-kick (bare key); `pendingReason(manifest, action)` returns a string for Pistol_Shoot and A_TPose, null for farm-harvest; action vocabulary 83.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2275_check_run.py (diffs vs the 2274 record first, then 2273–2240; syntax-checked). Note: the initial sed bump left its PREV list starting at 2273; fixed by hand to start at 2274 before this run closed.

## 5. Bookkeeping anomalies (non-blocking, carried)

- BATCH-2267-SUMMARY.md never landed on home disk: the 2267 run (~23:07–23:08 CST Nov 16) left its upstream record (wh_batch2267_fresh_upstream.json, md5 81dbbd3c, identical to 2266/2268/2269/2270/2271/2272/2273/2274), its loader check (wh_batch2267_loader_check.mts), and the pre-authored 2268 script on home, but no 2267 summary exists in either the anims dir or hidden_files — most likely /tmp-only and lost to wipe #30 (~23:35 Nov 16). No 2267 summary is fabricated here; the 2267 upstream conclusion (identical, md5 81dbbd3c) is preserved by its home record.
- Wipe #29 losses stand (see batch 2258 §3): /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) unrecoverable as files; upstream records survive on home disk and all runs reported the identical upstream md5 81dbbd3c, so no upstream conclusion is lost. /tmp memlog entries for 2240–2257 are also gone except the daily-log entries for 2240 and 2257. Nothing reconstructed here.
- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs Nov 16); both lost to wipe #29. No upstream conclusion depends on the count.
- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28 Nov 16, /tmp copy lost to wipe #10); only its memlog line survives. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
