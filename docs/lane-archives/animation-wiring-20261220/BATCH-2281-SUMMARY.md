# Batch 2281 — CHECK-ONLY, no new batch (upstream identical, 249th consecutive)

- Date: 2026-11-17 ~04:27–04:29 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2281_check_run.py` (authored by the 2280 run). Diff vs the 2280 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 249th consecutive identical record (2281's record is also on home with the same md5; see §5). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2280). Record landed on home: `hidden_files/wh_batch2281_fresh_upstream.json`. Also diffed 2281 vs 2280 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — ~03:36 Nov 17 clearance HOLDING; wipe count stays 31

- Probes 2281a + 2281b (+ memory probe 2281c): two consecutive FULL-OK pairs across 3 home paths (hidden_files, western-heart-anims, memory; create rc=0, append rc=0, tail-verified). The clearance holding is the ~03:36 one (VM reboot ~03:36 CST cleared /tmp tmpfs), holding ~51–53 min at ~04:29. The ~01:38–01:41 clearance held only ~26–29 min and collapsed ~02:07–02:10 (episode 10, 2nd of Nov 17) — see batch 2274 §2 for the corrected arc. Collapse count stays SIX (widening count); collapse events TEN; Nov 17 has TWO episodes so far.
- Wipe count stays THIRTY-ONE (no wipe #32 — the /tmp drop 2276 read as a wipe was the VM REBOOT ~03:36 CST clearing /tmp tmpfs, parent-verified firsthand; see batch 2277 §2). /tmp at ~04:29 this run: 8 entries — post-reboot regrowth (pages_0336.html, pages_0415.html, pages_0420.html, prs.json, jarvis outputs, this run's gh_check_2279.py), no new wipe. Uptime 52 min at run end, consistent with the ~03:36 reboot. Disk 76% used / 37G free (matches 03:36–04:21 runs). Main head / Pages 404 carried as standing from the 04:15 parallel-parent live check (76adf22d, 12 open PRs; gh-pages branch absent) — not re-checked this run.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose). batch4_not_wired lists only A_TPose (UAL2) — the 2258 Idle_No_Loop correction holds.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205). 0 missing preview refs.
- Eye-check (this run's rotated family — shield): previews/b4-ual2-Idle_Shield_Loop.png intact (640x640, 376,071 B, sha256 8b2f7ae6f2f9de314f20d6b21ce546850a78d7647965b190872067d989c8618e) — orange jointed mannequin standing, both hands forward at chest height in a shield-hold pose, feet in a slight stance, consistent with clip ual2-idle-shield notes ("Shield idle: standing, both hands forward at waist/chest in a shield-hold pose. Shield prop absent; hand pose only.", verified-direct-preview). The shield family holds 4 clips (idle-shield, shield-break, shield-dash, attack-shield-bash), all verified-direct-preview. Distinct from the zombie family checked in run 2280, spell in 2279, push in 2278, pickup in 2277, throw in 2276, drink in 2275, farm in 2274, climb in 2273, swim in 2272, anger in 2271, call in 2270, roll in 2269, sword-attack in 2268, sit-couch in 2266, crouch in 2265, wave in 2264, laugh in 2263, pistol-aim in 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. No new render placed in the game path.
- Loader re-verified with Node v24.22.1 type-stripping (manifest unchanged since 2258): `playClip` returns `{path, clip}` — `playClip(manifest, human-player, idle-shield)` → clip id "ual2-idle-shield" (verified-direct-preview, preview previews/b4-ual2-Idle_Shield_Loop.png), `wave` → "cj-wave-13-26", `sit-couch` → "cj-sit-couch-113-15" (verified-joint-render); `playClip` returns null for intro and attack-kick (bare key); `pendingReason(manifest, action)` returns a string for Pistol_Shoot and A_TPose, null for idle-shield; action vocabulary 83. Loader check landed on home: `hidden_files/wh_batch2281_loader_check.mts`.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2282_check_run.py (PREV list starts at 2281, docstring author fixed to the 2281 run, syntax-checked).

## 5. Bookkeeping anomalies (non-blocking, carried)

- BATCH-2267-SUMMARY.md never landed on home disk: the 2267 run (~23:07–23:08 CST Nov 16) left its upstream record (wh_batch2267_fresh_upstream.json, md5 81dbbd3c, identical to 2266/2268/2269/2270/2271/2272/2273/2274/2275/2276/2277/2278/2279/2280/2281), its loader check (wh_batch2267_loader_check.mts), and the pre-authored 2268 script on home, but no 2267 summary exists in either the anims dir or hidden_files — most likely /tmp-only and lost to wipe #30 (~23:35 Nov 16). No 2267 summary is fabricated here; the 2267 upstream conclusion (identical, md5 81dbbd3c) is preserved by its home record.
- Wipe #29 losses stand (see batch 2258 §3): /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) unrecoverable as files; upstream records survive on home disk and all runs reported the identical upstream md5 81dbbd3c, so no upstream conclusion is lost. /tmp memlog entries for 2240–2257 are also gone except the daily-log entries for 2240 and 2257. Nothing reconstructed here.
- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs Nov 16); both lost to wipe #29. No upstream conclusion depends on the count.
