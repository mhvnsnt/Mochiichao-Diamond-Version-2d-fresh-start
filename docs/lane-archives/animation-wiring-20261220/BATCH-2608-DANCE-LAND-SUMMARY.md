# BATCH 2608 — DANCE — LAND SUMMARY

- Batch: 2608 DANCE (settled rotation: 2607 ATTACK-PUNCH -> 2608 DANCE -> 2609 GUARD).
- Run: LAND run. This file is the land record for batch 2608 DANCE.
- Run start: 2026-11-22 19:17 CST / 2026-11-23 01:17 UTC. Run end: 2026-11-22 ~19:19 CST / ~01:19 UTC.
- Verdict: **LAND PASS — batch 2608 DANCE landed.**
- Next batch: 2609 GUARD (settled rotation).
- Collapse context: post-reboot run. The VM rebooted at btime 1795395925 (2026-11-22 19:05:25 CST / 2026-11-23 01:05:25 UTC), ~12 minutes before this run started — the SAME boot as the 2607 run (no new reboot since). Boot btime 1795395925 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 19:05 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed.
- Prior batch: 2607 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2607-ATTACK-PUNCH-LAND-SUMMARY.md, md5 4f63ae303a30f1d8adcd90a1c9c461da, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,471 before this land, 2,472 after.
- DANCE precedent: batch 2602 DANCE landed 2026-11-22 15:28 CST — BATCH-2602-DANCE-LAND-SUMMARY.md; batch 2596 DANCE landed 2026-11-22 19:22 UTC — BATCH-2596-DANCE-LAND-SUMMARY.md, whose 3 eye-check md5s/sizes are the cross-check values used in §6 (all match exactly, 0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2608 DANCE (… 2605 WALK -> 2606 RUN -> 2607 ATTACK-PUNCH -> 2608 DANCE, named as next by the 2607 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2608-DANCE-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~01:17 UTC) or at the re-check immediately before writing this file (~01:19 UTC, 0 matches printed). The only 2608-named file found at the guard check was the parent's hidden_files/parent-bulk-2608.txt — a parent probe file, not a 2608 land summary, no conflict.
- No other 2608 land worker running: no 2608 land worker exists for this batch; the 2607 land worker is done. The only 2608-named files before this land were this run's own probe files and scripts.
- Result: CLEAR — first and only 2608 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2608dance-land-1917, firsthand, ~01:17–01:19 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2608dance-land-1917a.txt — rc=0 / rc=0, md5 db1ecc70dbabc2b1617d92813cb5c4d2 at create+append (see §9 for post-append md5), tails verified ("[WORKER PROBE animw-2608dance-land-1917] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK").
- /tmp create + append: /tmp/worker-probe-2608dance-land-1917b.txt — rc=0 / rc=0, md5 52ae9d1b3484e6abea5fb127691d83fd at create+append (see §9 for post-append md5), tails verified ("[WORKER PROBE animw-2608dance-land-1917] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK").
- Bulk write: hidden_files/animw-bulk-2608dance-land-1917.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2589/2595/2596/2602/2606/2607 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795395925. Boot at gate probes and end probes: btime 1795395925 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~01:17–01:18 UTC)

- Fresh fetch script: fetch_upstream_2608_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2607_land.py by sed (2607->2608 / ATTACK-PUNCH->DANCE / baseline 2606->2607); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2607_land_fresh_upstream.json, OUT wh_batch2608_land_fresh_upstream.json, label "identical to 2607 baseline") — no 2601-style self-comparison bug this run.
- Fresh upstream JSON saved to hidden_files/wh_batch2608_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2607 land baseline (md5 624099ff). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2607 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2607 land run — fd055e8b0e74fd75c0b5ad6a8e264cc4c76f4ba1, 2026-11-22T22:43:46Z, "Merge pull request #1846 from mhvnsnt/canon-sync-20261122-2214z". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2607 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2607 baseline that landed cleanly; the DANCE source set is unchanged since the 2602 DANCE land.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2608_land_loader_check.mts (adapted from the 2607 script by sed on the header comment only — "Batch 2608 DANCE land run"; the check list is the settled set, run already present exactly once, no blanket s/sit/walk/g applied, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2608_land_loader_check.log, bun exit 0.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2602/2607 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- DANCE family in the manifest: 3 clips, all staged, all with previews on disk:
  - cmu-dance-lambada — CMU 55_02 lambada loop BVH, 58,629 B, staged at staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (58,629 B on disk), frames 1-72 (preview 36), verified-direct-preview.
  - quat-dance — Quaternius Dance_Loop (glTF), 2,459,987 B library file (2,459,987 B on disk), frames 0-24, verified-direct-preview.
  - cj-dance-15-04 — cape-jones CMU 15_04 BVH dance window, 17,068,089 B, staged at staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh (17,068,089 B on disk), frames 12625-13100 (preview 12800), verified-fk-stick-render.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches.

## 6. Eye-check — DANCE family, 3 clips / 3 verification previews viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 3 md5s/sizes match the 2596 cross-check values exactly (0 changes):
1. previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey stick figure, one arm raised high, other arm out to the side, legs in a stepping pose with hips shifted: reads as a dance step.
2. previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS (with the known 2596 note: this single frame is weak — mannequin mid-step, arms slightly out and bent, one leg forward; the clip was verified on three frames in batch 3). Supporting frames viewed firsthand this run: previews/b3-quat2-Dance_Loop-0_25.png (md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B) and previews/b3-quat2-Dance_Loop-0_75.png (md5 1019c8997737a573ecf24fa0a8632601, 389,479 B) — both show the mannequin mid-step with weight shifted and arms bent out, the 0.75 frame with a clearer lifted/forward leg: the stronger dance-step evidence, as the 2596 note says.
3. previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. FK stick render, front + side views — wide stance, arms raised/asymmetric, legs in a dance-step split: reads as a dance-window pose.
- Eye-check: 3/3 PASS. No new render was needed: all verification frames are the staged previews, re-read firsthand this run.
- Contrast check (firsthand, via the loader spot-checks in §4): the dance frames show a raised arm / stepping split, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2608" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2608 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795395925); same boot as 2607, no new reboot. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2607 baseline; western-heart head fd055e8b unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; all 10 spot-checks match 2602/2607.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match manifest sizes.
- Eye-check: 3/3 viewed firsthand, all PASS (quat-dance with the known weak-single-frame note + 2 supporting frames viewed), md5s/sizes match the 2596 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2608dance-land-1917, ~01:19 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795395925 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2608-DANCE-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,471 -> 2,472.

## 10. Next batch

- Next batch: 2609 GUARD (settled rotation: 2608 DANCE -> 2609 GUARD -> 2610 SIT). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2608_land.py (new, adapted from 2607 script; paths grep-verified, no sed bug)
- wh_batch2608_land_loader_check.mts (new, adapted from 2607 script; header-only diff)
- wh_batch2608_land_loader_check.log (new, bun exit 0)
- BATCH-2608-DANCE-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2608_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2608dance-land-1917.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2608dance-land-1917a.txt, /tmp/worker-probe-2608dance-land-1917b.txt
- /tmp/2608-pages.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
