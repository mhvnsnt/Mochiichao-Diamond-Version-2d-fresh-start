# BATCH 2663 — GUARD — LAND SUMMARY

- Batch: 2663 GUARD (settled rotation: 2659 GUARD -> 2660 WALK -> 2661 RUN -> 2662 DANCE -> 2663 GUARD).
- Run: LAND run. This file is the land record for batch 2663 GUARD.
- Run start: 2026-11-24 ~00:13 CST / ~06:13 UTC. Run end: 2026-11-24 ~00:16 CST / ~06:16 UTC.
- Verdict: **LAND PASS — batch 2663 GUARD landed.**
- Next batch: 2664 WALK (settled rotation: ... 2661 RUN -> 2662 DANCE -> 2663 GUARD -> 2664 WALK; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2662 summary named 2663 GUARD as next, matching the settled rotation; this run lands GUARD. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: boot btime 1795499365 (2026-11-23 23:49:25 CST / 2026-11-24 05:49:25 UTC) — unchanged from the dispatch, no new reboot during this run. No collapse was observed by this run — gate probes FULL-OK — so no event number is claimed. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Prior batch: 2662 DANCE LANDED immediately before this dispatch — BATCH-2662-DANCE-LAND-SUMMARY.md, verified firsthand by read-back in this run (13,412 B, md5 f097bc6e7872381cc0455e660a11cfcd, mtime 2026-11-24 06:08:49 UTC).
- Frame note (recorded, NOT resolved by this run): per the dispatch frame note, 2566 AP is LANDED via BATCH-2564 and closed in HF note [2910]; no 2571 AP-label land run is dispatched or proposed by this run. The firsthand land chain continues ... 2659 GUARD -> 2660 WALK -> 2661 RUN -> 2662 DANCE -> 2663 GUARD.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2663* land file existed in the lane home, /tmp, or goal hidden_files/ at the guard check (~06:13 UTC) or at the re-check immediately before writing this file (~06:15 UTC). The only 2663-named files anywhere are this run's own working files (fetch_upstream_2663_land.py, wh_batch2663_land_loader_check.mts/.log, animw-2663guard-land-gate-a.txt in the lane home, animw-2663guard-land-gate-b.txt in goal hidden_files, wh_batch2663_land_fresh_upstream.json in goal hidden_files, 2663-pages-animw.txt in goal hidden_files).
- Result: CLEAR — first and only 2663 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2663guard-land-gate, firsthand, ~06:13 UTC)

- Lane home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2663guard-land-gate-a.txt — rc=0 / rc=0, tails verified ("animw-2663guard-land-gate create" / "animw-2663guard-land-gate append"), 66 B.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2663guard-land-gate-b.txt — rc=0 / rc=0, tails verified, 66 B.
- Boot at run start: btime 1795499365. Boot at gate probes: btime 1795499365 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795499365.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~06:13 UTC)

- Fresh fetch script: fetch_upstream_2663_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2662_land.py (2662->2663, baseline 2661->2662, docstring DANCE->GUARD); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2663_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2662 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2662 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, UNCHANGED.
- Western-heart main head re-verified firsthand: a130bdf46024db09de7057777c755584cad6463a, date 2026-11-24T06:05:12Z, msg 'Merge pull request #1855 from mhvnsnt/muse/land-urban-reign-r3 / Land Urban Reign' — MOVED from the 2662 land's ebfd81e13f86915aad6e350e87965520868ee59a. The move touched NO candidate dir: all 6 candidate dirs are byte-identical to the 2662 baseline (62/62 entries, 0 changed), so no pull was needed and none was done.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2663_land_loader_check.mts (created this run by adapting wh_batch2659_land_loader_check.mts; header names 2663 GUARD).
- Run: `bun wh_batch2663_land_loader_check.mts > wh_batch2663_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2662 fresh log (wh_batch2662_land_loader_check.log): ONLY the header line differs — clips 127 -> 128, actions human-player 87 -> 88. Every action line is byte-identical to the 2662 log.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null — guard present exactly once as the resolved loader action, CMU 13_17 boxing trim. The guard trim is the low-motion window (mean joint speed 0.10, hands ~2 units below head = face height); the whole 13_17 file is a boxing sequence and is NOT used as guard.
- Spot-checks (same as the 2659/2662 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — up from 127/87 in the 2662 log (see §5 for the cause; the guard line is unchanged).

## 5. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — CHANGED vs the 2662 land's a0ae2efdfd3e18ffa7ce28066f7a1baf. This run made NO manifest edit. The change is a parallel batch-9 worker's Pistol_Shoot wiring, landed between the 2662 land file (mtime 2026-11-24 06:08:49 UTC) and this run: wiring-manifest.json mtime 2026-11-24 06:12:26 UTC, wiring-loader.ts mtime 2026-11-24 06:13:07 UTC, and batch-9 working files present in the lane home (update_manifest_batch9.py, fetch_upstream_b9_land.py, wh_batch9_land_loader_check.mts/.log, b9_fk_render.py, b9_gltf_probe.py/.log). The new clip is quat-attack-pistol-shoot (Pistol_Shoot, verified-fk-stick-render, previews/b9-quat-Pistol_Shoot-0042.png, "BATCH 9: genuine recoil beat" note). This resolves the old pending action Pistol_Shoot.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3, down from 4): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired). Pistol_Shoot is no longer pending.
- GUARD family in the manifest: resolved clip cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM, preview 3236) — UNCHANGED by the batch-9 manifest edit. Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45, verified firsthand — matches the manifest `bytes` field).

## 6. Eye-check — GUARD, 1 preview file viewed firsthand

- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Same md5/size as the 2659 land record. Grey stick-figure mannequin in a boxing guard stance: both forearms raised up in front of the face/chest with elbows bent and fists near face height, torso upright, legs in a staggered stance with one foot forward and one back, feet planted — reads as a guard hold.
- Contrast check (firsthand, via the loader spot-checks in §4): the guard frame shows both fists up at face height in a planted staggered stance, clearly distinct from walk (upright mid-stride, relaxed arms), run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), dance (one arm raised high with a stepping split and crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2663" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2663 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.64s, md5 1eb970ce5a18bec7165f016df8238566. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2663-pages-animw.txt (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,526 before this land (2662 land's "2,523 after" + 2660/2661/2662 lands = consistent), 2,527 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 115 before this land, 116 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 116th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (lane home + goal hidden_files), rc=0 create + rc=0 append each, tails verified. Boot 1795499365 unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2662 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head moved ebfd81e1 -> a130bdf4 (PR #1855, Land Urban Reign) with NO candidate-dir change.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; fresh log differs from the 2662 fresh log ONLY in the header counts (clips 127->128, actions 87->88) from the parallel batch-9 Pistol_Shoot wiring. NOT the whole 13_17 boxing sequence (not re-labelled, not re-wired).
- Manifest: md5 5fea771b (changed by parallel batch-9 Pistol_Shoot wiring, not by this run); clips_wired 128, pending_actions 3; staging source 13_17.bvh (3,675,245 B, md5 808fb346) unchanged.
- Eye-check: previews/b2-guard-1317-3236.png md5 572dbcce, 343,278 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2663" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 10. End probes (firsthand, ~06:16 UTC)

- Lane home append: animw-2663guard-land-gate-a.txt — rc=0, tail verified.
- Goal hidden_files append: animw-2663guard-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795499365 — unchanged. Disk 76% used / 37G free at end.

## 11. Next step

- Next batch: 2664 WALK (settled rotation: ... 2662 DANCE -> 2663 GUARD -> 2664 WALK). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
