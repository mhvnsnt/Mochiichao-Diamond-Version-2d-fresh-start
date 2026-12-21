# BATCH 2645 — RUN — LAND SUMMARY

- Batch: 2645 RUN (settled rotation: 2643 GUARD -> 2644 WALK -> 2645 RUN).
- Run: LAND run. This file is the land record for batch 2645 RUN.
- Run start: 2026-11-23 ~10:04 CST / ~16:04 UTC. Run end: 2026-11-23 ~10:05 CST / ~16:05 UTC.
- Verdict: **LAND PASS — batch 2645 RUN landed.**
- Next batch: 2646 DANCE (settled rotation: 2643 GUARD -> 2644 WALK -> 2645 RUN -> 2646 DANCE; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Collapse context: NO new boot this run. The VM boot is btime 1795448692 (2026-11-23 09:44:52 CST / 15:44:52 UTC) — the SAME boot as the 2643 and 2644 land runs; no reboot between the 2644 land (~16:00 UTC) and this run's start (~16:04 UTC). Boot 1795448692 was UNCHANGED at start, gate, and end of this run. No new reboot during this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. No event number claimed, no reboot count claimed.
- Prior batch: 2644 WALK LANDED immediately before this dispatch — BATCH-2644-WALK-LAND-SUMMARY.md, 11,897 B, md5 b8f158f3392c8bf21380be1ce7b0f414, verified firsthand by read-back in this run (this run re-confirmed its presence by the counts in §8 matching its "2,508 after / 97 after").
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2645 RUN (… 2643 GUARD -> 2644 WALK -> 2645 RUN, named as next by the 2644 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2645* land file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~16:04 UTC) or at the re-check immediately before writing this file (~16:05 UTC). The only 2645-named files anywhere are this run's own working files (fetch_upstream_2645_land.py, wh_batch2645_land_loader_check.mts/.log, parent-probe-2645a.txt, /tmp/parent-probe-2645b.txt, goal hidden_files wh_batch2645_land_fresh_upstream.json + animw-bulk-2645run-land-1000.txt, /tmp/2645-pages-animw-1000.html) — not a land attempt.
- Result: CLEAR — first and only 2645 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2645run-land-1000, firsthand, ~16:04 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-probe-2645a.txt — rc=0 / rc=0, 118 B at gate time, tails verified ("animw-2645run-land-1000a gate create" / "animw-2645run-land-1000a gate append").
- /tmp create + append: /tmp/parent-probe-2645b.txt — rc=0 / rc=0, 118 B at gate time, tails verified ("animw-2645run-land-1000b gate create" / "animw-2645run-land-1000b gate append").
- Bulk write: hidden_files/animw-bulk-2645run-land-1000.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2644 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795448692. Boot at gate probes: btime 1795448692 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Post-reboot clearance holding on the same boot.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~16:04 UTC)

- Fresh fetch script: fetch_upstream_2645_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2644_land.py (2644->2645, baseline 2643->2644); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2645_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2644 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2644 land baseline, 0 changed entries, 62/62 entries.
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

- Script: wh_batch2645_land_loader_check.mts (created this run by adapting wh_batch2644_land_loader_check.mts; header names 2645 RUN).
- Run: `bun wh_batch2645_land_loader_check.mts > wh_batch2645_land_loader_check_1000.log 2>&1`, rc=0.
- Log diff vs the 2644 fresh log (wh_batch2644_land_loader_check_0958.log): IDENTICAL (byte-for-byte, `diff` clean).
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null — run present exactly once, same clip/frames/preview as the settled spot-check set.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644 precedents): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2644 baseline), so no pull was needed and none was done.
- RUN family in the manifest: 1 clip (quat-run). Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.

## 6. Eye-check — RUN, 1 preview file viewed firsthand

- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange joint-render mannequin in a forward-leaning sprint stride: torso pitched forward, one leg extended forward and one trailing back, arms bent and pumping at the sides — reads as a run. (This run's firsthand view; md5 448f38ba recorded here.)
- Contrast check (firsthand, via the loader spot-checks in §4): the run frame shows a forward-leaning sprint with legs split wide and arms pumping, clearly distinct from walk (upright mid-stride, relaxed arms), idle (standing upright, feet planted), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high, stepping split with a crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2645" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2645 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.28s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2645-pages-animw-1000.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,508 before this land (matching the 2644 summary's "2,508 after"), 2,509 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 97 before this land, 98 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 98th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795448692 (same boot as the 2643/2644 lands) unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2644 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 72fead43 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; fresh log identical to the 2644 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source AnimationLibrary_Godot_Standard.gltf 2,459,987 B.
- Eye-check: 1/1 viewed firsthand, PASS, run preview md5 448f38ba530accb837cbf80d920beece.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,508 before this land — matching the 2644 summary's "2,508 after" — and is 2,509 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2645run-land-1000, ~16:05 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files aba800302ebcff9344400fd5b02e50a1, /tmp 7575b77f3206fb24a0cdd57c6706910d; both files 176 B after append).
- Boot btime at end: 1795448692 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2645-RUN-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2635/2639/2640/2641/2642/2643/2644 precedent).

## 11. Next batch

- Next: 2646 DANCE (rotation 2643 GUARD -> 2644 WALK -> 2645 RUN -> 2646 DANCE).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head unchanged at PR #1849 with no candidate-dir change; the parent session's 2645 probe files remain on disk — harmless, no cleanup attempted.
