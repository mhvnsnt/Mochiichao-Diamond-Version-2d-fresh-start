# BATCH 2674 — DANCE — LAND SUMMARY

- Batch: 2674 DANCE (settled rotation: 2671 GUARD -> 2672 WALK -> 2673 RUN -> 2674 DANCE).
- Run: LAND run. This file is the land record for batch 2674 DANCE.
- Run start: 2026-11-24 ~06:02 CST / ~12:02 UTC. Run end: 2026-11-24 ~06:05 CST / ~12:05 UTC.
- Verdict: **LAND PASS — batch 2674 DANCE landed.**
- Next batch: 2675 GUARD (settled rotation: ... 2672 WALK -> 2673 RUN -> 2674 DANCE -> 2675 GUARD; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2673 summary named 2674 DANCE as next, matching the settled rotation; this run lands DANCE. No slot was re-labelled, re-landed, or skipped by this run.
- Reboot context (detected at run start, NOT during this run): boot btime 1795520880 (reboot #87, 2026-11-24 05:48 CST) — UNCHANGED from the 2673 land's boot. No reboot occurred during this run; reboot count remains 87. No collapse was observed by this run — gate probes FULL-OK throughout, boot unchanged during the run — so no collapse event number is claimed. Disk 76% used / 37G free at start and end.
- Prior batches: 2671 GUARD, 2672 WALK, 2673 RUN LANDED immediately before this dispatch — verified firsthand by read-back in this run (see §3).
- Frame note (recorded, NOT resolved by this run): per the dispatch frame note, the lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run does not touch that item, does not re-label or re-land any slot. The firsthand land chain continues ... 2671 GUARD -> 2672 WALK -> 2673 RUN -> 2674 DANCE.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2674* land file existed in the lane home, /tmp, or goal hidden_files/ at the guard check (~12:03 UTC) or at the re-check immediately before writing this file (~12:04 UTC). The only 2674-named files anywhere are this run's own working files (fetch_upstream_2674_land.py, wh_batch2674_land_loader_check.mts/.log, animw-2674dance-land-gate-a.txt in goal hidden_files, animw-2674dance-land-gate-b.txt in the lane home, wh_batch2674_land_fresh_upstream.json + wh_batch2674_land_loader_fresh.log in goal hidden_files, 2674-pages-animw.txt in goal hidden_files). Parent-probe-2674*.txt files in goal hidden_files are the parent's own probes, not land files.
- Result: CLEAR — first and only 2674 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2674dance-land-gate, firsthand, ~12:03 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2674dance-land-gate-a.txt — rc=0 / rc=0, tails verified ("animw-2674dance-land-gate-a create 2026-11-24 06:03 CST" / "animw-2674dance-land-gate-a append 2026-11-24 06:03 CST"), 112 B, md5 95c02eecda5abd038e2983ac460bc5a6 at gate time.
- Lane home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2674dance-land-gate-b.txt — rc=0 / rc=0, tails verified ("animw-2674dance-land-gate-b create 2026-11-24 06:03 CST" / "animw-2674dance-land-gate-b append 2026-11-24 06:03 CST"), 112 B, md5 a6a48efe05f86a6eacc29b407d52aaaa at gate time.
- Boot at run start: btime 1795520880. Boot at gate probes: btime 1795520880 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795520880.

## 3. Prior-land verification (firsthand, before writing anything new)

- BATCH-2671-GUARD-LAND-SUMMARY.md — 12,480 B, md5 508732b992ef1d62ec2cf1027555ff53 — matches dispatch.
- BATCH-2672-WALK-LAND-SUMMARY.md — 14,301 B, md5 c7606607c3215e404a7ed0cc4184f6c0 — matches dispatch.
- BATCH-2673-RUN-LAND-SUMMARY.md — 12,804 B, md5 0c76f10bfade4391fa842948b07b4cec — matches dispatch.
- All three prior lands intact. Counts before this land: BATCH-*-SUMMARY.md 2,538; LAND-only 127 — matches dispatch.

## 4. Upstream re-verification (fresh, custom.github-api connector route, ~12:03 UTC)

- Fresh fetch script: fetch_upstream_2674_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2673_land.py (2673->2674, baseline 2672->2673, docstring RUN->DANCE); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2674_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2673 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2673 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, UNCHANGED.
- Western-heart main head re-verified firsthand: a1f53dc625df36df29bee35d6ab4315edb2a4f86, date 2026-11-24T11:19:05Z, msg 'Merge pull request #1857 from mhvnsnt/muse/land-converted-r3 / Land preview-clips' — UNCHANGED from the 2673 land (same a1f53dc6, PR #1857). The 6 candidate dirs are byte-identical; recorded plainly, no action taken.

## 5. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2674_land_loader_check.mts (created this run by adapting wh_batch2673_land_loader_check.mts; header names 2674 DANCE, "Resolves dance", dance moved first in the check list, duplicate dance entry removed).
- Run: `bun wh_batch2674_land_loader_check.mts > wh_batch2674_land_loader_fresh.log 2>&1`, rc=0. Log also copied to lane-home wh_batch2674_land_loader_check.log.
- Log diff vs the 2673 fresh log (wh_batch2673_land_loader_check.log): content IDENTICAL except the dance line's position (line 2 here, line 7 there — check-list order only). Every resolution line byte-identical; diff rc=1 on position only.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null — dance present exactly once as the resolved loader action, CMU lambada loop.
- Spot-checks (same as the 2670 precedent): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — unchanged from the 2673 log.

## 6. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — UNCHANGED vs the 2673 land. This run made NO manifest edit.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired).
- DANCE family in the manifest: resolved clip cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72, verified-direct-preview, previews/b2-dance-lambada-36.png) — UNCHANGED. Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (verified firsthand via the loader path — matches the manifest clip source).

## 7. Eye-check — DANCE, 1 preview file viewed firsthand

- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B, PNG 640x640 — PASS. Gray FK stick-figure mannequin on a dark-gray background over a light-gray floor plane, mid-dance at frame 36 of 72: right arm extended out to the side and slightly down, left arm raised high up and bent at the elbow (hand near head height), torso slightly leaned, legs in a mid-step with one foot lifted off the floor — reads as a dance/lambada pose.
- Contrast check (firsthand, via the loader spot-checks in §5 and the viewed frame): the dance frame shows one arm raised high with a stepping split and a lifted foot, clearly distinct from walk (upright mid-stride, arms relaxed), run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2674" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2674 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), md5 1eb970ce5a18bec7165f016df8238566. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2674-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 9. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,538 before this land, 2,539 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 127 before this land, 128 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 128th LAND summary in the lane home.

## 10. Verification

- Gate probes: FULL-OK both paths (goal hidden_files + lane home), rc=0 create + rc=0 append each, tails verified. Boot 1795520880 unchanged during this run. No new collapse during this run. No reboot between the 2673 land and this run; reboot count remains 87.
- Prior lands: 2671 (12,480 B, md5 508732b9), 2672 (14,301 B, md5 c7606607), 2673 (12,804 B, md5 0c76f10b) — all intact, verified firsthand before writing.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2673 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head a1f53dc6 (PR #1857) unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; fresh log content-identical to the 2673 fresh log (dance line position only).
- Manifest: md5 5fea771b unchanged; clips_wired 128, pending_actions 3; staging source cmu_55_02_lambada_loop.bvh.
- Eye-check: previews/b2-dance-lambada-36.png md5 8605a798, 337,824 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B, md5 1eb970ce (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2674" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 11. End probes (firsthand, ~12:05 UTC)

- Goal hidden_files append: animw-2674dance-land-gate-a.txt — rc=0, tail verified.
- Lane home append: animw-2674dance-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795520880 — unchanged. Disk 76% used / 37G free at end.

## 12. Next step

- Next batch: 2675 GUARD (settled rotation: ... 2673 RUN -> 2674 DANCE -> 2675 GUARD). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
