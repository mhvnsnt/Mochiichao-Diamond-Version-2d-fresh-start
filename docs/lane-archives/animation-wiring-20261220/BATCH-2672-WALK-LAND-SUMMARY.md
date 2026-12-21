# BATCH 2672 — WALK — LAND SUMMARY

- Batch: 2672 WALK (settled rotation: 2669 RUN -> 2670 DANCE -> 2671 GUARD -> 2672 WALK).
- Run: LAND run, RE-DISPATCH (fresh re-run, NOT a copy-back). This file is the land record for batch 2672 WALK.
- Run start: 2026-11-24 ~05:53 CST / ~11:53 UTC. Run end: 2026-11-24 ~05:55 CST / ~11:55 UTC.
- Verdict: **LAND PASS — batch 2672 WALK landed.**
- Next batch: 2673 RUN (settled rotation: ... 2670 DANCE -> 2671 GUARD -> 2672 WALK -> 2673 RUN; repeating WALK -> RUN -> DANCE -> GUARD cycle). Not started by this run.
- Parent adjudication (firsthand, this run's dispatch): the 2671 summary named 2672 WALK as next, matching the settled rotation; this run lands WALK. No slot was re-labelled, re-landed, or skipped by this run.
- Re-dispatch context (firsthand, this run): the previous 2672 WALK attempt (dispatched 03:55 CST) was interrupted by a disk-write collapse that began (03:57, 03:59] CST; its /tmp check-only record was wiped by the VM reboot that cleared the collapse. This run re-did 2672 WALK fresh in its own session: gate probes, loader check, and upstream fetch were all re-run firsthand here, and every size/md5/hash below was observed by this run, not adopted from the earlier attempt. The earlier attempt's working files (fetch_upstream_2672_land.py, wh_batch2672_land_loader_check.mts/.log, wh_batch2672_land_fresh_upstream.json, animw-2672walk-land-gate-b.txt in goal hidden_files) were present at run start with mtimes ~09:57 UTC (collapse onset); they are working files, not landed summaries, and none of their contents was adopted — the loader script was diffed against 2671 (header-only difference) and re-run, and the fetch script was re-run, both producing fresh outputs verified below.
- Reboot context (detected at run start, NOT during this run): boot btime 1795520880 (2026-11-24 05:48:00 CST / 11:48:00 UTC) — the reboot that cleared the collapse; CHANGED from the 2671 land's boot 1795513597. No new reboot during this run; boot unchanged from gate probes through landing. No collapse was observed by this run — gate probes FULL-OK throughout, boot unchanged during the run — so no new collapse event number is claimed. Disk 76% used / 37G free at start and end.
- Prior batches: 2668 WALK, 2669 RUN, 2670 DANCE, 2671 GUARD LANDED immediately before this dispatch — verified firsthand by read-back in this run (see §3).

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2672* land file existed in the lane home, /tmp, or goal hidden_files/ at the guard check (~11:53 UTC) or at the re-check immediately before writing this file (~11:55 UTC). The only 2672-named files anywhere are this run's own working files (fetch_upstream_2672_land.py, wh_batch2672_land_loader_check.mts/.log, animw-2672walk-land-gate-a.txt / animw-2672walk-land-gate-b.txt in lane home hidden_files, wh_batch2672_land_fresh_upstream.json in goal hidden_files, 2672-pages-animw.txt in lane home hidden_files) plus the earlier interrupted attempt's leftovers listed in the header (working files only, no summary).
- Result: CLEAR — first and only 2672 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2672walk-land-gate, firsthand, ~11:56 UTC — note: timestamps in probe files read 11:56 UTC)

