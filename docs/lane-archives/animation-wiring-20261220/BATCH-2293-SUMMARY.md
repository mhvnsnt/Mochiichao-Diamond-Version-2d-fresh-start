# Batch 2293 — CHECK-ONLY, no new batch (upstream identical, 262nd consecutive)

- Date: 2026-11-17 ~07:47–07:51 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2293_check_run.py` (authored by this run; PREV head 2290, the last record landed on home — see §6). Diff vs the 2290 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 262nd consecutive identical record (see §6 for the count chain). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2290). Record landed on home: `hidden_files/wh_batch2293_fresh_upstream.json`. Also diffed 2293 vs 2290 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — ~07:37 reboot clearance HOLDS ~10 min in; no new collapse

- Clearance ~07:37 via VM reboot (event 12 OVER, block ~57 min) holds: this run's probes 0747a/b FULL-OK (create + append, tail-verified, home hidden_files). VM uptime 11 min at ~07:48 (boot ~07:37); /tmp 10 entries (regrowth, NOT a wipe); wipe count stays THIRTY-ONE, collapse count stays SIX, events TWELVE, Nov 17 episodes FOUR (all ended). Disk 76% used / 37G free (matches 03:36–06:30 runs).
- No new collapse claimed this run; no re-dating. (Standing correction, HOLD ERROR #57: the ~05:36 clearance held ~59–61 min to the narrowing onset ~06:33 and ~1h04m to the full-block onset ~06:40 — not 2h01m, which measures clearance + block together.)
- Main head / Pages 404 carried from the parallel parents' firsthand checks ~07:45–07:48 (76adf22d, 12 open PRs same set, Pages 404) — not re-checked this run.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the WAVE family: previews/b2-wave-1326-1350.png (640x640, 336,440 B, sha256 89c99022...) — grey jointed stick-figure mannequin standing upright, one arm raised high (hand above head height, waving pose), other arm extended out to the side at shoulder height, legs straight. Matches the cj-wave-13-26 notes (raised-arm greeting pose at frame 1350, between hand peaks 1291/1377, hand near head height; verified-direct-preview, frames 1-3029, preview 1350).
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2293_loader_check.mts`): wave -> cj-wave-13-26, idle -> quat-idle, sit-couch -> cj-sit-couch-113-15; intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for wave; vocab 83.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- The 2291 record (claimed 259th consecutive, eye-check jog family) and the 2292 record (claimed 261st) were both /tmp-only and were destroyed as files by the ~07:37 VM-reboot tmpfs clear; the 2291 check script was reconstructed on home (7,527 B, syntax-checked) by the 2290 run. The three runs that labelled themselves 2290 (~06:37, ~07:07–07:11, ~07:17) spanned the 258th–261st consecutive claims. This run is numbered 2293 as the next unclaimed landed number; its "262nd consecutive" count follows the run sequence, but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2293-SUMMARY.md` (this file)
- `hidden_files/wh_batch2293_fresh_upstream.json` (md5 81dbbd3c)
- `hidden_files/wh_batch2293_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2294_check_run.py` (pre-authored for the next run, PREV head 2293, syntax-checked)
- No GitHub push, no work-clone git changes, no src/assets/ changes. Silent run per task body (no batch completed, no goal entry).
