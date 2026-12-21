# Batch 2298 — CHECK-ONLY, no new batch (upstream identical, 267th consecutive)

- Date: 2026-11-17 ~09:47–09:52 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2298_check_run.py` (authored by the 2297 run; PREV head 2297, the last record landed on home). Diff vs the 2297 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 267th consecutive identical record (see §6 for the count chain). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2297). Record landed on home: `hidden_files/wh_batch2298_fresh_upstream.json`. Also diffed 2298 vs 2297 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota / reboot — NO new collapse; ~09:36-09:37 reboot clearance still holds

- `who -b`: system boot Nov 17 15:36 UTC; uptime 11 min at 09:47. /tmp 7 entries at run start = post-reboot regrowth, NOT a wipe; wipe count stays THIRTY-ONE.
- This run's probes 0949a/b FULL-OK (create + append, tail-verified, home hidden_files).
- CORRECTION carried from the parallel parent's firsthand adjudication (daily log, ~09:47 flush; supersedes batch 2297's framing): the collapse that ended at the ~09:36-09:37 reboot was event 13 (5th Nov-17 episode), onset (08:28, 08:32] — NOT ~09:36, which is the clearance/reboot time. The ~07:37 clearance held ~51-55 min, not until ~09:36. Collapse count stays SIX, collapse events THIRTEEN, Nov-17 episodes FIVE (all ended). The ~08:47 EDQUOT line in parent-probe-0847.txt was a lone flicker inside event 13, not a separate block. Batch 2297's "no new collapse / ~07:37 clearance still holds" framing is superseded by this adjudication; its lane-content findings (upstream identical, manifest, eye-check) stand.
- Main head / Pages 404 carried from the parallel parents' firsthand checks ~07:45–07:48 / 08:18–08:25 and the 09:44–09:45 autonomous-continue checks (76adf22d, 12 open PRs same set, Pages 404) — not re-checked this run. Disk 76% used / 37G free.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the WAVE family: previews/b2-wave-1326-1350.png (640x640 RGBA, 336,440 B, sha256 89c990220352c4fe6bde1f063dcc65c1daa186647840001dc3d7af5b80c2de32) — white FK stick figure, one arm raised high above the head in a greeting wave, other arm out to the side, standing upright on the ground plane. Matches the manifest's cj-wave-13-26 entry (CMU 13_26, frames 1-3029, preview 1350 between hand peaks 1291/1377, hand near head height, verified-direct-preview, CMU open license; baked wave.glb never pulled — RESTRICTED T7-Alisa rig). Distinct from the guard family checked in run 2297 and the hook family in 2296. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2298_loader_check.mts`): wave -> cj-wave-13-26 (13_26.bvh), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15; intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for wave; vocab 83.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2297 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). This run is numbered 2298 as the next unclaimed landed number; its "267th consecutive" count follows the run sequence (2297 claimed 266th), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2298-SUMMARY.md` (this file)
- `hidden_files/wh_batch2298_fresh_upstream.json` (md5 81dbbd3c)
- `hidden_files/wh_batch2298_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2299_check_run.py` (pre-authored for the next run, PREV head 2298, syntax-checked)
- `hidden_files/parent-probe-0949a.txt`, `hidden_files/parent-probe-0949b.txt` (FULL-OK pairs)
- No GitHub push, no work-clone git changes, no src/assets/ changes. Silent run per task body (no batch completed, no goal entry).
