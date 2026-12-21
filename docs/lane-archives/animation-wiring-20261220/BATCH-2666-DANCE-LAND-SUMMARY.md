# BATCH 2666 — DANCE — LAND SUMMARY

- Batch: 2666 DANCE (settled rotation: 2662 DANCE -> 2663 GUARD -> 2664 WALK -> 2665 RUN -> 2666 DANCE).
- Run: LAND run. This file is the land record for batch 2666 DANCE.
- Run start: 2026-11-24 ~00:37 CST / ~06:37 UTC. Run end: 2026-11-24 ~00:40 CST / ~06:40 UTC.
- Verdict: **LAND PASS — batch 2666 DANCE landed.**
- Next batch: 2667 GUARD (settled rotation: ... 2664 WALK -> 2665 RUN -> 2666 DANCE -> 2667 GUARD; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2665 summary named 2666 DANCE as next, matching the settled rotation; this run lands DANCE. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: none this run. Home-disk writes were FULL-OK at every probe from the first gate probes (~06:38 UTC) through the end probes (~06:40 UTC). Boot at dispatch 1795499365 (reboot #82, 2026-11-24 05:49:25 UTC), unchanged throughout the run. No collapse event number is claimed by this run; the parent numbers events.
- Prior batch: 2665 RUN LANDED immediately before this dispatch — BATCH-2665-RUN-LAND-SUMMARY.md, verified firsthand by read-back in this run (12,206 B, md5 370799fe39239c31176e1a7c23679c17, mtime 2026-11-24 06:30 UTC; its §8 counts "2,530 after" match the counts taken at this run's start: 2,530 total, 119 LAND).
- Frame note (recorded, NOT resolved by this run): carried forward from the 2662/2665 summaries — the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2666 DANCE (… 2662 DANCE -> 2663 GUARD -> 2664 WALK -> 2665 RUN -> 2666 DANCE, named as next by the 2665 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2666* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~06:37 UTC) or at the re-check immediately before writing this file (~06:40 UTC). The only 2666-named files anywhere at either check were: old parent probe files (`~/parent-probe-2666a.txt`, Nov 22; hidden_files `parent-probe-2666.txt`, Nov 18; `parent-probe-2666b.txt`, Nov 22 — all from an unrelated probe series, NOT land files), the parent's own Pages curl output for this run (hidden_files `2666-pages-animw.txt`, 9,115 B, mtime 06:36 UTC — overwritten by this run's own curl in §7, same content), plus this run's own working files (fetch_upstream_2666_land.py, wh_batch2666_land_loader_check.mts/.log, animw-2666dance-land-gate-a.txt, animw-2666dance-land-gate-b.txt, animw-2666dance-land-gate-bulk.txt, /tmp/animw-2666dance-land-gate-d.txt, hidden_files wh_batch2666_land_fresh_upstream.json + 2666-pages-animw.txt).
- Result: CLEAR — first and only 2666 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2666dance-land-gate, firsthand)

- Gate probes (~06:38 UTC, boot 1795499365): home-root create + append (~/animw-2666dance-land-gate-a.txt): rc=0 / rc=0, tails verified ("animw-2666dance-land-gate-a create 06:38 UTC" / "animw-2666dance-land-gate-a append 06:38 UTC"); goal hidden_files create + append (animw-2666dance-land-gate-b.txt): rc=0 / rc=0, tails verified; /tmp create + append (animw-2666dance-land-gate-d.txt): rc=0 / rc=0, tails verified. No pre-existing animw-2666dance-land-gate-b.txt existed, so no parent file was clobbered (unlike the 2665 run, which used a b2 name).
- Bulk write: hidden_files/animw-2666dance-land-gate-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2665 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795499365. Boot at gate probes: btime 1795499365. Boot at end: btime 1795499365 — unchanged throughout the run. Disk 76% used / 37G free at start and end.
- Result: FULL-OK. No EDQUOT anywhere. Writes healthy on boot 1795499365.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~06:38 UTC)

