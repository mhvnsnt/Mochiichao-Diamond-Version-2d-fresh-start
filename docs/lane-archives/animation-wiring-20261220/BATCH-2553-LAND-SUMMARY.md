# BATCH 2553 — DANCE — LAND SUMMARY (LANDED)

- Batch: 2553 DANCE
- Run: land run, Sat 2026-11-21 ~05:15–05:18 CST / 11:15–11:18 UTC (run start 11:15:47 UTC).
- Rotation (7-cycle): ...2548 SIT -> 2549 WALK -> 2550 IDLE -> 2551 RUN -> 2552 ATTACK-PUNCH -> 2553 DANCE.
- Dispatch: 2553 DANCE (next owed slot after the 2552 ATTACK-PUNCH landing; fresh re-run — all event-55 /tmp check-only records were destroyed by VM reboot #50; nothing copied back, every number reproduced from sources this run).
- Ordinal basis: parent batch-number basis — if landed, 497th home-landed / 526th consecutive. Known +1 basis dispute (2533-derived, from the documented 2516 double-slot overlap) is flagged, not silently re-numbered. A parallel parent frame counts landings differently — frames preserved, not merged.

## Collapse event 55 — clearance (parent-verified firsthand at dispatch; re-verified firsthand this run)

- Event 55 ENDED ~05:08 CST via VM reboot #50 (boot Nov 21 11:08 UTC). Parent gate probes 2615a/b FULL-OK ~05:15 CST + 5,500 B bulk write rc=0, md5 23350b3e.
- This run, firsthand: boot still Nov 21 11:08 UTC at start (11:15:47 UTC, uptime 7 min) AND at pre-landing re-check (11:17:22 UTC) — no new reboot, no new collapse during this run.
- Gate probes this run (start, 11:15:51 UTC): home-root ~/probe-2553a.txt create+append rc=0, tail verified; lane-home ~/workspace/mochiichao-work/western-heart-anims/probe-2553b.txt create+append rc=0, tail verified; /tmp/probe-2553c.txt create+append rc=0, tail verified. 5,500 B bulk write lane-home parent-bulk-2553.txt rc=0, md5 `4d7369bf` (expected value), 5,500 B.
- Disk at start: 150G, 112G used, 37G free (76%); same at pre-landing re-check.

## Duplicate-stop (firsthand)

- Before starting: no BATCH-2553* file on home; home BATCH-*-SUMMARY.md count 2,416. BATCH-2552-LAND-SUMMARY.md present, 14,606 B (parent-verified).
- Immediately before landing (11:17:22 UTC): still no BATCH-2553* file on home; count still 2,416; boot unchanged. No parallel worker landed 2553; no race. Proceeded.
- Note: the chat-owned agent reconstructing HF notes [2469]–[2537] stages on HOME, not in western-heart-anims, and did not touch this lane during this run.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2553_land_check_run.py (adapted by hand from the 2552 script; batch numbers substituted; baselines 2552-land + 2551). Exit 0.
- Baseline-shape correction found firsthand this run: the dispatch's "known bug" note is inverted vs the files on disk — the 2551 JSON IS a wrapper ({dirs, head_sha, head_date, head_message, open_pr_count, open_prs}; western-heart head bcafff1a, 2026-11-21T06:25:11Z, 47 open PRs), while the 2552 JSON (md5 81dbbd3cfd32687a2368223b52f7932b) is a PLAIN dirs dict (6 keys). This run compared 2551 via b['dirs'] and 2552 directly. No data was mis-compared.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2553_land_fresh_upstream.json, 9,180 B, md5 `39b374195f5b8b97c962e5a0ab2b12f6`, written in the 2551 WRAPPER shape (western-heart head + open PRs).
- Western-heart main head: UNCHANGED — 38b0dba3911ad2db375c902ea6d6593955b5b1bb, 2026-11-21T08:25:59Z, "Merge pull request #1813 from mhvnsnt/lane-e-phase2-docs". Open PRs 48, same list as the 2552 run: [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1802, 1803, 1806, 1810, 1811, 1812]. No PR merged since the 2552 run: the closed-PR scan lists only #1813 (merged_at 2026-11-21T08:26:00Z — the same merge the 2552 run already counted; its head-commit date 08:25:59Z is 1 s before its merged_at).
- Normalized per-dir comparison (name/sha/size/type) of all 6 animation dirs vs 2552-land AND vs 2551: ALL 6 DIRS IDENTICAL against both baselines. Entry counts: western-heart/anims/show/cape-jones 13, western-heart/assets/free-pull-1/cmu-mocap/fighting 16, western-heart/game/assets/anim/oss/community 11, cape-jones/3d-assets/animation/mocap-cmu 15, cape-jones/3d-assets/animation/mocap-sit 2, AshLane-prototype/public/motion/ual 5.
- Context only (no game-repo change): fresh-start main head 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429] — matches dispatch.

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541–2552. NO manifest edit made (no value provably wrong).
- Manifest counts (m.counts): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0, byte mismatches 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.
- Staged glTF on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423` (first 8 `4e8929db`) — matches manifest bytes and the 2545/2551/2552 values.

## DANCE clips (settled: loader resolves to the CMU lambada)

- Dance family in manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04).
- Settled clip cmu-dance-lambada: clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, license CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit), staged_path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, bytes 58,629, retarget_status pending (target WH-Canonical-22), notes "Dance loop: arms wide (one raised), stepping legs, hips in a dance step. 72-frame loop at 24 fps (frame time 0.0417), mid-frame 36. New action word 'dance' (social/NPC use, not combat)."
- quat-dance: clip_name Dance_Loop, frames 0-24, bytes 2,459,987, verification verified-direct-preview, preview previews/b3-quat-Dance_Loop.png, license CC0 1.0 (Quaternius Universal Animation Library, free standard set), same staged glTF. Notes: mid-frame alone reads as a standing step, so verified on three frames — mid, 0.25 (previews/b3-quat2-Dance_Loop-0_25.png), 0.75 (previews/b3-quat2-Dance_Loop-0_75.png).
- cj-dance-15-04: clip_name "15_04 dance loop (multi-activity trial, dance window)", frames 12625-13100 (source frames @120fps; 96 frames @24fps), bytes 17,068,089, verification verified-fk-stick-render, preview previews/b1073-dance-1504-12800.png, license CMU Graphics Lab Motion Capture Database, free for research and commercial use (NSF EIA-0196217 credit), staged_path staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh.
- Staged files verified on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh exists, 58,629 B (matches manifest bytes), md5 `1837908406574c681e8cc0dea54f8eef`; staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh exists, 17,068,089 B, md5 `e93dd8957e288edb156041208f80288e` (same as the 2539 landed record).

## Loader check (bun, firsthand)

- Scripts: /tmp/wh_batch2553_land_loader_check.mts (written fresh for dance; reads r.clip), /tmp/wh_batch2553_land_loader_spotcheck.mts (copied from 2552), /tmp/wh_batch2553_vocab.mts (copied from 2552). All bun exit 0.
- `playClip(m, "human-player", "dance")` => clip cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- `pendingReason(m, "dance")` => null (wired, no pending blocker).
- `playClip(m, "human-player", "dance-cross")` => null (no such action word; cross is not a dance variant).
- Spot checks match 2539/2545/2551/2552 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.
- `pendingReason(m, "intro")` => the long recorded reason (intro stays unwired, no segment invented). `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip attack-kick still correctly returns null, as in 2545–2552.
- Vocabulary, resolved firsthand: listActions(m, "human-player") = 87, manifest action_vocabulary.length = 83. Both are correct under their own definitions — the loader header's "Total after batch 1073: 127 clips, 87 actions" is the distinct-clip-action count (87), while the manifest's action_vocabulary list (83) holds 3 template entries (attack-<name>, intro, reaction-<name>) and lacks 7 concrete words (attack-punch, attack-karate-kick, attack-block, attack-mixed, attack-front-kick, reaction-anger, reaction-laugh). Same reconciliation as 2552 — no manifest change, no loader change.

