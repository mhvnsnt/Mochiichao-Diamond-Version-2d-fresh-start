# BATCH 2603 — GUARD — LAND SUMMARY

- Batch: 2603 GUARD (settled rotation: 2602 DANCE -> 2603 GUARD -> 2604 SIT).
- Run: LAND run. This file is the land record for batch 2603 GUARD.
- Run start: 2026-11-22 17:07 CST / 23:07 UTC. Run end: 2026-11-22 ~17:09 CST / ~23:09 UTC.
- Verdict: **LAND PASS — batch 2603 GUARD landed.**
- Next batch: 2604 SIT (settled rotation).
- Collapse context: post-reboot run. The VM rebooted at btime 1795388629 (2026-11-22 23:03:49 UTC / 17:03:49 CST), ~4 minutes before this run started — a NEW reboot since the 2602 run (whose boot was btime 1795381262, 15:01 CST). Boot btime 1795388629 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 17:03 CST reboot (confirmed: /tmp/2602-pages.html from the 2602 run no longer exists); this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2602 DANCE LANDED immediately before this dispatch — BATCH-2602-DANCE-LAND-SUMMARY.md, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,466 before this land, 2,467 after.
- GUARD precedent: batch 2597 GUARD landed 2026-11-22 — BATCH-2597-GUARD-LAND-SUMMARY.md, whose 5 eye-check md5s/sizes are the cross-check values used in §5 (all match exactly, 0 changes).

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2603-GUARD-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~23:07 UTC) or at the re-check immediately before writing this file (~23:09 UTC, 0 matches).
- No other 2603 land worker running: the only 2603-named files before this land were this run's own probe files and scripts. The 2602 land worker is done.
- Result: CLEAR — first and only 2603 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2603guard-land-1707, firsthand, ~23:07–23:09 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2603guard-land-1707a.txt — rc=0 / rc=0, md5 96ab71e3c6d6e39ea38cb6a46708063a at create+append, md5 890549e16be5d453e53286a59fbc5bc7 after the end append; tails verified ("[WORKER PROBE animw-2603guard-land-1707a] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2603guard-land-1707b.txt — rc=0 / rc=0, md5 76bae74caf5b19ce304cd3dff1627aa9 at create+append, md5 6c64d371ca827f7bbf35c2b705a24d04 after the end append; tails verified ("[WORKER PROBE animw-2603guard-land-1707b] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2603guard-land-1707.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2589/2595/2596/2599/2600/2601/2602 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795388629. Boot at gate probes and end probes: btime 1795388629 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~23:08 UTC)

- Fresh fetch script: fetch_upstream_2603_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2602_land.py by sed (2602->2603 / DANCE->GUARD / baseline 2601->2602); BASELINE and OUT paths verified by grep after adapting — one sed miss noted plainly below, with no effect on the result (see the note).
- Fresh upstream JSON saved to hidden_files/wh_batch2603_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2602 land baseline (md5 624099ff), confirmed by `cmp` against wh_batch2602_land_fresh_upstream.json. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Sed-miss note (no effect): the adapted script's BASELINE path still points at wh_batch2601_land_fresh_upstream.json (the sed pattern matched the docstring text, not the path). The script's entry-level diff therefore ran against the 2601 baseline — but the 2601 and 2602 baseline files are byte-identical (both md5 624099ff, per the 2602 summary), and the fresh file was additionally confirmed byte-identical to the 2602 baseline by `cmp`, so the "0 changed entries" conclusion holds for the 2602 baseline as well.
- Western-heart main head: CHANGED vs the 2602 land run — now fd055e8b0e74fd75c0b5ad6a8e264cc4c76f4ba1, 2026-11-22T22:43:46Z, "Merge pull request #1846 from mhvnsnt/canon-sync-20261122-2214z" (was 4011ca62219a2ddf3f68b991fb0594e011a351f6, PR #1845, at 2602 ~21:28 UTC). The head moved OUTSIDE the candidate dirs — 0 candidate-dir entries changed, so no new pullable content; no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2602 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2602 baseline that landed cleanly; the GUARD source set is unchanged since the 2597 GUARD land.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2603_land_loader_check.mts (adapted from the 2602 script by sed on the header comment only — "Batch 2603 GUARD land run"; the check list is the settled set, run already present exactly once, no blanket s/dance/guard/g applied, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2603_land_loader_check.log, bun exit 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2602 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- GUARD family in the manifest: 3 clips, all staged, all with previews on disk:
  - cmu-guard-13-17 — CMU 13_17 BVH boxing trim, 3,675,245 B, staged at staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B on disk), frames 3176-3296 TRIM (preview 3236), verified-direct-preview.
  - quat-guard-enter — Quaternius Punch_Enter (glTF), 2,459,987 B library file (2,459,987 B on disk), frames 0-20, verified-direct-preview.
  - ual2-guard-sword — UAL2 Sword_Block (GLB), 7,914,300 B, staged at staging-ual2/public/motion/ual/UAL2_Standard.glb (7,914,300 B on disk), frames 0-29, verified-direct-preview.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches.

## 6. Eye-check — GUARD family, 3 clips / 5 verification previews viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 5 md5s/sizes match the 2597 cross-check values exactly (0 changes):
1. previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
2. previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
3. previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
4. previews/guard.png — md5 ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure, same render style as frame 3236: arms raised and held up in front of the torso in a guard frame, legs in a staggered stance, torso leaning forward. A guard read from the same 13_17 source take, a different frame from the 3236 hold (arms more extended forward/down).
5. previews/b2-intro-1317-100.png — md5 40452b43d7d3985524993c4eed2802da, 345,674 B — PASS. Grey FK stick figure, frame 100 of the same 13_17 take: both arms raised up in front of the face, legs in a narrow staggered stance — an early-take guard/stance frame. Honest note: the arms sit higher and straighter than in the 3236 hold, so it reads as an opening stance rather than the settled hold — the 3236 trim remains the held guard.
- Eye-check: 5/5 PASS. No new render was needed: all verification frames are the staged previews, re-read firsthand this run.
- Contrast check (firsthand, via the loader spot-checks in §4): the guard frames show fists raised / arms held up in a staggered stance, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°, seated), dance (raised arm / stepping split), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2603 GUARD (… 2600 RUN -> 2601 ATTACK-PUNCH -> 2602 DANCE -> 2603 GUARD, named as next by the 2602 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2603" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2603 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 9. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged (1795388629). No new collapse during this run. New reboot since 2602 (~23:03 UTC) noted; /tmp wipe confirmed.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2602 baseline (byte-identical, cmp-confirmed); western-heart head moved (4011ca62 -> fd055e8b, PR #1846) outside the candidate dirs — 0 candidate entries changed; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; all 10 spot-checks match 2602.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match manifest sizes.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2597 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2603guard-land-1707, ~23:09 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795388629 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2603-GUARD-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,466 -> 2,467.

## 11. Next batch

- Next batch: 2604 SIT (settled rotation: 2603 GUARD -> 2604 SIT -> 2605 WALK). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2603_land.py (new, adapted from fetch_upstream_2602_land.py; BASELINE-path sed miss noted in §3, no effect on result)
- wh_batch2603_land_loader_check.mts (new, adapted from 2602 script; header-only diff)
- wh_batch2603_land_loader_check.log (new, bun exit 0)
- BATCH-2603-GUARD-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2603_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2603guard-land-1707.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2603guard-land-1707a.txt, /tmp/worker-probe-2603guard-land-1707b.txt
- /tmp/2603-pages.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
