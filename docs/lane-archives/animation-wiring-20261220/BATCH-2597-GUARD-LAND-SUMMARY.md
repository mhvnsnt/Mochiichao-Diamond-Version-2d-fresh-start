# BATCH 2597 — GUARD — LAND SUMMARY

- Batch: 2597 GUARD (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD -> 2598 SIT next).
- Run: LAND run. This file is the land record for batch 2597 GUARD.
- Run start: 2026-11-22 13:37 CST / 19:37 UTC. Run end: 2026-11-22 ~13:40 CST / ~19:40 UTC.
- Verdict: **LAND PASS — batch 2597 GUARD landed.**
- Next batch: 2598 SIT (settled rotation).
- Check-only basis: BATCH-2597-GUARD-CHECKONLY-20261122-1327.md, 10,307 B, md5 c95627899964bcf3104c2170878fbb0e — CHECK-ONLY PASS, ready to land, verified firsthand by this run.
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST). Boot btime 1795374045 — UNCHANGED at start and end of this run. Boot-number frames differ between lanes — this report records btime + UTC time only, never the frame number alone. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 13:00 CST reboot; this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2596 DANCE LANDED immediately before this dispatch — BATCH-2596-DANCE-LAND-SUMMARY.md, 9,392 B, md5 af9767e2928918ce18eb5bc89c23dfae, verified firsthand by this run. Home BATCH-*-SUMMARY.md count 2,460 before this land, 2,461 after.
- GUARD precedent: batch 2591 GUARD landed 2026-11-22 11:57 UTC — BATCH-2591-GUARD-LAND-SUMMARY.md; all 5 preview md5s/sizes in §5 match the 2591 values exactly (0 changes).

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2597-GUARD-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~19:37 UTC) or at the re-check immediately before writing this file (~19:40 UTC, 0 matches).
- No other 2597 land worker running: the 1327 check-only worker is done; the 2596 land worker is done. The only 2597-named files before this land were the check-only report, fetch_upstream_2597.py, and the 1327 worker probes.
- Result: CLEAR — first and only 2597 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2597guard-land-1337, firsthand, ~19:37 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2597guard-land-1337a.txt — rc=0 / rc=0, md5 1d643728091f1cc4e4b54c2fb48ed083, tails verified ("[WORKER PROBE animw-2597guard-land-1337a] create line 1 — lane-home create OK" / "[WORKER PROBE animw-2597guard-land-1337a] append line 2 — lane-home append OK").
- /tmp create + append: /tmp/worker-probe-2597guard-land-1337b.txt — rc=0 / rc=0, md5 f0d21e431bba94540eb103007e21776c, tails verified ("[WORKER PROBE animw-2597guard-land-1337b] create line 1 — /tmp create OK" / "[WORKER PROBE animw-2597guard-land-1337b] append line 2 — /tmp append OK").
- Bulk write: hidden_files/animw-bulk-2597guard-land-1337.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2591/2592/2596 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795374045. Boot at gate probes: btime 1795374045 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~19:37 UTC)

- Fresh fetch script: fetch_upstream_2597_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2597.py by sed (check-only -> land in docstring + OUT path); OUT and BASELINE paths verified by grep after adapting — no sed miss.
- Fresh upstream JSON saved to hidden_files/wh_batch2597_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2596 land baseline (md5 624099ff). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2596 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2596 land run — 985cd6ed70616948f916ba3897f1db8e0308df2d, 2026-11-22T19:22:16Z, "Merge pull request #1841 from mhvnsnt/fix/pr-status-board-sha-retry". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2596 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2596 baseline that landed cleanly; the GUARD source set is unchanged since the 2591 GUARD land. Land condition met.

## 4. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change.
- GUARD family in the manifest: 3 clips, all staged, all with previews on disk (the `action == "guard"` filter returns 2; the third, ual2-guard-sword, carries action "guard-sword"):
  - cmu-guard-13-17 — CMU 13_17 BVH (Boxing) TRIMMED guard hold, 3,675,245 B, staged at staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B on disk, md5 808fb346d6bdf8bc2f29394283519d45 — matches 2591), frames 3176-3296 TRIM (preview 3236), verified-direct-preview.
  - quat-guard-enter — Quaternius Punch_Enter (glTF), 2,459,987 B library file, frames 0-24, verified-direct-preview.
  - ual2-guard-sword — UAL2 Sword_Block (GLB), 7,914,300 B library file, verified-direct-preview.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches.

## 5. Eye-check — GUARD family (firsthand, this run)

All 5 preview files viewed firsthand; all 3 manifest-clip md5s/sizes match the 2591 cross-check values exactly (0 changes):
1. previews/b2-guard-1317-3236.png — 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
2. previews/b3-quat-Punch_Enter.png — 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
3. previews/b4-ual2-Sword_Block.png — 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
4. previews/guard.png — ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure, same render style as frame 3236: arms raised and held up in front of the torso in a guard frame, legs in a staggered stance, torso leaning forward. A guard read from the same 13_17 source take, a different frame from the 3236 hold (arms more extended forward/down).
5. previews/b2-intro-1317-100.png — 40452b43d7d3985524993c4eed2802da, 345,674 B — PASS. Grey FK stick figure, frame 100 of the same 13_17 take: both arms raised up in front of the face, legs in a narrow staggered stance — an early-take guard/stance frame. Honest note: the arms sit higher and straighter than in the 3236 hold, so it reads as an opening stance rather than the settled hold — the 3236 trim remains the held guard.
- GUARD family eye-check: 5/5 PASS. No new render was needed: all five verification frames are the staged previews, re-read firsthand this run (not trusted on the check-only reference alone).

## 6. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2597 GUARD (… 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD -> 2598 SIT next by settled rotation, named in this summary's header).
- No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 7. What this run did and did not do

- DID: duplicate guard (twice — at start and immediately before landing), gate probes (lane-home + /tmp + 5,500 B bulk), fresh upstream fetch + entry-level diff vs the 2596 land baseline, western-heart + fresh-start head checks, manifest/staging verification, GUARD family eye-check 5/5 firsthand, this land summary in the lane home.
- DID NOT: touch any repo/PR/Pages publish, delete anything, hand-edit any sheet, re-land any other batch.
- Next step: 2598 SIT (settled rotation), when the parent dispatches it.

## 8. End-of-run probes (firsthand, ~19:40 UTC)

- Lane-home end-append: worker-probe-2597guard-land-1337a.txt — append rc=0, tail verified ("[WORKER PROBE animw-2597guard-land-1337a] end-of-run append — land written, btime re-check follows").
- /tmp end-append: /tmp/worker-probe-2597guard-land-1337b.txt — append rc=0, tail verified ("[WORKER PROBE animw-2597guard-land-1337b] end-of-run append — land written, btime re-check follows").
- Boot at run end: btime 1795374045 — UNCHANGED from run start; no new reboot during the run. Disk 76% used / 37G free at run end. Writes FULL-OK throughout; no EDQUOT anywhere.
