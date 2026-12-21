# BATCH 2668 — WALK — LAND SUMMARY

- Batch: 2668 WALK (settled rotation: 2665 RUN -> 2666 DANCE -> 2667 GUARD -> 2668 WALK).
- Run: LAND run. This file is the land record for batch 2668 WALK.
- Run start: 2026-11-24 ~01:47 CST / ~07:47 UTC. Run end: 2026-11-24 ~01:49 CST / ~07:49 UTC.
- Verdict: **LAND PASS — batch 2668 WALK landed.**
- Next batch: 2669 RUN (settled rotation: ... 2666 DANCE -> 2667 GUARD -> 2668 WALK -> 2669 RUN; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2667 summary named 2668 WALK as next, matching the settled rotation; this run lands WALK. No slot was re-labelled, re-landed, or skipped by this run.
- Reboot context (detected at run start, NOT during this run): boot btime 1795506338 (2026-11-24 01:45:38 CST / 07:45:38 UTC) — CHANGED from the 2667 land's boot 1795499365 (2026-11-23 23:49:25 CST). A VM reboot occurred between the 2667 land end (~00:46 CST) and this run's start (~01:47 CST); reboot count was 56, so this is reboot #57. No collapse was observed by this run — gate probes FULL-OK throughout, boot unchanged during the run — so no collapse event number is claimed. /tmp holds only post-reboot files (gh_check_0145.py, pages-0145.html, sprite-art-probe-0146b.txt), consistent with a reboot wipe; no lane state lived in /tmp. Disk 76% used / 37G free at start and end.
- Prior batches: 2665 RUN, 2666 DANCE, 2667 GUARD LANDED immediately before this dispatch — verified firsthand by read-back in this run (see §3).
- Frame note (recorded, NOT resolved by this run): per the dispatch frame note, 2566 AP is LANDED via BATCH-2564 and closed in HF note [2910]; no 2571 AP-label land run is dispatched or proposed by this run. The firsthand land chain continues ... 2665 RUN -> 2666 DANCE -> 2667 GUARD -> 2668 WALK.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2668* land file existed in the lane home, /tmp, or goal hidden_files/ at the guard check (~07:47 UTC) or at the re-check immediately before writing this file (~07:49 UTC). The only 2668-named files anywhere are the parent's probes (parent-probe-2668.txt, parent-probe-2668b.txt, parent-bulk-2668.txt in goal hidden_files — another session's files, untouched) and this run's own working files (fetch_upstream_2668_land.py, wh_batch2668_land_loader_check.mts/.log, animw-2668walk-land-gate-a.txt in goal hidden_files, animw-2668walk-land-gate-b.txt in the lane home, wh_batch2668_land_fresh_upstream.json in goal hidden_files, 2668-pages-animw.txt in goal hidden_files).
- Result: CLEAR — first and only 2668 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2668walk-land-gate, firsthand, ~07:47 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2668walk-land-gate-a.txt — rc=0 / rc=0, tails verified ("animw-2668walk-land-gate create [2668a]" / "animw-2668walk-land-gate append [2668a]"), 80 B.
- Lane home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2668walk-land-gate-b.txt — rc=0 / rc=0, tails verified ("animw-2668walk-land-gate create [2668b]" / "animw-2668walk-land-gate append [2668b]"), 80 B.
- Boot at run start: btime 1795506338. Boot at gate probes: btime 1795506338 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795506338.

## 3. Prior-land verification (firsthand, before writing anything new)

- BATCH-2665-RUN-LAND-SUMMARY.md — 12,206 B, md5 370799fe39239c31176e1a7c23679c17 — matches dispatch.
- BATCH-2666-DANCE-LAND-SUMMARY.md — 13,717 B, md5 308caa9832654fbd9fd645ea62503f28 — matches dispatch.
- BATCH-2667-GUARD-LAND-SUMMARY.md — 12,500 B, md5 b1ef7bb8b5481a9a520096e0c7321791 — matches the 2667 land record (size recorded there as 12,500 B; md5 firsthand this run).
- All three prior lands intact. Counts before this land: BATCH-*-SUMMARY.md 2,532; LAND-only 121 — matches dispatch.

## 4. Upstream re-verification (fresh, custom.github-api connector route, ~07:48 UTC)

- Fresh fetch script: fetch_upstream_2668_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2667_land.py (2667->2668, baseline 2666->2667, docstring GUARD->WALK); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2668_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2667 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2667 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, UNCHANGED.
- Western-heart main head re-verified firsthand: a130bdf46024db09de7057777c755584cad6463a, date 2026-11-24T06:05:12Z, msg 'Merge pull request #1855 from mhvnsnt/muse/land-urban-reign-r3 / Land Urban Reign' — UNCHANGED from the 2667 land.

## 5. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2668_land_loader_check.mts (created this run by adapting wh_batch2667_land_loader_check.mts; header names 2668 WALK, "Resolves walk").
- Run: `bun wh_batch2668_land_loader_check.mts > wh_batch2668_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2667 fresh log (wh_batch2667_land_loader_check.log): IDENTICAL — diff produced no output, rc=0. No header-count change, no action-line change.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null — walk present exactly once as the resolved loader action, Quaternius Walk_Loop.
- Spot-checks (same as the 2664/2667 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — unchanged from the 2667 log.

## 6. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — UNCHANGED vs the 2667 land. This run made NO manifest edit.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired).
- WALK family in the manifest: resolved clip quat-walk (Walk_Loop, frames 0-32, verified-direct-preview, previews/walk.png) — UNCHANGED. Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand — matches the manifest `bytes` field).

## 7. Eye-check — WALK, 1 preview file viewed firsthand

- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Same md5/size as the 2664 WALK land record. Orange mannequin mid-stride: one leg forward, one leg back, arms relaxed at the sides, upright torso — reads as a walk.
- Contrast check (firsthand, via the loader spot-checks in §5): the walk frame shows an upright mid-stride with relaxed arms, clearly distinct from run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high with a stepping split and crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2668" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2668 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.44s, md5 1eb970ce5a18bec7165f016df8238566. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2668-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 9. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,532 before this land, 2,533 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 121 before this land, 122 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 122nd LAND summary in the lane home.

## 10. Verification

- Gate probes: FULL-OK both paths (goal hidden_files + lane home), rc=0 create + rc=0 append each, tails verified. Boot 1795506338 unchanged during this run. No new collapse during this run. Reboot #57 detected at run start (boot changed from 1795499365 between the 2667 land and this run); no event number claimed.
- Prior lands: 2665 (12,206 B, md5 370799fe), 2666 (13,717 B, md5 308caa98), 2667 (12,500 B, md5 b1ef7bb8) — all intact, verified firsthand before writing.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2667 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head a130bdf4 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; fresh log byte-identical to the 2667 fresh log.
- Manifest: md5 5fea771b unchanged; clips_wired 128, pending_actions 3; staging source AnimationLibrary_Godot_Standard.gltf (2,459,987 B).
- Eye-check: previews/walk.png md5 2cadfb9a, 378,836 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B, md5 1eb970ce (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2668" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 11. End probes (firsthand, ~07:49 UTC)

- Goal hidden_files append: animw-2668walk-land-gate-a.txt — rc=0, tail verified.
- Lane home append: animw-2668walk-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795506338 — unchanged. Disk 76% used / 37G free at end.

## 12. Next step

- Next batch: 2669 RUN (settled rotation: ... 2667 GUARD -> 2668 WALK -> 2669 RUN). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
