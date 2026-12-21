# BATCH 2655 — GUARD — LAND SUMMARY

- Batch: 2655 GUARD (settled rotation: 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD).
- Run: LAND run. This file is the land record for batch 2655 GUARD.
- Run start: 2026-11-23 ~17:31 CST / ~23:31 UTC. Run end: 2026-11-23 ~17:33 CST / ~23:33 UTC.
- Verdict: **LAND PASS — batch 2655 GUARD landed.**
- Next batch: 2656 WALK (settled rotation: ... 2654 DANCE -> 2655 GUARD -> 2656 WALK; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2654 summary named 2655 GUARD as next, matching the settled rotation; this run lands GUARD. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: boot btime 1795474919 (2026-11-23 17:01:59 CST / 23:01:59 UTC) — SAME as the 2650, 2651, 2652, 2653, and 2654 land runs' boot. No new reboot during this run; boot unchanged at start, gate, and end. No collapse was observed by this run — gate probes FULL-OK — so no event number is claimed and no reboot count is claimed. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Prior batch: 2654 DANCE LANDED immediately before this dispatch — BATCH-2654-DANCE-LAND-SUMMARY.md, verified firsthand by read-back in this run (its §8 counts "2,517 before / 2,518 after" and "106 before / 107 after" match the counts taken at this run's start: 2,518 total, 107 LAND).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2655 GUARD (… 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD, named as next by the 2654 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2655* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~23:31 UTC) or at the re-check immediately before writing this file (~23:32 UTC). The only 2655-named files anywhere are this run's own working files (fetch_upstream_2655_land.py, wh_batch2655_land_loader_check.mts/.log, animw-2655guard-land-1000a.txt, /tmp/animw-2655guard-land-1000b.txt, goal hidden_files wh_batch2655_land_fresh_upstream.json + animw-bulk-2655guard-land-1000.txt, /tmp/2655-pages-animw-1000.html) — not a land attempt.
- Result: CLEAR — first and only 2655 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2655guard-land-1000, firsthand, ~23:31 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2655guard-land-1000a.txt — rc=0 / rc=0, 78 B at gate time, tails verified ("animw-2655guard-land-1000a gate create" / "animw-2655guard-land-1000a gate append").
- /tmp create + append: /tmp/animw-2655guard-land-1000b.txt — rc=0 / rc=0, 78 B at gate time, tails verified ("animw-2655guard-land-1000b gate create" / "animw-2655guard-land-1000b gate append").
- Bulk write: hidden_files/animw-bulk-2655guard-land-1000.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2654 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795474919. Boot at gate probes: btime 1795474919 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795474919.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~23:32 UTC)

- Fresh fetch script: fetch_upstream_2655_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2654_land.py (2654->2655, baseline 2653->2654); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2655_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2654 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2654 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Main heads (fresh, this run): mhvnsnt/western-heart ebfd81e13f86915aad6e350e87965520868ee59a (2026-11-23T22:41:26Z, "Merge pull request #1854 ...") — unchanged. mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (2026-11-22T15:53:40Z, "Merge pull request #430 ...") — unchanged, matches the parent's head for this run.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2655_land_loader_check.mts (created this run by adapting wh_batch2654_land_loader_check.mts; header names 2655 GUARD).
- Run: `bun wh_batch2655_land_loader_check.mts > wh_batch2655_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2654 fresh log (wh_batch2654_land_loader_check.log): IDENTICAL (byte-for-byte, `diff` clean).
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null — guard present exactly once, same clip/frames/preview as the settled spot-check set.
- Clip-name note (observed firsthand, NOT resolved): this run's dispatch named the run clip "cmu-run", but the manifest resolves run to quat-run (Sprint_Loop, frames 0-16) — the same resolution the 2638–2654 runs recorded in their spot-checks. No cmu-run clip exists in the manifest; nothing was re-labelled or re-wired by this run. The dispatch label is recorded here as-is for the parent.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- Counts (manifest `counts`, unchanged from 2654): files_pulled 58 / total_bytes 115,629,453 / clips_wired 127 / previews_rendered 205 / action_vocabulary 83 / pending_actions 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose — all closed/never-wireable, unchanged).
- GUARD family in the manifest: 1 wired guard clip (cmu-guard-13-17, cmu 13_17 Boxing TRIMMED guard hold, frames 3176-3296, preview 3236). Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B, verified firsthand). License recorded in the manifest: CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit) — CMU open motion, verified firsthand; no Tekken-derived or unclear-origin file touched by this run.

## 6. Eye-check — GUARD, 1 preview file viewed firsthand

- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey stick figure on a grey floor plane, dark background: both forearms raised up in front of the face/chest with elbows bent, fists up in a boxing guard; legs in a staggered stance, front leg bent forward, rear leg extended back — reads clearly as a guard stance.
- Contrast check (firsthand, via the loader spot-checks in §4): the guard frame shows fists up at face/chest in a staggered stance, clearly distinct from walk (upright mid-stride, relaxed arms), run (forward-leaning sprint, arms pumping), idle (standing upright, feet planted), sit (hips low, knees bent ~90°), dance (raised arm + wide arms + stepping legs), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2655" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2655 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.30s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2655-pages-animw-1000.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,518 before this land (matching the 2654 summary's "2,518 after"), 2,519 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 107 before this land, 108 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 108th LAND summary in the lane home.
- Count-glob note (firsthand, this run): a bare `BATCH-*.md` glob returns 2,522+ at this run's start because it also matches non-summary BATCH files (BATCH-2303-CORROBORATION-1403.md, BATCH-2506-SUMMARY-SIT.md, BATCH-2595-ATTACK-PUNCH-CHECKONLY-20261122-1310.md, BATCH-2596-DANCE-CHECKONLY-20261122-1327.md, BATCH-2597-GUARD-CHECKONLY-20261122-1327.md). The §8 counts above use the BATCH-*-SUMMARY.md glob, matching the 2654 precedent.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795474919 unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2654 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; fresh log identical to the 2654 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source 13_17.bvh (3,675,245 B); CMU origin verified.
- Eye-check: 1/1 viewed firsthand, PASS, guard preview md5 572dbcce1e9e95ced921fd38a9800822.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,518 before this land — matching the 2654 summary's "2,518 after" — and is 2,519 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2655guard-land-1000, ~23:33 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files e72400b7e645c07b0354bb69cb6c89d2, /tmp 9fbb44a4efed612c9e7df000f12269e1; both files 116 B after append).
- Boot btime at end: 1795474919 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2655-GUARD-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2635/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654 precedent).

## 11. Next batch

- Next: 2656 WALK (rotation 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD -> 2656 WALK).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head ebfd81e1 unchanged (PR #1854); boot 1795474919 unchanged from the 2650/2651/2652/2653/2654 lands (no reboot between the 2654 and 2655 lands).
