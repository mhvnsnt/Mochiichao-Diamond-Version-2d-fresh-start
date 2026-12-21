# Batch 2317 — CHECK-ONLY, no new batch (upstream identical, 286th consecutive)

- Date: 2026-11-17 ~15:27-15:30 CST (scheduled 15:27:10 run). No new batch wired (upstream unchanged). Gate FULL-OK at run start (create + append, tail-verified, hidden_files + home root) — no quota block; the ~15:20 reboot-#7 clearance that ended event 16 is still holding.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Ran hidden_files/wh_batch2317_check_run.py (authored this run from the pre-authored 2315 script; PREV head falls back to the landed 2314 record — the 2315/2316 upstream JSONs were /tmp-only and destroyed by the reboot-#7 clear). Diff vs the 2314 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 286th consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238-2316).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, unchanged.

## 2. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §1), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 3. Local consolidation re-checks (all PASS, re-verified this run, read-only)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 4. Eye-check + loader re-verification (this run)

- Eye-check rotated to the DANCE family: previews/b2-dance-lambada-36.png (640x640, 337,824 B, sha256 ed1b10a0...) — FK stick figure mid-dance: one arm raised high, other arm out to the side, legs stepping, hips offset. Matches the manifest's cmu-dance-lambada entry (arms wide, one raised, stepping legs, hips in a dance step, frame 36 of 72). Distinct from crouch (2316), run (2314), jump (14:35 worker), guard (2313), walk (2312). No new render placed in the game path.
- Loader re-verified (Node, hidden_files/wh_batch2317_loader_check.mts): attack-punch -> quat-attack-punch (Punch_Jab), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15, guard -> cmu-guard-13-17, dance -> cmu-dance-lambada (this run's rotated action); intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for attack-punch; vocab 83.
- Loader check PASS.

## 5. Artifacts (on home)

- BATCH-2317-SUMMARY.md (this file, western-heart-anims/)
- hidden_files/wh_batch2317_fresh_upstream.json (8,196 B, md5 81dbbd3c)
- hidden_files/wh_batch2317_loader_check.mts (Node, PASS)
- hidden_files/wh_batch2318_check_run.py (pre-authored, PREV head 2317, syntax-checked)
- hidden_files/wh_batch2317_gate_1527a.txt + ~/wh_batch2317_gate_1527b.txt (gate probes, create + append, tail-verified)
- No GitHub push, no work-clone git changes, no src/assets/ changes. No goal entry (check-only no-op, per 2314 precedent). No chat report (silent on no-op runs).

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Same standing note as 2313/2314. BATCH-2315-SUMMARY.md and BATCH-2316-SUMMARY.md still exist only as /tmp records destroyed by the reboot-#7 clear; their substance lives in the daily log / MEMORY.md / goal entries. This run's "286th consecutive" count follows the run sequence (2314 = 283rd, 2315 = 284th, 2316 = 285th); the anchor is the md5 (81dbbd3c) + run time.