## Eye-check (firsthand, DANCE previews viewed this run)

- previews/b2-dance-lambada-36.png (337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`) viewed directly: a grey FK stick figure on a light-grey ground plane against a dark-grey background, one arm raised high above the head, the other arm extended out to the side, legs in a stepping pose with feet off the ground. Unambiguously DANCE — not idle (arms raised/wide, stepping legs), not walk/run (standing in place, no forward lean, no stride), not guard (no fists-up stance), not sit (standing), not kick/punch (no strike). Verdict: PASS. md5 reproduces the event-54 check-only eye value `8605a798` and the landed 2539 DANCE record exactly.
- previews/b3-quat-Dance_Loop.png (382,405 B, md5 `f1500b40824357b35d2ae56fbfc26bb8`) viewed directly: an orange mannequin, arms bent forward at waist height, knees bent, weight shifting in place — a dance-loop beat, not idle (knees bent, arms in motion pose), not walk (standing in place, no stride), not guard (no fists-up stance). Verdict: PASS. md5 reproduces the landed 2539 record.
- previews/b3-quat2-Dance_Loop-0_25.png (389,154 B, md5 `ea1992b79493d035eb6b57dfaad09aed`) viewed directly: same orange mannequin stepping, arms swinging out to the sides — opposite-phase dance step. Verdict: PASS.
- previews/b3-quat2-Dance_Loop-0_75.png (389,479 B, md5 `1019c8997737a573ecf24fa0a8632601`) viewed directly: same orange mannequin, opposite step, arms swung — dance. Verdict: PASS.
- previews/b1073-dance-1504-12800.png (58,265 B, md5 `07a02d3dcc2744c334f1f20431e937db`) viewed directly: FK stick render, front + side views, labelled "15_04 dance window, source frame 12800" — crouched wide-stance dance dip, hips ~12.3, right hand ~22.3 above head ~19.6, feet near ground. Verdict: PASS. md5 reproduces the landed 2539 record.
- Baseline note: the dispatch named the landed 2539 record "BATCH-2539-LAND-SUMMARY.md"; on home it is actually BATCH-2539-SUMMARY.md (9,421 B, md5 `7965ebdddce89a9bfe283f28ba69f6d0` — matches the dispatch md5 exactly). The LAND-SUMMARY distinct-filename convention began at 2545; 2539's landed record keeps the older name. Its loader/eye values (dance => cmu-dance-lambada 1-72; preview md5s 8605a798 / f1500b40 / 07a02d3d) are all reproduced by this run.

## Landing

- Written to /tmp/BATCH-2553-LAND-SUMMARY.md first, then copied to ~/workspace/mochiichao-work/western-heart-anims/BATCH-2553-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2553-SUMMARY.md exists on home).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2553-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH-*-SUMMARY.md count BEFORE 2,416 / AFTER 2,417 (net +1 = this landing only).
- Mtime-scan: only the 2553 file newer than run start (11:15:47 UTC).

## Outcome

LAND PASS. DANCE (cmu-dance-lambada / cmu_55_02_lambada_loop, frames 1-72) verified firsthand end to end: upstream animation dirs identical (normalized vs 2552-land and vs 2551) with the western-heart head unchanged at 38b0dba3 (no PR merged since the 2552 run), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with dance resolving to the correct clip, pendingReason null, all five DANCE previews eye-checked PASS with md5s reproduced exactly (settled b2-dance-lambada-36.png md5 `8605a798` matches the event-54 check-only eye value and the landed 2539 DANCE record). Event-55 clearance verified firsthand (this run's probes 2553 FULL-OK, boot unchanged); summary landed to home with md5 match. Vocab 83 vs 87 reconciled firsthand (two measures, both correct). Still owed after this run (do NOT run them): 2554–2567 (14 batches). Parent owns dispatch, oldest first, one step per run.

## Files produced this run

- /tmp/BATCH-2553-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2553_land_check_run.py
- /tmp/wh_batch2553_land_loader_check.mts + /tmp/wh_batch2553_land_loader_check.log
- /tmp/wh_batch2553_land_loader_spotcheck.mts + /tmp/wh_batch2553_land_loader_spotcheck.log
- /tmp/wh_batch2553_vocab.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2553_land_fresh_upstream.json (9,180 B, md5 39b374195f5b8b97c962e5a0ab2b12f6)
- ~/workspace/mochiichao-work/western-heart-anims/parent-bulk-2553.txt (5,500 B, md5 4d7369bf)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2553-LAND-SUMMARY.md (landed copy)
