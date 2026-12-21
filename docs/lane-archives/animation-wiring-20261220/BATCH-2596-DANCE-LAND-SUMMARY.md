# BATCH 2596 — DANCE — LAND SUMMARY

- Batch: 2596 DANCE (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD next).
- Run: LAND run. This file is the land record for batch 2596 DANCE.
- Run start: 2026-11-22 13:22 CST / 19:22 UTC. Run end: 2026-11-22 ~13:24 CST / ~19:24 UTC.
- Verdict: **LAND PASS — batch 2596 DANCE landed.**
- Next batch: 2597 GUARD (settled rotation).
- Check-only basis: BATCH-2596-DANCE-CHECKONLY-20261122-1317.md, 9,154 B, md5 9ede115a6c354f8d467071e4453d951d, 72 lines — CHECK-ONLY PASS, ready to land, verified firsthand by the parent this run. A second 1319 check-only worker returned DUPLICATE and wrote nothing; the guard worked.
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST). Boot btime 1795374045 — UNCHANGED at start and end of this run. Boot-number frames differ between lanes — this report records btime + UTC time only, never the frame number alone. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 13:00 CST reboot; this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2595 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2595-ATTACK-PUNCH-LAND-SUMMARY.md, 7,368 B, md5 db24da7fbb63c470b42c9279dcc27fb6, verified firsthand by this run. Home BATCH-*-SUMMARY.md count 2,459 before this land, 2,460 after.
- DANCE precedent: batch 2590 DANCE landed 2026-11-22 10:28 UTC — BATCH-2590-DANCE-LAND-SUMMARY.md, 15,095 B.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2596-DANCE-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~19:22 UTC) or at the re-check immediately before writing this file (~19:23 UTC, 0 matches).
- No other 2596 land worker running: subagent list shows only this worker active; the 1319 check-only worker is done (DUPLICATE, wrote nothing); the 2595 land worker is done. The only 2596-named files before this land were the check-only report, fetch_upstream_2596.py, and the 1317 worker probes.
- Result: CLEAR — first and only 2596 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2596dance-land-1322, firsthand, ~19:22 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2596dance-land-1322a.txt — rc=0 / rc=0, 78 B, md5 deba53fb509a3715061e16bed5a748a0, tails verified ("gate probe 2596dance-land-1322a create" / "gate probe 2596dance-land-1322a append").
- /tmp create + append: /tmp/animw-2596dance-land-1322b.txt — rc=0 / rc=0, md5 4b388230e39f48325db32dd8fea74f07, tails verified ("gate probe 2596dance-land-1322b create" / "gate probe 2596dance-land-1322b append").
- Bulk write: hidden_files/animw-bulk-2596dance-land-1322.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022, verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795374045. Boot at gate probes: btime 1795374045 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~19:22 UTC)

- Fresh fetch script: fetch_upstream_2596_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2596.py by sed (checkonly -> land in docstring + OUT path); OUT and BASELINE paths verified by grep after adapting — no sed miss.
- Fresh upstream JSON saved to hidden_files/wh_batch2596_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2596 check-only fresh upstream JSON and to the 2595 land baseline (md5 624099ff). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2595 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: CHANGED vs the check-only run — now 985cd6ed70616948f916ba3897f1db8e0308df2d, 2026-11-22T19:22:16Z, "Merge pull request #1841 from mhvnsnt/fix/pr-status-board-sha-retry" (was 6f1726a3b1f059b4b370df935271d10ac8cbdcb5, PR #911, at check-only ~19:18 UTC). The head moved OUTSIDE the candidate dirs — 0 candidate-dir entries changed, so no new pullable content; no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the check-only run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2595 baseline that landed cleanly; the DANCE source set is unchanged since the 2590 DANCE land. Land condition met.

## 4. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change.
- DANCE family in the manifest: 3 clips, all staged, all with previews on disk:
  - cmu-dance-lambada — CMU 55_02 lambada loop BVH, 58,629 B, staged at staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (58,629 B on disk), frames 1-72 (preview 36), verified-direct-preview.
  - quat-dance — Quaternius Dance_Loop (glTF), 2,459,987 B library file, frames 0-24, verified-direct-preview.
  - cj-dance-15-04 — cape-jones CMU 15_04 BVH dance window, 17,068,089 B, staged at staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh (17,068,089 B on disk), verified-fk-stick-render.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches.

## 5. Eye-check — DANCE family (firsthand, this run)

- cmu-dance-lambada (previews/b2-dance-lambada-36.png, 337,824 B, md5 8605a798974b15b0f1d8233aeb517660 — same md5 as the 2590/2595 references): stick figure, one arm raised high, other arm out to the side, legs in a stepping pose with hips shifted. Reads as a dance step. PASS.
- quat-dance (previews/b3-quat-Dance_Loop.png, 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8): mannequin mid-step, arms slightly out and bent, one leg forward — a standing dance step. PASS (consistent with the manifest note that this single frame is weak and the clip was verified on three frames in batch 3; the 0.25/0.75 frames are the stronger evidence).
- cj-dance-15-04 (previews/b1073-dance-1504-12800.png, 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db): FK stick render, front + side views — wide stance, arms raised/asymmetric, legs in a dance-step split. Reads as a dance-window pose. PASS.
- DANCE family eye-check: 3/3 PASS. No new render was needed: all three verification frames are the staged previews, re-read firsthand this run (not trusted on the check-only reference alone).

## 6. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2596 DANCE (… 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD next by settled rotation, named in this summary's header).
- No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 7. What this run did and did not do

- DID: duplicate guard (twice — at start and immediately before landing), gate probes (lane-home + /tmp + 5,500 B bulk), fresh upstream fetch + entry-level diff vs the 2595 land baseline, western-heart + fresh-start head checks, manifest/staging verification, DANCE family eye-check 3/3 firsthand, this land summary in the lane home.
- DID NOT: touch any repo/PR/Pages publish, delete anything, hand-edit any sheet, re-land any other batch.
- Next step: 2597 GUARD (settled rotation), when the parent dispatches it.

## 8. End-of-run probes (firsthand, ~19:24 UTC)

- Lane-home end-append: animw-2596dance-land-1322a.txt — append rc=0, tail verified ("[WORKER PROBE animw-2596dance-land-1322a] end-of-run append — land written, btime re-check follows"), final 179 B, md5 86f6e01b7fbf9438ff200e7f2e71e52b.
- /tmp end-append: /tmp/animw-2596dance-land-1322b.txt — append rc=0, tail verified ("[WORKER PROBE animw-2596dance-land-1322b] end-of-run append — land written, btime re-check follows"), final md5 3dfa3316d50c0fcab66518a0ff53a2b8.
- Boot at run end: btime 1795374045 — UNCHANGED from run start; no new reboot during the run. Disk 76% used / 37G free at run end. Writes FULL-OK throughout; no EDQUOT anywhere.
