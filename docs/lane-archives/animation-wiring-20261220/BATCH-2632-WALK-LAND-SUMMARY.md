# BATCH 2632 — WALK — LAND SUMMARY

- Batch: 2632 WALK (settled rotation: 2631 GUARD -> 2632 WALK -> 2633 RUN).
- Run: LAND run. This file is the land record for batch 2632 WALK.
- Run start: 2026-11-23 05:47 CST / 11:47 UTC. Run end: 2026-11-23 ~05:49 CST / ~11:49 UTC.
- Verdict: **LAND PASS — batch 2632 WALK landed.**
- Next batch: 2633 RUN (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~3 minutes before this run started — a DIFFERENT boot from the 2616 through 2631 runs (btime 1795425796, 03:23:16 CST), so a reboot occurred between the 2631 run (~04:47 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start. Boot btime 1795434231 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp 512M, 1% used at end. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2631 GUARD LANDED immediately before this dispatch — BATCH-2631-GUARD-LAND-SUMMARY.md, 11,403 B, md5 babda3de8ca928bcf07c4cb1bcd95063, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,495 before this land, 2,496 after (lane-home maxdepth-1 find; see §8 note on the count frame).
- WALK precedent: batch 2627 WALK landed 2026-11-23 04:27 CST; batch 2622 WALK landed 2026-11-23 03:58 CST; batch 2617 WALK landed 2026-11-23 03:30 CST; batch 2611 WALK landed 2026-11-22 22:09 CST; batch 2605 WALK landed 2026-11-22 17:27 CST — walk resolves identically in all of them (quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2632 WALK (… 2630 DANCE -> 2631 GUARD -> 2632 WALK, named as next by the 2631 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2632* or *2632* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~11:47 UTC) or at the re-check immediately before writing this file (~11:48 UTC, `ls BATCH-2632*` = No such file or directory). The only 2632-named files at the re-check are this run's own working files (fetch_upstream_2632_land.py, wh_batch2632_land_loader_check.mts/.log, worker-probe-2632walk-land-0545a.txt, /tmp/worker-probe-2632walk-land-0545b.txt, goal hidden_files wh_batch2632_land_fresh_upstream.json + animw-bulk-2632walk-land-0545.txt, /tmp/2632-pages-animw-0545.html), not a land attempt.
- No other 2632 land worker visibly in flight: no 2632 land file anywhere. One stray `find /home/hatch/workspace -name BATCH-2631* -o -name BATCH-2632*` process (PID 4221) was observed during the run — a search command, not a land worker.
- Result: CLEAR — first and only 2632 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2632walk-land-0545, firsthand, ~11:47 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2632walk-land-0545a.txt — rc=0 / rc=0, 130 B at gate time, md5 467071836a51bbeb94b6f9088603a987, tails verified ("animw-2632walk-land-0545a gate probe create" / "animw-2632walk-land-0545a gate probe append").
- /tmp create + append: /tmp/worker-probe-2632walk-land-0545b.txt — rc=0 / rc=0, 130 B at gate time, md5 d65885f2974bd9dfa1a11f466caf5457, tails verified ("animw-2632walk-land-0545b gate probe create" / "animw-2632walk-land-0545b gate probe append").
- Bulk write: hidden_files/animw-bulk-2632walk-land-0545.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2627/2631 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes and end probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~11:47 UTC)

- Fresh fetch script: fetch_upstream_2632_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2631_land.py by sed (2631->2632 / 2630->2631 / GUARD->WALK); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2631_land_fresh_upstream.json, OUT wh_batch2632_land_fresh_upstream.json, label "identical to 2631 baseline") — no sed bug this run, no stale 2630/GUARD refs (the 3 remaining "2631" strings in the script are the intended baseline references: docstring + print label + BASELINE path).
- Fresh upstream JSON saved to hidden_files/wh_batch2632_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2631 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2631 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: CHANGED vs the 2631 land run — 72fead4357bf256c390cc0a91e5dddd28a288578, 2026-11-23T11:03:41Z, "Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112" (was 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, PR #1848). The head moved, but no candidate-dir file changed (62/62 identical), so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2631 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2631 baseline that landed cleanly; the WALK source set is unchanged since the 2605/2611/2617/2622/2627 WALK lands.

## 4. Loader check (wh_batch2632_land_loader_check.mts, bun, firsthand, ~11:48 UTC)

- Adapted from wh_batch2626_land_loader_check.mts (header only — the check set is identical across slots) by sed (2631->2632 / GUARD->WALK), kept in the lane home. Log: wh_batch2632_land_loader_check.log.
- Exit code: 0. Clips: 127, actions human-player: 87. Log diff vs wh_batch2631_land_loader_check.log: IDENTICAL.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — walk present exactly once, same clip/frames/preview as the 2627 WALK precedent.
- Spot-check set all resolved as in the 2631 precedent: run (quat-run Sprint_Loop), idle (quat-idle Idle_Loop), sit (quat-sit Sitting_Idle_Loop), guard (cmu-guard-13-17 frames 3176-3296 TRIM, preview 3236), dance (cmu-dance-lambada frames 1-72), attack-punch (quat-attack-punch Punch_Jab), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2631: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK source is already staged from earlier batches (Quaternius glTF).
- Batch clip source on disk (size + md5 match the 2627 WALK precedent exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.

## 6. Eye-check — WALK preview viewed firsthand

The manifest registers 1 WALK clip with 1 preview file. Viewed firsthand in this session, PASS.

1. previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin, upright, mid-stride: one leg forward with foot lifted, other leg back, arms relaxed at sides with a slight bend — reads as a walk.
- Eye-check: 1/1 viewed firsthand, PASS. md5/size match the 2627 WALK precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): the walk frame shows an upright mid-stride with one foot lifted, clearly distinct from idle (standing upright, feet planted), run (forward-leaning sprint stride, legs split wide), guard (fists raised at face/chest), sit (hips low, knees bent ~90°), dance (raised arm / stepping split / crouched dip), and attack-punch (one arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2632" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2632 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 1.02s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2632-pages-animw-0545.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,496 (was 2,495 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 85 (was 84 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795434231 — a new boot vs the 2616–2631 runs' 1795425796; reboot occurred between runs, not during this run). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2631 baseline (byte-identical, md5-confirmed 624099ff); western-heart head moved to 72fead43 (PR #1849) with no candidate-dir change; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; log identical to 2631.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source matches 2627 sizes/md5s.
- Eye-check: 1/1 viewed firsthand, PASS, md5/size match the 2627 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,495 before this land — matching the 2631 summary's "2,495 after" — and is 2,496 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2632walk-land-0545, ~11:48 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 68c9bbdd46fdb057a451387dc9302d54, /tmp 3237e28b63c97de6c264e6ff4aa6bd39; both files 194 B after append).
- Boot btime at end: 1795434231 — unchanged. Disk at end: 76% used / 37G free (/home/hatch), /tmp 512M, 1% used.
- This land file: BATCH-2632-WALK-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2627 precedent).

## 11. Next batch

- Next: 2633 RUN (rotation 2631 GUARD -> 2632 WALK -> 2633 RUN).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head moved to PR #1849 with no candidate-dir change.
