# BATCH 2554 — GUARD — LAND SUMMARY (LANDED)

- Batch: 2554 GUARD
- Run: land run, Sat 2026-11-21 ~05:22–05:24 CST / 11:22–11:24 UTC (run start 11:22:34 UTC).
- Rotation (7-cycle): ...2549 WALK -> 2550 IDLE -> 2551 RUN -> 2552 ATTACK-PUNCH -> 2553 DANCE -> 2554 GUARD.
- Dispatch: 2554 GUARD (next owed slot after the 2553 DANCE landing; fresh re-run — all event-54/55 /tmp check-only records were destroyed by VM reboots #49/#50; nothing copied back, every number reproduced from sources this run).
- Ordinal basis: parent batch-number basis — if landed, 498th home-landed / 527th consecutive. Known +1 basis dispute (2533-derived, from the documented 2516 double-slot overlap) is flagged, not silently re-numbered. A parallel parent frame counts landings differently — frames preserved, not merged.

## Collapse event 55 — clearance (parent-verified firsthand at dispatch; re-verified firsthand this run)

- Event 55 ENDED ~05:08 CST via VM reboot #50 (boot Nov 21 11:08 UTC). Parent gate probes FULL-OK ~05:21 CST + 5,500 B bulk write rc=0, md5 23350b3e.
- This run, firsthand: boot still Nov 21 11:08:36 UTC at start (11:22:34 UTC) AND at pre-landing re-check (11:23:58 UTC) — no new reboot, no new collapse during this run.
- Gate probes this run (start, 11:22:38 UTC): home-root ~/probe-2554a.txt create+append rc=0, tail verified; lane-home ~/workspace/mochiichao-work/western-heart-anims/probe-2554b.txt create+append rc=0, tail verified; /tmp/probe-2554c.txt create+append rc=0, tail verified. 5,500 B bulk write lane-home parent-bulk-2554.txt rc=0, md5 `23350b3e` (x-fill; matches the parent's clearance bulk md5 exactly), 5,500 B.
- Disk at start: 150G, 112G used, 37G free (76%); same at pre-landing re-check.

## Duplicate-stop (firsthand)

- Before starting: no BATCH-2554* file on home; home BATCH-*-SUMMARY.md count 2,417. BATCH-2553-LAND-SUMMARY.md present, 14,122 B (parent-verified, md5 bb094d8cb360a48ff44a8141a106ffdb).
- Immediately before landing (11:23:58 UTC): still no BATCH-2554* file on home; count still 2,417; boot unchanged. No parallel worker landed 2554; no race. Proceeded.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2554_land_check_run.py (adapted by hand from the 2553 script; batch numbers substituted; baselines 2553-land + 2552). Exit 0.
- Baseline-shape note (verified firsthand this run): the 2553 JSON IS a wrapper ({dirs, head_sha, head_date, head_message, open_pr_count, open_prs}; western-heart head 38b0dba3, 2026-11-21T08:25:59Z, 48 open PRs), while the 2552 JSON is a PLAIN dirs dict (6 keys, md5 81dbbd3cfd32687a2368223b52f7932b). This run compared 2553 via b['dirs'] and 2552 directly. No data was mis-compared.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2554_land_fresh_upstream.json, 9,146 B, md5 `7d61a61126908849a68cb6c615d24425`, written in the WRAPPER shape (western-heart head + open PRs).
- Western-heart main head: CHANGED vs the 2553-land baseline — 21e301c5c5948bf4010bf5d151fbe1130ff25b60, 2026-11-21T11:22:19Z, "Merge pull request #1811 from mhvnsnt/lane-3-sfxt-docs" (was 38b0dba3911ad2db375c902ea6d6593955b5b1bb, 2026-11-21T08:25:59Z, PR #1813). Open PRs 44 (was 48).
- Four PRs merged since the 2553 run, all docs-only by title (firsthand, titles fetched via API): #1802 "docs(research): VF5 teardown hunt 2026-11-20 — no complete working VF5 teardown exists" (merged 11:18:20Z), #1806 "Fix Zen / Gyou / Saku Ra / Jin_soul canon confusion (documents + data)" (11:19:37Z), #1810 "Vendor Dantarion sf4tools (SFIV bac/bcm toolchain) + teardown records" (11:20:58Z), #1811 "Record SFxT teardown hunt (docs-only findings record)" (11:22:20Z). Plus #1813 (08:26:00Z), already counted by the 2553 run. The merges landed 11:18–11:22 UTC, i.e. after the 2553 landing and during this run's gate window — the head moved while this run was in flight, not before dispatch.
- Normalized per-dir comparison (name/sha/size/type) of all 6 animation dirs vs 2553-land AND vs 2552: ALL 6 DIRS IDENTICAL against both baselines. Entry counts: western-heart/anims/show/cape-jones 13, western-heart/assets/free-pull-1/cmu-mocap/fighting 16, western-heart/game/assets/anim/oss/community 11, cape-jones/3d-assets/animation/mocap-cmu 15, cape-jones/3d-assets/animation/mocap-sit 2, AshLane-prototype/public/motion/ual 5. The four merged PRs touched none of the 6 animation dirs — no anim impact; this GUARD verification is unaffected.
- Context only (no game-repo change): fresh-start main head 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429] — matches dispatch.

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2540–2553. NO manifest edit made (no value provably wrong).
- Manifest counts (m.counts): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0, missing preview on disk 0, byte mismatches 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.
- Staged files verified on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh exists, 3,675,245 B, md5 `808fb346d6bdf8bc2f29394283519d45` (matches the 2540 record); staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf exists, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423`; staging-ual2/public/motion/ual/UAL2_Standard.glb exists, 7,914,300 B, md5 `f45bace11b1268608fcaea194a17c1ba`.

## GUARD clips (settled: loader resolves to the CMU boxing trim)

- Guard family in manifest (action == "guard"): 2 clips (cmu-guard-13-17, quat-guard-enter). Plus related guard-sword clip ual2-guard-sword (action "guard-sword").
- Settled clip cmu-guard-13-17: clip_name "13_17 (Boxing) TRIMMED guard hold", frames 3176-3296 TRIM (preview 3236), bytes 3,675,245, verification verified-direct-preview, preview previews/b2-guard-1317-3236.png, license CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit), staged_path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, retarget_status pending (target WH-Canonical-22), notes "TRIM, NOT WHOLE FILE: low-motion window 3176-3296 (mean joint speed 0.10, hands ~2 units below head = face height), preview frame 3236 shows feet planted, fists up in front of face/chest, torso upright. The whole 13_17 file is a boxing sequence and must NOT be used as guard. Also the cape-jones guard source per SOURCES.md."
- quat-guard-enter: clip_name Punch_Enter, frames 0-20, bytes 2,459,987, verification verified-direct-preview, preview previews/b3-quat-Punch_Enter.png, license CC0 1.0 (Quaternius Universal Animation Library, free standard set), same staged glTF.
- ual2-guard-sword: clip_name Sword_Block, frames 0-29, bytes 7,914,300, verification verified-direct-preview, preview previews/b4-ual2-Sword_Block.png, license CC0 1.0 (Quaternius Universal Animation Library, free standard set), staged_path staging-ual2/public/motion/ual/UAL2_Standard.glb.

## Loader check (bun, firsthand)

- Scripts: /tmp/wh_batch2554_land_loader_check.mts (written fresh for guard; reads r.clip), /tmp/wh_batch2554_land_loader_spotcheck.mts (copied from 2553), /tmp/wh_batch2554_vocab.mts (copied from 2553). All bun exit 0.
- `playClip(m, "human-player", "guard")` => clip cmu-guard-13-17, clip_name "13_17 (Boxing) TRIMMED guard hold", frames 3176-3296 TRIM (preview 3236), path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- `pendingReason(m, "guard")` => null (wired, no pending blocker).
- Spot checks match 2539/2545/2551/2552/2553 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.
- `pendingReason(m, "intro")` => the long recorded reason (intro stays unwired, no segment invented). `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip attack-kick still correctly returns null, as in 2545–2553.
- Vocabulary, resolved firsthand: listActions(m, "human-player") = 87, manifest action_vocabulary.length = 83. Both are correct under their own definitions — the loader header's "Total after batch 1073: 127 clips, 87 actions" is the distinct-clip-action count (87), while the manifest's action_vocabulary list (83) holds 3 template entries (attack-<name>, intro, reaction-<name>) and lacks 7 concrete words (attack-punch, attack-karate-kick, attack-block, attack-mixed, attack-front-kick, reaction-anger, reaction-laugh). Same reconciliation as 2552/2553 — no manifest change, no loader change.

## Eye-check (firsthand, GUARD previews viewed this run)

- previews/b2-guard-1317-3236.png (343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`) viewed directly: a grey FK stick figure on a light-grey ground plane against a dark-grey background, feet planted in a staggered stance, both fists raised up in front of the face/chest, torso upright — a boxing guard hold. Unambiguously GUARD — not idle (fists up, staggered stance), not walk/run (standing in place, no stride, no forward lean), not attack-punch (no arm extended forward as a strike — both fists held up), not sit (standing), not kick (no leg raised as a strike). Verdict: PASS. md5 reproduces the 572dbcce baseline (2594 + 2601 GUARD check-only passes, event-54 check-only eye value, and the landed 2540 GUARD record) exactly.
- previews/b3-quat-Punch_Enter.png (380,967 B, md5 `6300c69db666290eca34df1d2aceaf60`) viewed directly: an orange mannequin, both fists up in front of the face, stepping forward into a guard — a guard entry, fists up. Verdict: PASS. md5 reproduces the landed 2540 record.
- previews/b4-ual2-Sword_Block.png (390,012 B, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`) viewed directly: an orange mannequin in a wide defensive crouch, knees bent, arms out to the sides in a bracing block pose — a sword-block guard stance. Verdict: PASS. md5 reproduces the landed 2540 record.
- Baseline note: the dispatch named the landed 2540 record "BATCH-2540-LAND-SUMMARY.md"; on home it is actually BATCH-2540-SUMMARY.md (the LAND-SUMMARY distinct-filename convention began at 2545; 2540's landed record keeps the older name). Its loader/eye values (guard => cmu-guard-13-17 3176-3296; preview md5s 572dbcce / 6300c69d / 808c2ceb) are all reproduced by this run.

## Landing

- Written to /tmp/BATCH-2554-LAND-SUMMARY.md first, then copied to ~/workspace/mochiichao-work/western-heart-anims/BATCH-2554-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2554-SUMMARY.md exists on home).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2554-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH-*-SUMMARY.md count BEFORE 2,417 / AFTER 2,418 (net +1 = this landing only).
- Mtime-scan: only the 2554 file newer than run start (11:22:34 UTC).

## Outcome

LAND PASS. GUARD (cmu-guard-13-17 / 13_17 Boxing TRIMMED, frames 3176-3296, preview 3236) verified firsthand end to end: upstream animation dirs identical (normalized vs 2553-land and vs 2552) — the western-heart head moved 38b0dba3 -> 21e301c5 (4 docs-only PRs merged 11:18–11:22 UTC, none touching the 6 anim dirs), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with guard resolving to the correct clip, pendingReason null, all three GUARD previews eye-checked PASS with md5s reproduced exactly (settled b2-guard-1317-3236.png md5 `572dbcce` matches the baseline and the landed 2540 GUARD record). Event-55 clearance verified firsthand (this run's probes 2554 FULL-OK, boot unchanged); summary landed to home with md5 match. Vocab 83 vs 87 reconciled firsthand (two measures, both correct). Still owed after this run (do NOT run them): 2555–2567 (13 batches). Parent owns dispatch, oldest first, one step per run.

## Files produced this run

- /tmp/BATCH-2554-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2554_land_check_run.py + /tmp/wh_batch2554_land_check_run.log
- /tmp/wh_batch2554_land_loader_check.mts + /tmp/wh_batch2554_land_loader_check.log
- /tmp/wh_batch2554_land_loader_spotcheck.mts + /tmp/wh_batch2554_land_loader_spotcheck.log
- /tmp/wh_batch2554_vocab.mts + /tmp/wh_batch2554_vocab.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2554_land_fresh_upstream.json (9,146 B, md5 7d61a61126908849a68cb6c615d24425)
- ~/workspace/mochiichao-work/western-heart-anims/parent-bulk-2554.txt (5,500 B, md5 23350b3e)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2554-LAND-SUMMARY.md (landed copy)
