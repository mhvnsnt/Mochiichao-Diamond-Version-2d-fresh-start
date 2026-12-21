# Batch 2285 — CHECK-ONLY, no new batch (upstream identical, 253rd consecutive)

- Date: 2026-11-17 ~05:47–05:52 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2285_check_run.py` (authored by the 2284 run; PREV head 2284, syntax-checked). Diff vs the 2284 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 253rd consecutive identical record (2285's record is also on home with the same md5; see §5). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2284). Record landed on home: `hidden_files/wh_batch2285_fresh_upstream.json`. Also diffed 2285 vs 2284 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — ~05:36 reboot clearance holds; home writes verified OK; wipe count stays 31

- VM rebooted ~05:36 CST (uptime 11 min at run start). /tmp 6 entries at run start (post-reboot state — NOT a quota wipe; wipe count stays THIRTY-ONE, no wipe #32). Disk 76% used / 37G free (matches 03:36–05:42 runs).
- Probes 2285a + 2285b (first pair, ~05:47) and 2285c + 2285d (second pair, ~05:47): two consecutive FULL-OK create+append pairs across 3 home paths (hidden_files, western-heart-anims, memory; create rc=0, append rc=0, tail-verified). Home writes verified OK; clearance ~11 min in at run start. Collapse count stays SIX; collapse events TEN; Nov 17 episodes: THREE so far, all ended before 05:36.
- Main head / Pages 404 carried as standing from the 05:45 parallel-parent live check (76adf22d, 12 open PRs, Pages 404) — not re-checked this run.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose). batch4_not_wired lists only A_TPose (UAL2) — the 2258 Idle_No_Loop correction holds.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205). 0 missing preview refs.
- Eye-check (this run's rotated family — reaction-yes): previews/b4-ual2-Yes-0_25.png intact (640x640, 374,202 B, sha256 e4ee546c52dc333f11d769a7d39587fa212bb41d5e2222d2f63b8880138cc006) — orange jointed mannequin upright, head level, one hand raised forward at chest/face height, other arm hanging down, consistent with clip ual2-reaction-yes notes ("upright + hand forward at 0.25, this preview"), and distinct from the kneel family checked in run 2284, chest-open in 2282, shield in 2281, zombie in 2280, spell in 2279, push in 2278, pickup in 2277, throw in 2276, drink in 2275, farm in 2274, climb in 2273, swim in 2272, anger in 2271, call in 2270, roll in 2269, sword-attack in 2268, sit-couch in 2266, crouch in 2265, wave in 2264, laugh in 2263, pistol-aim in 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. Partial-direct-preview status stands: one frame cannot show the nod — the read rests on head-pitch change across frames (bowed at mid/0.75), as the clip notes already state. No status change, no new render placed in the game path.
- Loader re-verified with Node v24.22.1 type-stripping (manifest unchanged since 2258): `playClip` returns `{path, clip}` — `playClip(manifest, human-player, reaction-yes)` → clip id "ual2-reaction-yes" (partial-direct-preview, preview previews/b4-ual2-Yes-0_25.png), `wave` → "cj-wave-13-26", `sit-couch` → "cj-sit-couch-113-15" (verified-joint-render); `playClip` returns null for intro and attack-kick (bare key); `pendingReason(manifest, action)` returns a string for Pistol_Shoot and A_TPose, null for reaction-yes; action vocabulary 83. Loader check landed on home: `hidden_files/wh_batch2285_loader_check.mts`.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2286_check_run.py (PREV list starts at 2285, docstring author fixed to the 2285 run, syntax-checked).

## 5. Bookkeeping anomalies (non-blocking, carried)

- BATCH-2283-SUMMARY.md never landed on home disk: the 2283 run (~04:47 CST) left its upstream record (wh_batch2283_fresh_upstream.json, md5 81dbbd3c, identical to 2282/2284/2285) and the pre-authored 2284 script on home, but no 2283 summary and no 2283 loader check exist in either the anims dir or hidden_files — most likely /tmp-only and lost to the ~05:36 reboot clear. No 2283 summary is fabricated here; the 2283 upstream conclusion (identical, md5 81dbbd3c) is preserved by its home record. The 2283 run's eye-check family is therefore unknown; this run's reaction-yes check does not duplicate any known recent family.
- No batch records exist on home for the 04:57–05:27 window, and no daily-log entries exist for that window either. Nothing is inferred from the gap (see §2 of batch 2284).
- BATCH-2267-SUMMARY.md never landed on home disk: the 2267 run (~23:07–23:08 CST Nov 16) left its upstream record (wh_batch2267_fresh_upstream.json, md5 81dbbd3c, identical to 2266/2268/2269/2270/2271/2272/2273/2274/2275/2276/2277/2278/2279/2280/2281/2282/2283/2284/2285), its loader check (wh_batch2267_loader_check.mts), and the pre-authored 2268 script on home, but no 2267 summary exists in either the anims dir or hidden_files — most likely /tmp-only and lost to wipe #30 (~23:35 Nov 16). No 2267 summary is fabricated here; the 2267 upstream conclusion (identical, md5 81dbbd3c) is preserved by its home record.
- Wipe #29 losses stand (see batch 2258 §3): /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) unrecoverable as files; upstream records survive on home disk and all runs reported the identical upstream md5 81dbbd3c, so no upstream conclusion is lost. /tmp memlog entries for 2240–2257 are also gone except the daily-log entries for 2240 and 2257. Nothing reconstructed here.
- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs Nov 16); both lost to wipe #29. No upstream conclusion depends on the count.
- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28 Nov 16, /tmp copy lost to wipe #10); only its memlog line survives. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
