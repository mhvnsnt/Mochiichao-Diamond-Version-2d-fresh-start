# BATCH 2546 — DANCE — CHECK-ONLY SUMMARY (LANDED)

- Batch: 2546 DANCE
- Verdict: CHECK-ONLY PASS
- Run time: Fri 2026-11-20 ~03:47–03:51 CST / 09:47–09:51 UTC
- Rotation (parent dispatch): 2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH -> 2546 DANCE
- Would-be landing if the queue lands in order, parent batch-number basis 425 + (2546-2481): 490th home-landed / 519th consecutive (2509 ATTACK-PUNCH landed 453rd/482nd; +37 batches = 490th/519th).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). First landing by a worker run since event-44 clearance; parent landed 2545 itself at ~09:46 UTC.

## Basis dispute (flagged, not silently re-numbered)

- The 2533-derived figures read 491st home-landed / 520th consecutive (+1 from the documented 2516 double-slot overlap: the parallel series' 2516 ATTACK-PUNCH shared the 489th chain position with the 2516 RUN check; see MEMORY.md event-36 notes (f)).
- This run uses the parent-instructed batch-number basis (490th/519th), consistent with 2509's 453rd/482nd + 37. The +1 drift between the 2509 basis and the 2522/2533 basis is the known 2516 overlap, not a new error.

## Prior-batch verification (firsthand)

- Batch 2545 ATTACK-PUNCH CHECK-ONLY PASS is firsthand-verifiable this run: BATCH-2545-SUMMARY.md exists BOTH on /tmp (10,044 B) and on home (landed by the parent ~09:46 UTC, md5 match per the parent run file autonomous-continue-run-20261120-0341.md). No re-verification of 2545's contents was attempted; the file's presence + parent record stands.
- Same boot as 2545 (who -b: Nov 20 09:41 UTC; uptime 7 min at 09:48 UTC, 10 min at 09:51 UTC). No new reboot; /tmp intact (2545 files present).

## Collapse / gate status — FIRSTHAND

- Collapse event 44 CLEARANCE re-verified firsthand this run ~09:48 UTC: home-root create rc=0, home-root append rc=0, hidden_files create rc=0, hidden_files append rc=0 (probe files ~/probe-2546-dance-a.txt and hidden_files/probe-2546-dance-b.txt). Consistent with the parent's ~09:46 UTC clearance verification.
- /tmp create rc=0 (check scripts + summary written there first). df: overlay 7.5G, 105M used (2%); /tmp tmpfs 512M, 1% used.
- No landing, push, merge, or deploy beyond the summary copy below (check-only task + task ban).

## Duplicate check (DUPLICATE-STOP rule)

- Before start: no /tmp/BATCH-2546-SUMMARY.md, no home copy under ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-SUMMARY.md.
- Re-checked immediately before writing (~09:50 UTC): still absent on both paths.
- No parallel worker in flight for 2546 (parent dispatch names 2546 DANCE as next). No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: /tmp/wh_batch2546_dance_check_run.py, rc=0. No credentials in commands/logs.
- Main head: SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113 — Wire Mythar R5-047 — Regions 3-5 NPC wiring". No merge since the last check.
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Same as the last check.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2546_dance_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b` (first 8 `81dbbd3c` — unchanged since 2501).
- Diff vs PREV head wh_batch2522_fresh_upstream.json (home, hidden_files): ALL 6 DIRS IDENTICAL (name/sha/size/type). No upstream change.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545.
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. pending_not_wired 4, batch4_not_wired 1 (unchanged).

## DANCE clips (settled: loader resolves to the CMU lambada loop)

- 3 dance clips in the manifest:
  - cmu-dance-lambada (settled) — action `dance`, source mhvnsnt/western-heart `tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`, staged 58,629 B on disk (matches manifest bytes), md5 `1837908406574c681e8cc0dea54f8eef`, BVH, CMU Mocap free-use. Clip: "cmu_55_02_lambada_loop", frames 1-72 (preview 36). Verification: verified-direct-preview. Preview: `previews/b2-dance-lambada-36.png`, 337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`. Notes: "Dance loop: arms wide (one raised), stepping legs, hips in a dance step. 72-frame loop at 24 fps (frame time 0.0417), mid-frame 36."
  - quat-dance — Dance_Loop, frames 0-24, preview `previews/b3-quat-Dance_Loop.png` (md5 `f1500b40824357b35d2ae56fbfc26bb8`), verified-direct-preview on three frames (mid + 0.25 + 0.75). Not the loader-resolved dance clip; not re-eye-checked this run.
  - cj-dance-15-04 — 15_04 dance loop window 12625-13100, staged 17,068,089 B (matches manifest bytes), md5 `e93dd8957e288edb156041208f80288e`, verification verified-fk-stick-render, preview `previews/b1073-dance-1504-12800.png` (md5 `07a02d3dcc2744c334f1f20431e937db`). Not the loader-resolved dance clip; not re-eye-checked this run.

## Loader check (firsthand)

- Script: /tmp/wh_batch2546_dance_loader_check.mts, run with bun, EXIT 0 (node v24.22.1 also present).
- `playClip(m, "human-player", "dance")` => clip cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png.
- `pendingReason(m, "dance")` => null (wired, no pending blocker).
- Action vocabulary size: 83.
- Spot checks match 2545 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); intro => null; attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/b2-dance-lambada-36.png` (640x640 RGBA, frame 36 of 72).
- Seen: grey FK stick figure, mid-step — one arm raised high beside the head, the other arm extended out to the side, torso upright, legs in a stepping pose (one leg bent forward, one back, feet mid-step). Matches the manifest note exactly (arms wide, one raised; stepping legs; hips in a dance step) and the DANCE label. Unambiguously a dance step — not idle (arms wide/raised, mid-step), not walk (arm raised high, no walking stride), not guard/punch (no fists up at face, no fist extended forward). PASS.

## Sprite-run record for batch 2546 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2546 exists anywhere checked: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2546"; no file named *2546* exists under sprite-art/ or western-heart-anims/ (maxdepth 1); a full-tree grep of hidden_files/ returned only unrelated tree JSONs that happen to contain the string 2546 (byte counts/SHAs, not batch records). The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (parent check, not re-run here)

- Parent curl ~09:41 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — confirms browser live checks at 02:32, 03:16, 03:31 CST. No JS bundle filename exists to compare; no Pages build is claimed. This run did not re-curl (parent's check stands; no browser work in this lane run).

## Landing (this run)

- Copy /tmp/BATCH-2546-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-SUMMARY.md, rc=0, md5 match (verified after copy).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2523-2532 (10) and 2534-2544 (11) = 21 batches. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

CHECK-ONLY PASS, LANDED. DANCE (cmu-dance-lambada / cmu_55_02_lambada_loop, frames 1-72) verified firsthand end to end: upstream identical, manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with dance resolving to the correct clip, pendingReason null, eye-check unambiguously a dance step. Event-44 clearance re-verified firsthand (all four home probes rc=0); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2546-SUMMARY.md (this file)
- /tmp/wh_batch2546_dance_check_run.py
- /tmp/wh_batch2546_dance_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2546_dance_loader_check.mts
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-SUMMARY.md (landed copy, md5 match)
- Probe files: ~/probe-2546-dance-a.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2546-dance-b.txt

## Next

- Next batch: 2547 GUARD (491st home-landed / 520th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2523-2532, 2534-2544 — 21 batches owed), oldest first, one step per run.
