# Batch 2295 — CHECK-ONLY, no new batch (upstream identical, 264th consecutive)

- Date: 2026-11-17 ~08:07–08:10 CST (scheduled run). No new batch wired (upstream unchanged); no new unwiring. All artifacts landed directly on home disk — no /tmp staging, per the wipe-#29 lesson.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2295_check_run.py` (authored by the 2294 run; PREV head 2294, the last record landed on home). Diff vs the 2294 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 264th consecutive identical record (see §6 for the count chain). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2294). Record landed on home: `hidden_files/wh_batch2295_fresh_upstream.json`. Also diffed 2295 vs 2294 explicitly by md5: identical (both 81dbbd3c).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota — ~07:37 reboot clearance HOLDS ~33 min in; no new collapse

- Clearance ~07:37 via VM reboot (event 12 OVER, block ~57 min) holds: this run's probes 0808a/b FULL-OK (create + append, tail-verified, home hidden_files). VM uptime 32 min at ~08:09 (boot ~07:37); /tmp 16 entries (regrowth, NOT a wipe); wipe count stays THIRTY-ONE, collapse count stays SIX, events TWELVE, Nov 17 episodes FOUR (all ended). Disk 76% used / 37G free (matches 03:36–07:47 runs).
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

- Eye-check rotated to the TREE-CHOPPING family: previews/b4-ual2-TreeChopping_Loop-0_75.png (640x640 RGBA, 373,159 B, sha256 dc821813de9a7161878cc422b549d456fd4e9a62fcc1e7051735658f32135690) — orange jointed mannequin, one arm raised high overhead (axe windup), other hand down at the waist, torso upright, one leg lifted. Matches the manifest's TreeChopping_Loop notes (0.75 is the verification frame: one arm raised high overhead, other down at the waist; 0.25 is the down-swing; axe prop absent). The mid frame b4-ual2-TreeChopping_Loop.png (385,274 B, sha256 22a68cc2e93527b647b0cd506106f15553b8e849e8528d0bce020832aa3563da) was also read: mid-swing, right arm extended forward, left arm back/down, torso twisted, one leg forward knee bent — consistent with the swing between windup and down-swing. Distinct from the crouch family checked in run 2294, wave in 2293, idle in 2290, drive in 2289, slide in 2288, consume in 2287, walk-carry in 2286, reaction-yes in 2285, kneel in 2284, chest-open in 2282, shield in 2281, zombie in 2280, spell in 2279, push in 2278, pickup in 2277, throw in 2276, drink in 2275, farm in 2274, climb in 2273, swim in 2272, anger in 2271, call in 2270, roll in 2269, sword-attack in 2268, sit-couch in 2266, laugh in 2263, pistol-aim in 2262, faint in 2261, hit-knockback in 2260, block in 2259, punch in 2258, dance in 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249. No new render placed in the game path.
- Loader re-verified (Node v24.22.1, `hidden_files/wh_batch2295_loader_check.mts`): farm-chop -> ual2-farm-chop (TreeChopping_Loop, verified-direct-preview), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15; intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for farm-chop; vocab 83.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- The 2291 record (claimed 259th consecutive, eye-check jog family) and the 2292 record (claimed 261st) were both /tmp-only and were destroyed as files by the ~07:37 VM-reboot tmpfs clear; the 2291 check script was reconstructed on home (7,527 B, syntax-checked) by the 2290 run. The three runs that labelled themselves 2290 (~06:37, ~07:07–07:11, ~07:17) spanned the 258th–261st consecutive claims. This run is numbered 2295 as the next unclaimed landed number; its "264th consecutive" count follows the run sequence (2294 claimed 263rd), but the anchor is the md5 (81dbbd3c) + run time.

## 7. Artifacts (all on home)

- `mochiichao-work/western-heart-anims/BATCH-2295-SUMMARY.md` (this file)
- `hidden_files/wh_batch2295_fresh_upstream.json` (md5 81dbbd3c)
- `hidden_files/wh_batch2295_loader_check.mts` (Node v24.22.1, PASS)
- `hidden_files/wh_batch2296_check_run.py` (pre-authored for the next run, PREV head 2295, syntax-checked)
- `hidden_files/parent-probe-0808a.txt`, `hidden_files/parent-probe-0808b.txt` (FULL-OK pairs)
- No GitHub push, no work-clone git changes, no src/assets/ changes. Silent run per task body (no batch completed, no goal entry).
