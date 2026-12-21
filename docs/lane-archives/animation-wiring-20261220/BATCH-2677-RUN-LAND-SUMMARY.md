# BATCH 2677 — RUN — LAND SUMMARY

- Batch: 2677 RUN (settled rotation: 2674 DANCE -> 2675 GUARD -> 2676 WALK -> 2677 RUN).
- Run: LAND run. This file is the land record for batch 2677 RUN.
- Run start: 2026-11-24 ~06:16 CST / ~12:16 UTC. Run end: 2026-11-24 ~06:18 CST / ~12:18 UTC.
- Verdict: **LAND PASS — batch 2677 RUN landed.**
- Next batch: 2678 DANCE (settled rotation: ... 2675 GUARD -> 2676 WALK -> 2677 RUN -> 2678 DANCE; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2676 summary named 2677 RUN as next, matching the settled rotation; this run lands RUN. No slot was re-labelled, re-landed, or skipped by this run.
- Reboot context (detected at run start, NOT during this run): boot btime 1795520880 (reboot #87, 2026-11-24 05:48 CST) — UNCHANGED from the 2676 land's boot. No reboot occurred during this run; reboot count remains 87. No collapse was observed by this run — gate probes FULL-OK throughout, boot unchanged during the run — so no collapse event number is claimed. Disk 76% used / 37G free at start and end.
- Prior batches: 2672 WALK, 2673 RUN, 2674 DANCE, 2675 GUARD, 2676 WALK LANDED immediately before this dispatch — verified firsthand by read-back in this run (see §3).
- Frame note (recorded, NOT resolved by this run): per the dispatch frame note, the lane frame says 2566 AP is LANDED via BATCH-2564 while the main-parent frame still lists 2566 AP owed pending a 2571 AP-label land run. This run does not touch that item, does not re-label or re-land any slot. The firsthand land chain continues ... 2673 RUN -> 2674 DANCE -> 2675 GUARD -> 2676 WALK -> 2677 RUN.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2677* land file existed in the lane home, lane-home hidden_files, /tmp, or goal hidden_files/ at the guard check (~12:16 UTC) or at the re-check immediately before writing this file (~12:18 UTC). The only 2677-named files anywhere are this run's own working files (fetch_upstream_2677_land.py, wh_batch2677_land_loader_check.mts/.log, animw-2677run-land-gate-a.txt in goal hidden_files, animw-2677run-land-gate-b.txt in the lane home, animw-2677run-land-gate-a.txt in lane-home hidden_files, animw-2677run-land-gate-b.txt in /tmp, wh_batch2677_land_fresh_upstream.json + wh_batch2677_land_loader_fresh.log in goal hidden_files, 2677-pages-animw-fresh.txt in /tmp) plus the parent's own probes (parent-probe-2677.txt in goal hidden_files, 2677-pages-animw.txt in /tmp — see §8, this run did NOT overwrite it; its fresh curl was byte-identical).
- Result: CLEAR — first and only 2677 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2677run-land-gate, firsthand, ~12:16 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2677run-land-gate-a.txt — rc=0 / rc=0, tails verified ("animw-2677run-land-gate-a create 2026-11-24 06:16 CST" / "animw-2677run-land-gate-a append 2026-11-24 06:16 CST"), 108 B, md5 4ef4f0bcbc217a197d4bcc1219e867eb at gate time.
- Lane home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2677run-land-gate-b.txt — rc=0 / rc=0, tails verified ("animw-2677run-land-gate-b create 2026-11-24 06:16 CST" / "animw-2677run-land-gate-b append 2026-11-24 06:16 CST"), 108 B, md5 e54224ee8fe057cc81358f6b66b289bb at gate time.
- Lane home hidden_files create + append: ~/workspace/mochiichao-work/western-heart-anims/hidden_files/animw-2677run-land-gate-a.txt — rc=0 / rc=0, tails verified, 108 B, md5 4ef4f0bcbc217a197d4bcc1219e867eb at gate time (same content as the goal copy).
- /tmp create + append: /tmp/animw-2677run-land-gate-b.txt — rc=0 / rc=0, tails verified, 108 B, md5 e54224ee8fe057cc81358f6b66b289bb at gate time (same content as the lane-home copy).
- End appends (§11) appended one line to each of the four probe files: all four 169 B at end of run; goal-a and hidden-files-a md5 77741c94daa706a55f802d023f02721b; lane-b and /tmp-b md5 d2fc0452ab0f5eb750736d9fefd9a578.
- Boot at run start: btime 1795520880. Boot at gate probes: btime 1795520880 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795520880.

## 3. Prior-land verification (firsthand, before writing anything new)

- BATCH-2672-WALK-LAND-SUMMARY.md — 14,301 B, md5 c7606607c3215e404a7ed0cc4184f6c0 — matches dispatch.
- BATCH-2673-RUN-LAND-SUMMARY.md — 12,804 B, md5 0c76f10bfade4391fa842948b07b4cec — matches dispatch.
- BATCH-2674-DANCE-LAND-SUMMARY.md — 13,119 B, md5 e438227ff19d1ec5f80e930cedc9952b — matches dispatch.
- BATCH-2675-GUARD-LAND-SUMMARY.md — 13,103 B, md5 975001b3862692256c60e0e5875f041b — matches dispatch.
- BATCH-2676-WALK-LAND-SUMMARY.md — 14,436 B, md5 e3b1966349aef31da9c148d46a24147b — matches dispatch.
- All five prior lands intact. Counts before this land: BATCH-*-SUMMARY.md 2,541; LAND-only 130 — matches the 2676 post-land counts.

## 4. Upstream re-verification (fresh, custom.github-api connector route, ~12:17 UTC)

- Fresh fetch script: fetch_upstream_2677_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2676_land.py (2676->2677, baseline 2675->2676, docstring WALK->RUN); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2677_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2676 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2676 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, UNCHANGED.
- Western-heart main head re-verified firsthand: a1f53dc625df36df29bee35d6ab4315edb2a4f86, date 2026-11-24T11:19:05Z, msg 'Merge pull request #1857 from mhvnsnt/muse/land-converted-r3 / Land preview-clips' — UNCHANGED from the 2676 land (same a1f53dc6, PR #1857). The 6 candidate dirs are byte-identical; recorded plainly, no action taken.

## 5. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2677_land_loader_check.mts (created this run by adapting wh_batch2676_land_loader_check.mts; header-only difference, batch 2676 WALK -> 2677 RUN, verified by diff).
- Run: `bun wh_batch2677_land_loader_check.mts > wh_batch2677_land_loader_fresh.log 2>&1`, rc=0. Log also copied to goal hidden_files/wh_batch2677_land_loader_fresh.log.
- Log: 4,055 B, md5 a6532035c22ecede5c64f6008fcdc6a0 — byte-identical to the 2676 fresh log (diff rc=0). No header-count change, no action-line change.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — run present exactly once as the resolved loader action, Quaternius Sprint_Loop, frames 0-16 per the 2661/2665/2669/2673 RUN mapping.
- Spot-checks (same as the 2676 precedent): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — unchanged from the 2676 log.

## 6. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — UNCHANGED vs the 2676 land. This run made NO manifest edit.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired).
- RUN family in the manifest: resolved clip quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png, 2,459,987 B, CC0 1.0 Quaternius Universal Animation Library) — UNCHANGED. Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand — matches the manifest clip bytes).

## 7. Eye-check — RUN, 1 preview file viewed firsthand

- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B, PNG 640x640 — PASS. Orange mannequin in a forward-leaning sprint: torso pitched forward, one leg extended forward, the other trailing back, arms bent and pumping at the chest — reads as a run.
- Contrast check (firsthand, via the loader spot-checks in §5 and the viewed frame): the run frame shows a forward-leaning sprint with legs split wide and arms pumping, clearly distinct from walk (upright mid-stride, arms relaxed at the sides), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high with a stepping split and a lifted foot), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2677" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2677 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.61s, md5 1eb970ce5a18bec7165f016df8238566 (same 404 body md5 as the 2676 record). Expected standing blocker; no republish attempted — not this run's job. Record: the parent's probe file /tmp/2677-pages-animw.txt already existed at run start (same 9,115 B / md5 1eb970ce); this run's fresh curl to /tmp/2677-pages-animw-fresh.txt was byte-identical (cmp clean), so the existing parent file was left untouched — nothing overwritten.