- Lane home hidden_files create + append: ~/workspace/mochiichao-work/western-heart-anims/hidden_files/animw-2672walk-land-gate-a.txt — rc=0 / rc=0, tails verified ("animw-2672walk-land-gate-a 2026-11-24T11:56:xxZ create" / "animw-2672walk-land-gate-a end-append 2026-11-24T11:56:xxZ ok"), 175 B, md5 56da997c11f33a0059ed27c146d5fcf8. (No hidden_files dir existed in the lane home at run start; this run created it. The earlier attempt's gate-b lived in goal hidden_files, not the lane home.)
- Lane home hidden_files create + append: ~/workspace/mochiichao-work/western-heart-anims/hidden_files/animw-2672walk-land-gate-b.txt — rc=0 / rc=0, tails verified ("animw-2672walk-land-gate-b 2026-11-24T11:56:xxZ create" / "animw-2672walk-land-gate-b end-append 2026-11-24T11:56:xxZ ok"), 175 B, md5 f58b5095fde78cc6d2a86d0c4a7147ba.
- /tmp copies: /tmp/animw-2672walk-land-gate-a.txt and /tmp/animw-2672walk-land-gate-b.txt — tails verified, md5s identical to the lane-home originals (56da997c / f58b5095).
- Boot at run start: btime 1795520880. Boot at gate probes: btime 1795520880 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795520880.

## 3. Prior-land verification (firsthand, before writing anything new)

- BATCH-2668-WALK-LAND-SUMMARY.md — 12,621 B, md5 eeaa5428180e95728ef110f2af7f53f6 — matches the 2671 land record.
- BATCH-2669-RUN-LAND-SUMMARY.md — 12,224 B, md5 796fd11de330a4f3bf42c064f44158e7 — matches the 2671 land record.
- BATCH-2670-DANCE-LAND-SUMMARY.md — 12,463 B, md5 28b8d4a59884611d0b5c6239049a2b6c — matches the 2671 land record.
- BATCH-2671-GUARD-LAND-SUMMARY.md — 12,480 B, md5 508732b992ef1d62ec2cf1027555ff53 — matches dispatch.
- All four prior lands intact. Counts before this land: BATCH-*-SUMMARY.md 2,536; LAND-only 125 — matches the 2671 land's after-counts (2,536 / 125).

## 4. Upstream re-verification (fresh, custom.github-api connector route, ~11:54 UTC)

- Fresh fetch script: fetch_upstream_2672_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Present from the earlier interrupted attempt; this run RE-RAN it fresh (did not adopt its earlier output) — BASELINE/OUT paths verified by read before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2672_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2671 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2671 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, UNCHANGED.
- Western-heart main head re-verified firsthand: a1f53dc625df36df29bee35d6ab4315edb2a4f86, date 2026-11-24T11:19:05Z, msg 'Merge pull request #1857 from mhvnsnt/muse/land-converted-r3' — CHANGED from the 2671 land's 3e28df3d (PR #1856). New head landed during the collapse window; no action taken by this run (upstream only, no pull).

## 5. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2672_land_loader_check.mts (present from the earlier interrupted attempt; diffed against wh_batch2671_land_loader_check.mts — header-only difference, batch 2671 GUARD -> 2672 WALK — then RE-RUN fresh by this run).
- Run: `bun wh_batch2672_land_loader_check.mts > wh_batch2672_land_loader_check.log 2>&1`, rc=0.
- Log: 4,055 B, md5 a6532035c22ecede5c64f6008fcdc6a0 — byte-identical to the 2671 fresh log (same md5). No header-count change, no action-line change.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — walk present exactly once as the resolved loader action, Quaternius Walk_Loop, frames 0-32 per the 2660/2664/2668 WALK mapping.
- Spot-checks (same as the 2671 precedent): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — unchanged from the 2671 log.

## 6. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — UNCHANGED vs the 2671 land. This run made NO manifest edit.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired).
- WALK family in the manifest: resolved clip quat-walk (Walk_Loop, frames 0-32, verified-direct-preview, previews/walk.png, 2,459,987 B, CC0 1.0 Quaternius Universal Animation Library) — UNCHANGED. Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand — matches the manifest clip bytes).

## 7. Eye-check — WALK, 1 preview file viewed firsthand

- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride: one leg forward, one leg back, arms relaxed at the sides, upright torso — reads as a walk. Same md5 as the 2660 WALK land record (2cadfb9a).
- Contrast check (firsthand, via the loader spot-checks in §5): the walk frame shows an upright mid-stride with arms relaxed, clearly distinct from run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high with a stepping split and crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2672" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2672 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.70s, md5 1eb970ce5a18bec7165f016df8238566 (same 404 body md5 as the 2671 record). Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2672-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 9. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,536 before this land, 2,537 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 125 before this land, 126 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 126th LAND summary in the lane home.

## 10. Verification

- Gate probes: FULL-OK both paths (lane home hidden_files + /tmp), rc=0 create + rc=0 append each, tails verified. Boot 1795520880 unchanged during this run. No new collapse during this run. Reboot is the 05:48 CST one that cleared the prior collapse; no event number claimed for this run.
- Prior lands: 2668 (12,621 B, md5 eeaa5428), 2669 (12,224 B, md5 796fd11d), 2670 (12,463 B, md5 28b8d4a5), 2671 (12,480 B, md5 508732b9) — all intact, verified firsthand before writing.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2671 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head a1f53dc6 (PR #1857) — new since 2671, noted, no action.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; fresh log byte-identical to the 2671 fresh log (md5 a6532035).
- Manifest: md5 5fea771b unchanged; clips_wired 128, pending_actions 3; staging source AnimationLibrary_Godot_Standard.gltf 2,459,987 B.
- Eye-check: previews/walk.png md5 2cadfb9a, 378,836 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B, md5 1eb970ce (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2672" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 11. End probes (firsthand, ~11:55 UTC)

- Lane home hidden_files append: animw-2672walk-land-gate-a.txt — rc=0, tail verified.
- Lane home hidden_files append: animw-2672walk-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795520880 — unchanged. Disk 76% used / 37G free at end.

## 12. Next step

- Next batch: 2673 RUN (settled rotation: ... 2671 GUARD -> 2672 WALK -> 2673 RUN). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
