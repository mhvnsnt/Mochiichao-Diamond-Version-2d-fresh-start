# Batch 2302 — CHECK-ONLY, no new batch (upstream identical, 271st consecutive)

- Date: 2026-11-17 ~11:48 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. Post-clearance check after the ~11:39 reboot-#5 clearance (event 14); gate still OPEN.

## 1. Quota gate (this run, firsthand)

- Parent probes 1148a/b FULL-OK ~11:48 (create + append, tail-verified, hidden_files + home root, 69 B each). The ~11:39 reboot-#5 clearance is still holding (~9 min in). No EDQUOT anywhere this run. df: home 76% used / 37G free; /tmp 1% (reboot clear).
- No collapse event this run. Collapse count stays SIX; events FOURTEEN; Nov-17 episodes SIX (all ended); wipe count 31. Attempt-33 gate OPEN; dispatch stays with the parallel parents.

## 2. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2302_check_run.py` (authored by the 2301 run; PREV head 2301). Diff vs the 2301 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 271st consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2301). Record landed directly on home: `hidden_files/wh_batch2302_fresh_upstream.json` (no /tmp staging, per the wipe lessons).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §2), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the SWORD family: previews/b3-quat-Sword_Attack.png (640x640 RGBA, 378,507 B, sha256 5e14003b1c286f8d5473a4cde6cc9fb0e4f7658d0fa5e3187b53793aefc0d486) — gold jointed mannequin in a deep forward lunge, torso twisted, one arm raised overhead and the other low holding the grey sword rod, mid downward-slash arc. Matches the manifest's quat-attack-sword entry (Sword_Attack, verified-direct-preview, frames 0-36). Distinct from the punch family checked in run 2301, kick in 2300, jump in 2299, wave in 2298, guard in 2297, hook in 2296. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2302_loader_check.mts`): attack-punch -> quat-attack-punch (Punch_Jab), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15, attack-sword -> quat-attack-sword (Sword_Attack, this run's rotated action); intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for attack-punch; vocab 83.
- Loader check PASS.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2301 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). This run is numbered 2302 as the next unclaimed landed number; its "271st consecutive" count follows the run sequence (2301 claimed 270th), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2302-SUMMARY.md` (this file)
- `hidden_files/wh_batch2302_fresh_upstream.json` (md5 81dbbd3c, landed directly on home)
- `hidden_files/wh_batch2302_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2303_check_run.py` (pre-authored for the next run, PREV head 2302, syntax-checked)
- `hidden_files/parent-probe-1148a.txt`, `~/parent-probe-1148b.txt` (gate probes, FULL-OK ~11:48)
- No GitHub push, no work-clone git changes, no src/assets/ changes. No goal entry: no batch completed (check-only no-op).