## 9. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,541 before this land, 2,542 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 130 before this land, 131 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 131st LAND summary in the lane home.

## 10. Verification

- Gate probes: FULL-OK on all four paths (goal hidden_files, lane home, lane-home hidden_files, /tmp), rc=0 create + rc=0 append each, tails verified. Boot 1795520880 unchanged during this run. No new collapse during this run. No reboot between the 2676 land and this run; reboot count remains 87.
- Prior lands: 2672 (14,301 B, md5 c7606607), 2673 (12,804 B, md5 0c76f10b), 2674 (13,119 B, md5 e438227f), 2675 (13,103 B, md5 975001b3), 2676 (14,436 B, md5 e3b19663) — all intact, verified firsthand before writing.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2676 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head a1f53dc6 (PR #1857) unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; fresh log byte-identical to the 2676 fresh log (md5 a6532035).
- Manifest: md5 5fea771b unchanged; clips_wired 128, pending_actions 3; staging source AnimationLibrary_Godot_Standard.gltf 2,459,987 B.
- Eye-check: previews/run.png md5 448f38ba, 375,270 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B, md5 1eb970ce (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2677" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 11. End probes (firsthand, ~12:18 UTC)

- Goal hidden_files append: animw-2677run-land-gate-a.txt — rc=0, tail verified.
- Lane home append: animw-2677run-land-gate-b.txt — rc=0, tail verified.
- Lane home hidden_files append: animw-2677run-land-gate-a.txt — rc=0, tail verified.
- /tmp append: animw-2677run-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795520880 — unchanged. Disk 76% used / 37G free at end.

## 12. Next step

- Next batch: 2678 DANCE (settled rotation: ... 2676 WALK -> 2677 RUN -> 2678 DANCE). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
