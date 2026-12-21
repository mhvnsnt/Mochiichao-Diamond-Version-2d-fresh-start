# Batch 2297 — CHECK-ONLY, no new batch (upstream identical, 266th consecutive)

- Date: 2026-11-17 ~09:37–09:42 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2297_check_run.py` (authored by the 2296 run; PREV head 2296, the last record landed on home). Diff vs the 2296 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 266th consecutive identical record (see §6 for the count chain). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2296). Record landed on home: `hidden_files/wh_batch2297_fresh_upstream.json`. Also diffed 2297 vs 2296 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota / reboot — VM rebooted ~09:36 CST; NO new collapse claimed

- `who -b`: system boot Nov 17 15:36 UTC; uptime 1 min at 09:38, 4 min at 09:40. /tmp 0 entries at run start = reboot tmpfs clear, NOT a wipe; wipe count stays THIRTY-ONE, collapse count stays SIX, events TWELVE, Nov 17 episodes FOUR (all ended).
- This run's probes 0941a/b FULL-OK (create + append, tail-verified, home hidden_files). The ~07:37 reboot clearance still holds — corroborated by the sprite-art 09:36 run (probes 0936a/b FULL-OK, clearance holding) immediately before this reboot.
- One unexplained artifact, recorded not adjudicated: `parent-probe-0847.txt` (mtime 08:48 CST, 60 B) contains a single `/bin/bash: line 2: printf: write error: Disk quota exceeded` line — one failed write at ~08:48. It is flanked by successful writes (parent-probe-2480.txt landed 08:55, parent-probe-0850b.txt 08:56, parent-probe-0850a.txt 09:01, all with probe content; 08:20/08:25 autonomous-continue probes FULL-OK; 09:36 sprite-art probes FULL-OK). A single failed write flanked by successes does not establish a collapse onset; no daily-log entry and no parallel-parent report covers an 08:47–08:48 collapse. NOT claimed as a new collapse; onset/episode adjudication left to the parallel parents. Collapse count stays SIX.
- Observation gap noted, not evidence: no run-log landed 08:25→09:36 in hidden_files (last run-log 0825; last ui-art log 0818) before the sprite-art 09:36 run. Cause unknown — not claimed as a collapse.
- Main head / Pages 404 carried from the parallel parents' firsthand checks ~07:45–07:48 / 08:18–08:25 (76adf22d, 12 open PRs same set, Pages 404) — not re-checked this run. Disk 76% used / 37G free.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the GUARD family: previews/b2-guard-1317-3236.png (640x640 RGBA, 343,278 B, sha256 62b25bd8aacc2827715a58aeb02c8dcd1aec8febfdbe9c6c2ed301e905baf042) — white FK stick figure in a boxing guard: feet planted in a staggered stance, torso upright, both forearms raised up in front of the face/chest. Matches the manifest's cmu-guard-13-17 entry (13_17 Boxing TRIM 3176-3296, preview frame 3236, verified-direct-preview, CMU open license). Distinct from the hook family checked in run 2296 and the drive family in 2289. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2297_loader_check.mts`): guard -> cmu-guard-13-17 (13_17.bvh), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15; intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for guard; vocab 83.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2296 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). This run is numbered 2297 as the next unclaimed landed number; its "266th consecutive" count follows the run sequence (2296 claimed 265th), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2297-SUMMARY.md` (this file)
- `hidden_files/wh_batch2297_fresh_upstream.json` (md5 81dbbd3c)
- `hidden_files/wh_batch2297_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2298_check_run.py` (pre-authored for the next run, PREV head 2297, syntax-checked)
- `hidden_files/parent-probe-0941a.txt`, `hidden_files/parent-probe-0941b.txt` (FULL-OK pairs)
- No GitHub push, no work-clone git changes, no src/assets/ changes. Silent run per task body (no batch completed, no goal entry).
