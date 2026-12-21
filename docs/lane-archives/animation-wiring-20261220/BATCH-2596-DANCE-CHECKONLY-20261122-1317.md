# BATCH 2596 — DANCE — CHECK-ONLY REPORT

- Batch: 2596 DANCE (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD next).
- Run: CHECK-ONLY, NOT a land run. Nothing was landed; no BATCH-2596 land summary was created by this run.
- Run start: 2026-11-22 13:17 CST / 19:17 UTC. Run end: 2026-11-22 ~13:21 CST / ~19:21 UTC.
- Verdict: **CHECK-ONLY PASS — ready to land.**
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST). Boot btime 1795374045 — UNCHANGED at start and end of this run. Boot-number frames differ between lanes — this report records btime + UTC time only, never the frame number alone. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 13:00 CST reboot; this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2595 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2595-ATTACK-PUNCH-LAND-SUMMARY.md, verified firsthand by this run (7,368 B, md5 db24da7fbb63c470b42c9279dcc27fb6; the file finished writing at 19:17:59 UTC — an earlier mid-write listing showed 6,771 B, which was the file still being written, not an append after the fact; tail content matches the landed text). Home BATCH-*-SUMMARY.md count 2,459 before and after this check-only run (no land file added, as expected for check-only).
- DANCE precedent: batch 2590 DANCE landed 2026-11-22 10:28 UTC — BATCH-2590-DANCE-LAND-SUMMARY.md, 15,095 B.

## 1. Duplicate guard (first, before any other work)

- No BATCH-2596* file exists in the lane home, /tmp, home root, or goal hidden_files (checked ~19:17 UTC, before probes).
- No other 2596 worker running: no 2596-named file existed anywhere at the guard check; this run's own probe files and fetch script are the only 2596-named files created.
- Result: CLEAR — first and only 2596 worker; nothing overwritten.

## 2. Gate probes (worker series animw-2596dance-1317, firsthand, ~19:18 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2596dance-1317a.txt — rc=0 / rc=0, 150 B, md5 86605992b0b3066f2d19ebb226155966, tail verified ("[WORKER PROBE animw-2596dance-1317a] append line 2 — lane-home append OK").
- /tmp create + append: /tmp/worker-probe-2596dance-1317b.txt — rc=0 / rc=0, 140 B, md5 8f1fdcb540058fbe3f86ac8f84f57268, tail verified ("[WORKER PROBE animw-2596dance-1317b] append line 2 — /tmp append OK").
- Bulk write: hidden_files/worker-bulk-2596dance-1317.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2592/2593/2594 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Parent probes cross-check: no parent probe files were dispatched for this run; none were expected or checked.
- Boot at run start: btime 1795374045. Boot at run end: btime 1795374045 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~19:18 UTC)

- Fresh fetch script: fetch_upstream_2596.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2595.py by sed (2595->2596, 2594->2595, ATTACK-PUNCH->DANCE); docstring, OUT and BASELINE paths verified by grep after adapting — no sed miss.
- Fresh upstream JSON saved to hidden_files/wh_batch2596_checkonly_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2595 land baseline (upstream JSON md5 624099ff — byte-identical to the 2594 baseline file), 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2595 land run — 6f1726a3b1f059b4b370df935271d10ac8cbdcb5, 2026-11-22T17:56:06Z, "Merge pull request #911 from mhvnsnt/fix/select-card-defaults-20261023" (select-card audit, outside candidate dirs). No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2595 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2595 baseline that landed cleanly; the DANCE source set is unchanged since the 2590 DANCE land.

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
- DANCE family eye-check: 3/3 PASS. No new render was needed: all three verification frames are the staged previews, re-read firsthand this run (not trusted on the 2590 reference alone).

## 6. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2595 ATTACK-PUNCH (… 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE next by settled rotation, named in the 2595 land summary header).
- No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 7. What this run did and did not do

- DID: duplicate guard, gate probes (lane-home + /tmp + 5,500 B bulk), fresh upstream fetch + entry-level diff vs the 2595 land baseline, western-heart + fresh-start head checks, manifest/staging verification, DANCE family eye-check 3/3 firsthand, this check-only report in the lane home.
- DID NOT: land anything, create a BATCH-2596 land summary, touch any repo/PR/Pages publish, delete anything, hand-edit any sheet.
- Next step: a LAND run for 2596 DANCE (same 6 candidate dirs, same settled rotation), when the parent dispatches it.

## 8. End-of-run probes (firsthand, ~19:20 UTC)

- Lane-home end-append: worker-probe-2596dance-1317a.txt — append rc=0, tail verified ("[WORKER PROBE animw-2596dance-1317a] end-of-run append — check-only written, btime re-check follows"), final 252 B, md5 99afcc4ac0ca49b86fde45c23e68c843.
- /tmp end-append: /tmp/worker-probe-2596dance-1317b.txt — append rc=0, tail verified ("[WORKER PROBE animw-2596dance-1317b] end-of-run append — check-only written, btime re-check follows"), final 242 B, md5 4328605394d12308e58c24e2228207d2.
- Boot at run end: btime 1795374045 — UNCHANGED from run start; no new reboot during the run. Disk 76% used / 37G free at run end. Writes FULL-OK throughout; no EDQUOT anywhere.