- Fresh fetch script: fetch_upstream_2666_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2665_land.py (2665->2666, RUN->DANCE, baseline 2663->2665); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2666_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2665 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2665 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation, unchanged from 2665.
- Western-heart main head re-verified firsthand: a130bdf46024db09de7057777c755584cad6463a, date 2026-11-24T06:05:12Z, msg 'Merge pull request #1855 from mhvnsnt/muse/land-urban-reign-r3 / Land Urban Reign' — unchanged from the 2665 land; the candidate dirs are identical, so no candidate-dir change affects this batch.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2666_land_loader_check.mts (created this run by adapting wh_batch2665_land_loader_check.mts; header names 2666 DANCE).
- Run: `bun wh_batch2666_land_loader_check.mts > wh_batch2666_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2665 fresh log (wh_batch2665_land_loader_check.log): IDENTICAL (byte-for-byte, `diff` clean).
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null — dance present exactly once as the resolved loader action, CMU lambada loop, as expected.
- Spot-checks (same as the 2662/2665 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 128, actions human-player: 88 — unchanged from the 2665 log.

## 5. Manifest + staging

- wiring-manifest.json md5 5fea771be977af36996052af5091355d — UNCHANGED from the 2665 land (5fea771b), no manifest edit this run. (Note: the 2662 land recorded an older manifest md5 a0ae2efd / 127 clips; the manifest has since moved to 5fea771b / 128 clips, as recorded in the 2664/2665 lands.)
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the baseline), so no pull was needed and none was done.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 128, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 3, previews_rendered 209, clips_verified_fk_stick_render 2.
- Pending actions (3, unchanged from 2665): intro; attack-kick (from 143_24); A_TPose (bind pose, never wired).
- DANCE family in the manifest: 1 clip (cmu-dance-lambada, cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview, previews/b2-dance-lambada-36.png, CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit); note: "Dance loop: arms wide (one raised), stepping legs, hips in a dance step. 72-frame loop at 24 fps (frame time 0.0417), mid-frame 36. New action word 'dance' (social/NPC use, not combat)."). Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (58,629 B, verified firsthand — matches the manifest `bytes` field).

## 6. Eye-check — DANCE, 1 preview file viewed firsthand

- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Light-gray stick-figure mannequin mid-dance step, viewed firsthand in this run: one arm raised high above the head, the other arm extended out to the side, torso leaning, legs in a stepping split with one foot lifted off the ground — reads as a dance pose. md5 and size match the 2662 DANCE land exactly.
- Contrast check (firsthand, via the loader spot-checks in §4): the dance frame shows one arm raised high with a stepping split and crouch, clearly distinct from walk (upright mid-stride, relaxed arms), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), run (forward-leaning sprint, legs split wide, arms pumping), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2666" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2666 sprite-run record exists; absence inspected explicitly, not assumed. (The only "2666" hits in the lane home are old parent-probe series numbers quoted in BATCH-2337/2338 summaries and the 2665 summary naming 2666 DANCE as next — none is a sprite-run record.)
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.62s, md5 1eb970ce5a18bec7165f016df8238566. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2666-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it). This overwrote the parent's 06:36 UTC curl output of the same URL with identical content (same 9,115 B / md5 1eb970ce).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,530 before this land, 2,531 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 119 before this land, 120 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 120th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK throughout (home root + goal hidden_files + /tmp, creates rc=0 / appends rc=0, tails verified; 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk). Boot 1795499365 unchanged during the run. No EDQUOT anywhere.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2665 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head a130bdf4 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; fresh log identical to the 2665 fresh log.
- Manifest: md5 5fea771b unchanged; clips_wired 128, pending_actions 3; staging source cmu_55_02_lambada_loop.bvh (58,629 B).
- Eye-check: previews/b2-dance-lambada-36.png md5 8605a798, 337,824 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B, md5 1eb970ce (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2666" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 10. End probes (firsthand, ~06:40 UTC)

- Home-root append: ~/animw-2666dance-land-gate-a.txt — rc=0, tail verified.
- /tmp append: /tmp/animw-2666dance-land-gate-d.txt — rc=0, tail verified.
- Boot at end: btime 1795499365 — unchanged. Disk 76% used / 37G free at end.

## 11. Next step

- Next batch: 2667 GUARD (settled rotation: ... 2665 RUN -> 2666 DANCE -> 2667 GUARD). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
