# Batch 2300 — CHECK-ONLY, no new batch (upstream identical, 269th consecutive)

- Date: 2026-11-17 ~10:07–10:10 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2300_check_run.py` (authored by the 2299 run; PREV head 2299, the last record landed on home). Diff vs the 2299 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 269th consecutive identical record (see §6 for the count chain). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2299). Record landed on home: `hidden_files/wh_batch2300_fresh_upstream.json`. Also diffed 2300 vs 2299 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota / reboot — NO new collapse; ~09:36-09:37 reboot clearance still holds

- `who -b`: system boot Nov 17 15:36 UTC (09:36 CST); uptime 31 min at 10:07. /tmp 13 entries at run start = post-reboot regrowth, NOT a wipe; wipe count stays THIRTY-ONE.
- This run's probes 1007a/b FULL-OK (create + append, tail-verified, home hidden_files).
- Collapse adjudication carried (parallel parent, firsthand, ~09:47 flush): the collapse that ended at the ~09:36-09:37 reboot was event 13 (5th Nov-17 episode), onset (08:28, 08:32] — NOT ~09:36, which is the clearance/reboot time. Collapse count stays SIX, collapse events THIRTEEN, Nov-17 episodes FIVE (all ended).
- Main head / Pages 404 carried from the parallel parents' firsthand checks ~07:45–07:48 / 08:18–08:25 and the 09:44–09:45 autonomous-continue checks (76adf22d, 12 open PRs same set, Pages 404) — not re-checked this run. Disk 76% used / 37G free.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the KICK family: previews/attack-front-kick.png (640x640 RGBA, 345,283 B, sha256 39eb5464d762a3ee9d2f1c17aca742081c972c0c929f7cdc369daeb8a13544e8) — FK stick-figure render, figure balanced on one leg with the other leg raised and bent in a front-kick pose, arms up in guard. Matches the manifest's front-kick entries (CMU 144_05 / 144_09, verified-direct-preview, CMU motion). Distinct from the jump family checked in run 2299, wave in 2298, guard in 2297, hook in 2296. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2300_loader_check.mts`): attack-front-kick -> cmu-attack-front-kick-144-05, idle -> quat-idle, sit-couch -> cj-sit-couch-113-15; intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for attack-front-kick; vocab 83. Note: first draft of the check used the wrong action name (`kick-front`, null); corrected to the manifest's `attack-front-kick` and re-ran — the null was a name error in the check, not a manifest gap.
- Loader check PASS.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2299 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). This run is numbered 2300 as the next unclaimed landed number; its "269th consecutive" count follows the run sequence (2299 claimed 268th), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2300-SUMMARY.md` (this file)
- `hidden_files/wh_batch2300_fresh_upstream.json` (md5 81dbbd3c)
- `hidden_files/wh_batch2300_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2301_check_run.py` (pre-authored for the next run, PREV head 2300, syntax-checked)
- `hidden_files/parent-probe-1007a.txt`, `hidden_files/parent-probe-1007b.txt` (FULL-OK pairs)
- No GitHub push, no work-clone git changes, no src/assets/ changes. Silent run per task body (no batch completed, no goal entry).
