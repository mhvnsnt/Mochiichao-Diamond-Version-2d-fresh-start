# BATCH 2633 — RUN — LAND SUMMARY

- Batch: 2633 RUN (settled rotation: 2632 WALK -> 2633 RUN -> 2634 DANCE).
- Run: LAND run. This file is the land record for batch 2633 RUN.
- Run start: 2026-11-23 05:53 CST / 11:53 UTC. Run end: 2026-11-23 ~05:57 CST / ~11:57 UTC.
- Verdict: **LAND PASS — batch 2633 RUN landed.**
- Next batch: 2634 DANCE (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~10 minutes before this run started — the SAME boot as the 2632 run (btime 1795434231), so no reboot occurred between the 2632 run (~05:47 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start. Boot btime 1795434231 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp 512M, 1% used at end. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2632 WALK LANDED immediately before this dispatch — BATCH-2632-WALK-LAND-SUMMARY.md, 12,731 B, md5 22f6b23b937566a6a718768ae6fc1077, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,496 before this land, 2,497 after (lane-home maxdepth-1 find; see §8 note on the count frame).
- RUN precedent: batch 2628 RUN landed 2026-11-23 04:30 CST; batch 2623 RUN landed 2026-11-23 04:07 CST; batch 2618 RUN landed 2026-11-23 03:43 CST; batch 2612 RUN landed 2026-11-22 22:19 CST; batch 2606 RUN landed 2026-11-22 17:37 CST — run resolves identically in all of them (quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2633 RUN (… 2631 GUARD -> 2632 WALK -> 2633 RUN, named as next by the 2632 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2633* or *2633* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~11:53 UTC) or at the re-check immediately before writing this file (~11:56 UTC, `ls BATCH-2633*` = No such file or directory). The only 2633-named files at the re-check are this run's own working files (fetch_upstream_2633_land.py, wh_batch2633_land_loader_check.mts/.log, worker-probe-2633run-land-0550a.txt, /tmp/worker-probe-2633run-land-0550b.txt, goal hidden_files wh_batch2633_land_fresh_upstream.json + animw-bulk-2633run-land-0550.txt, /tmp/2633-pages-animw-0550.html), not a land attempt. No parallel-parent 2633 worker probe files were found anywhere (the dispatch warned a parallel parent was probing at 11:49-11:50 UTC; no worker-probe-2633run-land-* files from any other session exist — only this run's own 0550 series).
- No other 2633 land worker visibly in flight: no 2633 land file anywhere.
- Result: CLEAR — first and only 2633 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2633run-land-0550, firsthand, ~11:55 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2633run-land-0550a.txt — rc=0 / rc=0, 86 B at gate time, md5 67c26815936d8d969a9b848589e6c998, tails verified ("animw-2633run-land-0550a gate probe create" / "animw-2633run-land-0550a gate probe append").
- /tmp create + append: /tmp/worker-probe-2633run-land-0550b.txt — rc=0 / rc=0, 86 B at gate time, md5 310df5f108e8cda2251267cc3bfa438e, tails verified ("animw-2633run-land-0550b gate probe create" / "animw-2633run-land-0550b gate probe append").
- Bulk write: hidden_files/animw-bulk-2633run-land-0550.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2628/2631/2632 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes and end probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~11:55 UTC)

- Fresh fetch script: fetch_upstream_2633_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2632_land.py by sed (2632->2633 / 2631->2632 / WALK->RUN); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2632_land_fresh_upstream.json, OUT wh_batch2633_land_fresh_upstream.json, label "identical to 2632 baseline") — no sed bug this run, no stale 2631/WALK refs (the 3 remaining "2632" strings in the script are the intended baseline references: docstring + print label + BASELINE path).
- Fresh upstream JSON saved to hidden_files/wh_batch2633_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2632 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2632 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2632 land run — 72fead4357bf256c390cc0a91e5dddd28a288578, 2026-11-23T11:03:41Z, "Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2632 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2632 baseline that landed cleanly; the RUN source set is unchanged since the 2606/2612/2618/2623/2628 RUN lands.

## 4. Loader check (wh_batch2633_land_loader_check.mts, bun, firsthand, ~11:56 UTC)

- Adapted from wh_batch2632_land_loader_check.mts (header only — the check set is identical across slots) by sed (2632->2633 / WALK->RUN), kept in the lane home. Log: wh_batch2633_land_loader_check.log.
- Exit code: 0. Clips: 127, actions human-player: 87. Log diff vs wh_batch2632_land_loader_check.log: IDENTICAL.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — run present exactly once, same clip/frames/preview as the 2628 RUN precedent.
- Spot-check set all resolved as in the 2632 precedent: walk (quat-walk Walk_Loop frames 0-32), idle (quat-idle Idle_Loop frames 0-60), sit (quat-sit Sitting_Idle_Loop frames 0-40), guard (cmu-guard-13-17 frames 3176-3296 TRIM, preview 3236), dance (cmu-dance-lambada frames 1-72), attack-punch (quat-attack-punch Punch_Jab frames 0-20), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2632: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the RUN source is already staged from earlier batches (Quaternius glTF).
- Batch clip source on disk (size + md5 match the 2628 RUN precedent exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.

## 6. Eye-check — RUN preview viewed firsthand

The manifest registers 1 RUN clip with 1 preview file. Viewed firsthand in this session, PASS.

1. previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin forward-leaning sprint stride — torso pitched forward, one leg driving forward with knee up, the other trailing back, arms pumping in opposition. Reads as a run, distinct from the walk stride.
- Eye-check: 1/1 viewed firsthand, PASS. md5/size match the 2623 RUN precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): the run frame shows a forward-leaning sprint stride with legs split wide and arms pumping, clearly distinct from walk (upright mid-stride, one foot lifted), idle (standing upright, feet planted), guard (fists raised at face/chest), sit (hips low, knees bent ~90°), dance (raised arm / stepping split / crouched dip), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2633" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2633 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.52s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2633-pages-animw-0550.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,497 (was 2,496 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 86 (was 85 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795434231 — same boot as the 2632 run; no reboot between runs or during this run). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2632 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 72fead43 (PR #1849) unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; log identical to 2632.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source matches 2628 sizes/md5s.
- Eye-check: 1/1 viewed firsthand, PASS, md5/size match the 2623 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,496 before this land — matching the 2632 summary's "2,496 after" — and is 2,497 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2633run-land-0550, ~11:56 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files c66258a2bba4d4096a6d6f6fceb1104e, /tmp 2d2acc1bf71d308fb590b44c64c4b45b; both files 126 B after append).
- Boot btime at end: 1795434231 — unchanged. Disk at end: 76% used / 37G free (/home/hatch), /tmp 512M, 1% used.
- This land file: BATCH-2633-RUN-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2632 precedent).

## 11. Next batch

- Next: 2634 DANCE (rotation 2632 WALK -> 2633 RUN -> 2634 DANCE).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head unchanged at PR #1849 with no candidate-dir change.
