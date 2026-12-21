# BATCH 2635 — GUARD — LAND SUMMARY

- Batch: 2635 GUARD (settled rotation: 2632 WALK -> 2633 RUN -> 2634 DANCE -> 2635 GUARD).
- Run: LAND run. This file is the land record for batch 2635 GUARD.
- Run start: 2026-11-23 06:02 CST / 12:02 UTC. Run end: 2026-11-23 ~06:04 CST / ~12:04 UTC.
- Verdict: **LAND PASS — batch 2635 GUARD landed.**
- Next batch: 2636 WALK (settled rotation: 2635 GUARD -> 2636 WALK).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~19 minutes before this run started — the SAME boot as the 2632, 2633, and 2634 runs (btime 1795434231), so no reboot occurred between the 2634 run (~05:58 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start. Boot btime 1795434231 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2634 DANCE LANDED immediately before this dispatch — BATCH-2634-DANCE-LAND-SUMMARY.md, 14,173 B, md5 34633e49c765445a74443a9f07122a21, verified firsthand by read-back this run. Precedent 2631 GUARD: BATCH-2631-GUARD-LAND-SUMMARY.md, 11,403 B, md5 babda3de8ca928bcf07c4cb1bcd95063, read firsthand this session.
- GUARD precedent: batch 2631 GUARD landed 2026-11-23 ~04:45 CST; batch 2626 GUARD landed earlier the same day — guard resolves identically in all of them (cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM, preview 3236 | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2635 GUARD (… 2632 WALK -> 2633 RUN -> 2634 DANCE -> 2635 GUARD, named as next by the 2634 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2635* or *2635* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~12:02 UTC) or at the re-check immediately before writing this file (~12:04 UTC, `ls BATCH-2635*` = No such file or directory). The only 2635-named files at the re-check are this run's own working files (fetch_upstream_2635_land.py, wh_batch2635_land_loader_check.mts/.log, worker-probe-2635guard-land-0555a.txt, /tmp/worker-probe-2635guard-land-0555b.txt, goal hidden_files wh_batch2635_land_fresh_upstream.json + animw-bulk-2635guard-land-0555.txt, /tmp/2635-pages-animw-0555.html), not a land attempt. No parallel-parent 2635 worker probe files were found anywhere.
- No other 2635 land worker visibly in flight: no 2635 land file anywhere.
- Result: CLEAR — first and only 2635 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2635guard-land-0555, firsthand, ~12:02 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2635guard-land-0555a.txt — rc=0 / rc=0, md5 947ba1654421c9655694049d435ba3bc at gate time, tails verified ("animw-2635guard-land-0555a gate probe create" / "animw-2635guard-land-0555a gate probe append").
- /tmp create + append: /tmp/worker-probe-2635guard-land-0555b.txt — rc=0 / rc=0, md5 0f4080442ca947365005dc191fe3b0dc at gate time, tails verified ("animw-2635guard-land-0555b gate probe create" / "animw-2635guard-land-0555b gate probe append").
- Bulk write: hidden_files/animw-bulk-2635guard-land-0555.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631/2632/2633/2634 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes and end probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~12:03 UTC)

- Fresh fetch script: fetch_upstream_2635_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2634_land.py by sed (2634->2635 / 2633->2634 / DANCE->GUARD); BASELINE / OUT paths grep-verified after adapting (BASELINE wh_batch2634_land_fresh_upstream.json, OUT wh_batch2635_land_fresh_upstream.json, label "identical to 2634 baseline") — no sed bug this run, no stale 2633/DANCE refs (the 3 remaining "2634" strings in the script are the intended baseline references: docstring + print label + BASELINE path).
- Fresh upstream JSON saved to hidden_files/wh_batch2635_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2634 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2634 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2634 land run — 72fead4357bf256c390cc0a91e5dddd28a288578, 2026-11-23T11:03:41Z, "Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2634 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2634 baseline that landed cleanly; the GUARD source set is unchanged since the 2626/2631 GUARD lands.

## 4. Loader check (wh_batch2635_land_loader_check.mts, bun, firsthand, ~12:03 UTC)

- Adapted from wh_batch2634_land_loader_check.mts (header only — the check set is identical across slots) by sed (2634->2635 / 2633->2634 / DANCE->GUARD), kept in the lane home. Log: wh_batch2635_land_loader_check.log.
- Exit code: 0. Clips: 127, actions human-player: 87. Log diff vs wh_batch2634_land_loader_check.log: IDENTICAL.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh | pendingReason: null — guard present exactly once, same clip/frames/preview as the 2631 GUARD precedent.
- Spot-check set all resolved as in the 2634 precedent: run (quat-run Sprint_Loop frames 0-16), walk (quat-walk Walk_Loop frames 0-32), idle (quat-idle Idle_Loop frames 0-60), sit (quat-sit Sitting_Idle_Loop frames 0-40), dance (cmu-dance-lambada frames 1-72, preview 36), attack-punch (quat-attack-punch Punch_Jab frames 0-20), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2634: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- GUARD family in the manifest: 3 clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches (CMU 13_17 BVH + Quaternius glTF + UAL2 GLB).
- Batch clip sources on disk (sizes + md5s match the 2631 GUARD precedent exactly):
  - staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.

## 6. Eye-check — GUARD family, 3 preview files viewed firsthand

The manifest registers 3 GUARD-family clips with 3 preview files. All 3 previews viewed firsthand in this session, all PASS.

1. previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure, staggered stance, both arms raised with fists up in front of face/chest, torso upright — reads as a held guard (frame 3236 of the 3176-3296 trim).
2. previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised at face, stepping forward — reads as a guard entry, distinct from the held guard above.
3. previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin, knees bent, one arm forward-down, other arm back — sword block stance (prop absent; guard arm pose only), per the manifest note.
- Eye-check: 3/3 viewed firsthand, all PASS. All 3 md5s/sizes match the 2631 GUARD precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): every guard frame shows fists raised at face/chest or a block stance, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), dance (raised arm / stepping split / crouched dip), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2635" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2635 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.61s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2635-pages-animw-0555.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,499 (was 2,498 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 88 (was 87 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795434231 — same boot as the 2632/2633/2634 runs; no reboot between runs or during this run). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2634 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 72fead43 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; log identical to 2634.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2631 sizes/md5s.
- Eye-check: 3/3 viewed firsthand, all PASS, md5s/sizes match the 2631 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,498 before this land — matching the 2634 summary's "2,498 after" — and is 2,499 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2635guard-land-0555, ~12:04 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 0f3320e3180b2b451412a1bd2c1460a4, /tmp 0fc2758c46759b5778a8ba11d37e13ee; both files 134 B after append).
- Boot btime at end: 1795434231 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2635-GUARD-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2634 precedent).

## 11. Next batch

- Next: 2636 WALK (rotation 2632 WALK -> 2633 RUN -> 2634 DANCE -> 2635 GUARD -> 2636 WALK).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head unchanged at PR #1849 with no candidate-dir change.
