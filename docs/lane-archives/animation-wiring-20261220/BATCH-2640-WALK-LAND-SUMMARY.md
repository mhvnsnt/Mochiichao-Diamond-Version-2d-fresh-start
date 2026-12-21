# BATCH 2640 — WALK — LAND SUMMARY

- Batch: 2640 WALK (settled rotation: 2639 GUARD -> 2640 WALK).
- Run: LAND run. This file is the land record for batch 2640 WALK.
- Run start: 2026-11-23 07:57 CST / 13:57 UTC. Run end: 2026-11-23 ~08:00 CST / ~14:00 UTC.
- Verdict: **LAND PASS — batch 2640 WALK landed.**
- Next batch: 2641 RUN (settled rotation: 2639 GUARD -> 2640 WALK -> 2641 RUN; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Collapse context: post-reboot run on the same boot as the 2639 run. The VM booted at btime 1795441480 (2026-11-23 07:44:40 CST / 13:44:40 UTC) — UNCHANGED at start, gate, and end of this run (uptime ~12 min at run start, ~15 min at end). No new reboot during this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. No event number claimed, no reboot count claimed.
- Prior batch: 2639 GUARD LANDED immediately before this dispatch — BATCH-2639-GUARD-LAND-SUMMARY.md, 15,486 B, md5 c988f13e4d650679446c31863f5fc674, verified firsthand by read-back this run (stat + md5sum + head/tail).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2640 WALK (… 2637 RUN -> 2638 DANCE -> 2639 GUARD -> 2640 WALK, named as next by the 2639 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2640* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~13:57 UTC) or at the re-check immediately before writing this file (~13:59 UTC). The only 2640-named files anywhere are the parent session's gate probes (~/parent-probe-2640a.txt in home root; hidden_files/parent-bulk-2640.txt + parent-probe-2640b.txt) and this run's own working files (fetch_upstream_2640_land.py, wh_batch2640_land_loader_check.mts/.log, worker-probe-2640walk-land-0750a.txt, /tmp/worker-probe-2640walk-land-0750b.txt, goal hidden_files wh_batch2640_land_fresh_upstream.json + animw-bulk-2640walk-land-0750.txt, /tmp/2640-pages-animw-0750.html) — not a land attempt.
- Result: CLEAR — first and only 2640 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2640walk-land-0750, firsthand, ~13:58 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2640walk-land-0750a.txt — rc=0 / rc=0, 88 B, md5 1999d2cffb934f970983008c71357b37 at gate time, tails verified ("animw-2640walk-land-0750a gate probe create" / "animw-2640walk-land-0750a gate probe append").
- /tmp create + append: /tmp/worker-probe-2640walk-land-0750b.txt — rc=0 / rc=0, 88 B, md5 20b02cdad7b315a050b52360ff7cf448 at gate time, tails verified ("animw-2640walk-land-0750b gate probe create" / "animw-2640walk-land-0750b gate probe append").
- Bulk write: hidden_files/animw-bulk-2640walk-land-0750.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2639 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795441480. Boot at gate probes: btime 1795441480 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding on the current boot.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~13:58 UTC)

- Fresh fetch script: fetch_upstream_2640_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2639_land.py; one stale ref caught and fixed firsthand before the authoritative run: the first sed pass left BASELINE pointing at wh_batch2638_land_fresh_upstream.json (the filename did not match the '2638 land baseline' docstring pattern). Fixed BASELINE to wh_batch2639_land_fresh_upstream.json and re-ran; the corrected run is the evidence below. (The first, stale-baseline run also returned md5 624099ff / 0 changed — expected, since the 2638 and 2639 baselines are byte-identical — but it is NOT the comparison of record.)
- Fresh upstream JSON saved to hidden_files/wh_batch2640_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2639 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2639 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: 72fead4357bf256c390cc0a91e5dddd28a288578, date 2026-11-23T11:03:41Z, msg 'Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112' — matches the dispatch expectation.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2640_land_loader_check.mts (created this run by adapting wh_batch2639_land_loader_check.mts; header names 2640 WALK).
- Run: `bun wh_batch2640_land_loader_check.mts > wh_batch2640_land_loader_check_0750.log 2>&1`, rc=0.
- Log diff vs the 2639 fresh log (wh_batch2639_land_loader_check_0747.log): IDENTICAL (byte-for-byte, `diff` clean). Also identical to wh_batch2639_land_loader_check_0750.log, a 2639 loader log that appeared in the lane home from another session — corroboration only, not adopted as evidence.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null — walk present exactly once, same clip/frames/preview as the settled spot-check set.
- Spot-checks (same as the 2638/2639 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2639 baseline), so no pull was needed and none was done.
- WALK family in the manifest: 1 clip (quat-walk). Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 (same file/size/md5 as the 2639 GUARD precedent records for the quaternius library).

## 6. Eye-check — WALK, 1 preview file viewed firsthand

- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin, upright, mid-stride: one leg forward, one leg back, arms swinging at the sides — reads as a walk.
- Contrast check (firsthand, via the loader spot-checks in §4): the walk frame shows an upright mid-stride with arms at the sides, clearly distinct from idle (standing upright, feet planted), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (fists raised at face/chest), dance (raised arm / stepping split / crouched dip), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2640" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2640 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.42s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2640-pages-animw-0750.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,503 before this land (matching the 2639 summary's "2,503 after"), 2,504 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 92 before this land, 93 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 93rd LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795441480 unchanged during this run (same boot as 2639; no reboot during this run). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2639 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 72fead43 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; fresh log identical to the 2639 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source matches the 2639 precedent size/md5.
- Eye-check: 1/1 viewed firsthand, PASS, walk preview md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,503 before this land — matching the 2639 summary's "2,503 after" — and is 2,504 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2640walk-land-0750, ~14:00 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files c6d20c58a32ebdb54973f72240aac6e1, /tmp bbc3932cb2e28b22d9550fefb0ef84de; both files 131 B after append).
- Boot btime at end: 1795441480 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2640-WALK-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2635/2639 precedent).

## 11. Next batch

- Next: 2641 RUN (rotation 2639 GUARD -> 2640 WALK -> 2641 RUN).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head unchanged at PR #1849 with no candidate-dir change; the parent session's 2640 probe files remain on disk (~/parent-probe-2640a.txt, hidden_files/parent-bulk-2640.txt + parent-probe-2640b.txt) — harmless, no cleanup attempted.
