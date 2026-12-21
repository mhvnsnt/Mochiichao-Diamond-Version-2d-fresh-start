# BATCH 2546 — DANCE — LAND SUMMARY

- Batch: 2546 DANCE
- Verdict: LAND PASS
- Run time: Fri 2026-11-20 23:49–23:53 CST / Sat 2026-11-21 05:49–05:53 UTC
- Rotation (parent dispatch): 2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH -> 2546 DANCE
- Landing: LANDED this run (fresh re-run, /tmp -> home copy rc=0, md5 match — see below). 490th home-landed / 519th consecutive on the parent batch-number basis (2509 ATTACK-PUNCH landed 453rd/482nd; +37 batches = 490th/519th). Known +1 basis dispute (2533-derived 491st/520th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered.
- Landing filename: BATCH-2546-LAND-SUMMARY.md (DISTINCT from the check-only BATCH-2546-SUMMARY.md, 9,982 B, md5 a72d6941 — untouched, not overwritten, not renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47 UTC; prior boot Nov 21 03:41 UTC, reboot #48). /tmp empty of BATCH records at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- Parent gate probes 2546x FULL-OK ~23:48 CST (/tmp + home-root + goal hidden_files create+append rc=0, tails verified, md5 146bccdd all three paths; 5,500 B bulk write md5 4d7369bf rc=0). Disk 75% / 38G free.
- This run's gate probes 2546w FULL-OK ~23:50 CST: /tmp create rc=0, /tmp append rc=0, home-root create rc=0, home-root append rc=0, goal hidden_files create rc=0, hidden_files append rc=0 (probe files /tmp/probe-2546w-a.txt, ~/probe-2546w-a.txt, hidden_files/probe-2546w-a.txt; tails verified on all three paths). 5,500 B bulk write hidden_files/parent-bulk-2546w.txt rc=0, md5 4d7369bf. Disk 75% / 38G free.
- Prior 2546 land attempt (hidden_files logs 04:31–04:33 UTC Nov 21) ran its upstream + loader checks but NEVER landed (no BATCH-2546-LAND-SUMMARY.md existed at this run's start; event 54 intervened; its /tmp records destroyed by reboot #49). This run supersedes it with fresh firsthand evidence.

## Duplicate check

- Before start: BATCH-2546-LAND-SUMMARY.md absent; BATCH-2546-SUMMARY.md present (9,982 B, md5 a72d6941, check-only, morning event-44 era — DO NOT TOUCH).
- Re-checked immediately before landing (~05:52 UTC): LAND file still absent. No parallel worker in flight for 2546. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2546_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs.
- Main head CHANGED since the 2544/2545 runs: SHA 727afe1312ef383b19812ea2d41144cf6dc38ce6, 2026-11-21T03:49:54Z, "Merge pull request #1804 from mhvnsnt/lane-d-cainelias-frames — Lane D: cainelias 5 No Mercy moves — measured clip frames". Prior 2546 land attempt (04:33 UTC) still saw 76adf22da68cbbcc081406d88465a8e1ec7d85aa (2026-11-13T16:43:40Z, PR #427); the merge was pushed between 04:33 and ~05:51 UTC. Unrelated lane (Lane D cainelias frames) — no animation-dir impact (see below).
- Open PRs: 49 — [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1800, 1802, 1803, 1805, 1806, 1807, 1808]. Was 14 at the prior 2546 attempt (04:33 UTC) — many PRs opened in the window; recorded, not investigated (other lanes' work).
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2546_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b` (first 8 `81dbbd3c` — unchanged since 2501).
- Diff vs PREV head wh_batch2522_fresh_upstream.json (hidden_files; 2544/2545/2546 check JSONs were /tmp-only, destroyed by reboots #48/#49): ALL 6 DIRS IDENTICAL (name/sha/size/type). No upstream animation change despite the new main head.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545 and the 2546 check-only run. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. pending_not_wired 4, batch4_not_wired 1 (unchanged).

## DANCE clips (settled: loader resolves to the CMU lambada loop)

- 3 dance clips in the manifest:
  - cmu-dance-lambada (settled, loader-resolved) — action `dance`, source mhvnsnt/western-heart `tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, staged 58,629 B on disk (matches manifest bytes), md5 `1837908406574c681e8cc0dea54f8eef`, BVH, CMU Mocap free-use. Clip: "cmu_55_02_lambada_loop", frames 1-72 (preview 36). Verification: verified-direct-preview. Preview: `previews/b2-dance-lambada-36.png`, 337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`.
  - quat-dance — Dance_Loop, frames 0-24, preview `previews/b3-quat-Dance_Loop.png` (382,405 B, md5 `f1500b40824357b35d2ae56fbfc26bb8`), verified-direct-preview on three frames (mid + 0.25 + 0.75). Not the loader-resolved dance clip.
  - cj-dance-15-04 — 15_04 dance loop window 12625-13100, staged 17,068,089 B (matches manifest bytes), md5 `e93dd8957e288edb156041208f80288e`, verification verified-fk-stick-render, preview `previews/b1073-dance-1504-12800.png` (58,265 B, md5 `07a02d3dcc2744c334f1f20431e937db`). Not the loader-resolved dance clip.

## Loader check (firsthand)

- Script: /tmp/wh_batch2546_land_loader_check.mts (own fresh script; reads r.clip fields, not r.id), run with bun 1.4.4, EXIT 0.
- `playClip(m, "human-player", "dance")` => clip cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- `pendingReason(m, "dance")` => null (wired, no pending blocker).
- Action vocabulary size: 83.
- Spot checks match 2545 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, both dance previews viewed)

- `previews/b2-dance-lambada-36.png` (640x640 RGBA, frame 36 of 72), md5 `8605a798974b15b0f1d8233aeb517660` — REPRODUCED exactly from the event-53 check-only record (not copied). Seen: grey FK stick figure, mid-step — one arm raised high beside the head, the other arm extended out to the side, torso upright, legs in a stepping pose (one leg bent forward, one back, feet mid-step). Matches the manifest note exactly (arms wide, one raised; stepping legs; hips in a dance step) and the DANCE label. Unambiguously a dance step — not idle (arms wide/raised, mid-step), not walk (arm raised high, no walking stride), not guard/punch (no fists up at face, no fist extended forward). PASS.
- `previews/b3-quat-Dance_Loop.png` (640x640 RGBA), md5 `f1500b40824357b35d2ae56fbfc26bb8` — REPRODUCED exactly. Seen: orange mannequin, mid-frame standing step, arms slightly out at the sides, knees slightly bent, feet in a stepping position. Matches the manifest note (mid-frame alone reads as a standing step). PASS.
- `previews/b1073-dance-1504-12800.png` md5 `07a02d3dcc2744c334f1f20431e937db` — REPRODUCED exactly; not re-eye-checked this run (not the loader-resolved clip).

## Landing (this run)

- Copy /tmp/BATCH-2546-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (unique BATCH files in the work dir, counted without double-counting: the `BATCH-*-SUMMARY.md` glob also matches LAND files): BEFORE 2409 (2408 plain SUMMARY + 1 LAND) -> AFTER 2410 (2408 plain SUMMARY + 2 LAND). Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2546-LAND-SUMMARY.md is newer than 05:49 UTC).
- Check-only BATCH-2546-SUMMARY.md untouched (9,982 B, md5 a72d6941, verified unchanged after landing).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2523-2532 (10) and 2534-2544 (11) = 21 batches, plus 2539-2544 land runs. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. DANCE (cmu-dance-lambada / cmu_55_02_lambada_loop, frames 1-72) verified firsthand end to end: upstream animation dirs identical (md5 81dbbd3c), manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with dance resolving to the correct clip, pendingReason null, both dance previews eye-checked PASS with md5s reproduced exactly. Event-54 clearance verified firsthand (parent probes 2546x + this run's probes 2546w FULL-OK, 5,500 B bulk md5 4d7369bf); summary landed to home with md5 match. Main head moved to 727afe13 (PR #1804, Lane D) with no animation-dir impact; open PRs 49.

## Files produced this run

- /tmp/BATCH-2546-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2546_land_check_run.py
- /tmp/wh_batch2546_land_loader_check.mts + /tmp/wh_batch2546_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2546_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe-2546w-a.txt, ~/probe-2546w-a.txt, hidden_files/probe-2546w-a.txt, hidden_files/parent-bulk-2546w.txt

## Next

- Next batch: 2547 GUARD (491st home-landed / 520th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2523-2532, 2534-2544 — 21 batches owed), oldest first, one step per run.
