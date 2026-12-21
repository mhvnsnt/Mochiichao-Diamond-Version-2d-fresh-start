# Batch 2313 — CHECK-ONLY, no new batch (upstream identical, 282nd consecutive)

- Date: 2026-11-17 ~14:28 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. Second run after the ~14:09 reboot-#6 clearance (event 15 ended); gate still OPEN.

## 1. Quota gate (this run, firsthand)

- Batch probes 2313a/b FULL-OK ~14:28 (create + append, tail-verified, hidden_files + home root, 55 B each). The ~14:09 reboot-#6 clearance is holding (~19 min in). No EDQUOT anywhere this run. df: home 76% used / 37G free; /tmp 1% (reboot clear, uptime ~19 min).
- No collapse event this run. Collapse count stays SIX; events FIFTEEN (all ended); Nov-17 episodes SIX (all ended); wipe count 31. Attempt-33 gate OPEN; dispatch stays with the parallel parents.
- Note: `hidden_files/wh_batch2313_probe_a.txt` already existed before this run (a parallel parent's "dup-suppress probe 1419a", 20:19 UTC). This run used its own gate probes `wh_batch2313_gate_a.txt` / `~/wh_batch2313_gate_b.txt` to avoid colliding with it.
- Records 2305-2311 were /tmp-only through the block and were destroyed by the reboot-#6 /tmp clear; re-landing is MOOT — their substance lives in goal entries, the daily log, and MEMORY.md. This run's artifacts land directly on home.

## 2. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2313_check_run.py` (authored by the 2312 run; PREV head 2303, the last record landed on home before the block — equivalent, since all records since 2238 share md5 81dbbd3c). Diff vs the 2303 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 282nd consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2312). Record landed directly on home: `hidden_files/wh_batch2313_fresh_upstream.json` (no /tmp staging, per the wipe lessons).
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

- Eye-check rotated to the GUARD family: previews/b2-guard-1317-3236.png (640x640 RGBA, 343,278 B, sha256 62b25bd8aacc2827715a58aeb02c8dcd1aec8febfdbe9c6c2ed301e905baf042) — grey stick-figure mannequin in a fighting guard stance: fists raised in front of face/chest, elbows tucked, legs staggered (one forward bent, one back), torso upright. Matches the manifest's cmu-guard-13-17 entry (guard, verified-direct-preview, frames 3176-3296 TRIM, preview 3236). Distinct from the walk family checked in run 2312 and the dance/idle/punch/sit/kick families checked in runs 2303-2311. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2313_loader_check.mts`): attack-punch -> quat-attack-punch (Punch_Jab), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15, guard -> cmu-guard-13-17 (13_17 Boxing TRIMMED guard hold, this run's rotated action); intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for attack-punch; vocab 83.
- Loader check PASS.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2312 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). Records 2305-2311 were likewise /tmp-only through the event-15 block and destroyed by the ~14:09 reboot-#6 clear; their "272nd-280th consecutive" counts stand on md5 + run time, not on surviving files. This run is numbered 2313 as the next unclaimed landed number; its "282nd consecutive" count follows the run sequence (2312 claimed 281st), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2313-SUMMARY.md` (this file)
- `hidden_files/wh_batch2313_fresh_upstream.json` (md5 81dbbd3c, landed directly on home)
- `hidden_files/wh_batch2313_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2314_check_run.py` (pre-authored for the next run, PREV head 2313, syntax-checked)
- `hidden_files/wh_batch2313_gate_a.txt`, `~/wh_batch2313_gate_b.txt` (gate probes, FULL-OK ~14:28)
- No GitHub push, no work-clone git changes, no src/assets/ changes. No goal entry: no batch completed (check-only no-op).
