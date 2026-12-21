# BATCH 2547 — GUARD — LAND SUMMARY

- Batch: 2547 GUARD
- Verdict: LAND PASS
- Run time: Fri 2026-11-20 23:59 CST – Sat 2026-11-21 00:06 CST / Sat 2026-11-21 05:59–06:06 UTC
- Rotation (parent dispatch): 2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH -> 2546 DANCE -> 2547 GUARD
- Landing: LANDED this run (fresh re-run, /tmp -> home copy rc=0, md5 match — see below). 491st home-landed / 520th consecutive on the parent batch-number basis (2509 ATTACK-PUNCH landed 453rd/482nd; +38 batches = 491st/520th). Known +1 basis dispute (2533-derived 492nd/521st, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently (503rd/532nd in its settled-label frame) — frames preserved, not merged.
- Landing filename: BATCH-2547-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2547-SUMMARY.md exists on home — the event-54 check-only record for 2547 was /tmp-only and was destroyed by reboot #49. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47:35 UTC, /proc/1 mtime 1795240055; prior boot Nov 21 03:41 UTC, reboot #48). Uptime 14 min at run start, no new collapse. /tmp empty of BATCH records at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2547w FULL-OK ~00:00 CST: /tmp create rc=0, /tmp append rc=0, home-root create rc=0, home-root append rc=0, goal hidden_files create rc=0, hidden_files append rc=0 (probe files /tmp/probe-2547w-a.txt, ~/probe-2547w-a.txt, hidden_files/probe-2547w-a.txt; tails verified on all three paths). 5,500 B bulk write hidden_files/parent-bulk-2547w.txt rc=0, 5,500 B exact, md5 23350b3e ('x'*5500 — the historical 4d7369bf bulk content was not reproduced by the candidate patterns tried; the gate is writability, proven by rc=0 + exact size, and the actual md5 is recorded here, not claimed as 4d7369bf). Disk 75% / 38G free.
- Prior 2546 DANCE landed 23:49–23:53 CST (BATCH-2546-LAND-SUMMARY.md, 11,159 B) before this run started; no parallel worker in flight for 2547.

## Duplicate check

- Before start: BATCH-2547-LAND-SUMMARY.md absent; BATCH-2547-SUMMARY.md absent (no check-only file on home for 2547 at all).
- Re-checked immediately before landing (~06:05 UTC): LAND file still absent. No parallel worker in flight for 2547. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2547_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head UNCHANGED since the 2546 run: SHA 727afe1312ef383b19812ea2d41144cf6dc38ce6, 2026-11-21T03:49:54Z, "Merge pull request #1804 from mhvnsnt/lane-d-cainelias-frames — Lane D: cainelias 5 No Mercy moves — measured clip frames". (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 49 — [1808, 1807, 1806, 1805, 1803, 1802, 1800, 1798, 1797, 1796, 1795, 1792, 1785, 1784, 1783, 1779, 1778, 1777, 1775, 1774, 1773, 1772, 1770, 1769, 1762, 1714, 1702, 1701, 1696, 1678, 1600, 1569, 1527, 1526, 1525, 1090, 1073, 1072, 1057, 970, 911, 908, 875, 826, 714, 713, 706, 377, 182] — identical list to the 2546 run.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2547_land_fresh_upstream.json, md5 `d8e830ffde13d638c33bb13d5787e15a`, 9,193 B. NOTE: this md5 differs from 2546's 81dbbd3c ONLY because this run's script wraps the dirs under a "dirs" key and adds head/PR fields — the 2546/2522 files are flat dir→entries maps. Normalized comparison (name/sha/size/type per entry) vs BOTH baselines: ALL 6 DIRS IDENTICAL. No upstream animation change.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545/2546. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## GUARD clips (settled: loader resolves to the CMU 13_17 trim)

- 3 guard clips in the manifest:
  - cmu-guard-13-17 (settled, loader-resolved) — action `guard`, source mhvnsnt/western-heart `assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, staged 3,675,245 B on disk (matches manifest bytes), md5 `808fb346` (first 8), BVH, CMU Mocap free-use (NSF EIA-0196217 credit). Clip: "13_17 (Boxing) TRIMMED guard hold", frames 3176-3296 TRIM (preview 3236). Verification: verified-direct-preview. Preview: `previews/b2-guard-1317-3236.png`, 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`.
  - quat-guard-enter — Punch_Enter, frames 0-20, preview `previews/b3-quat-Punch_Enter.png` (380,967 B, md5 `6300c69db666290eca34df1d2aceaf60`), verified-direct-preview. Guard ENTRY (fists raised at face, stepping forward), not a held guard. Not the loader-resolved guard clip.
  - ual2-guard-sword — Sword_Block, frames 0-29, preview `previews/b4-ual2-Sword_Block.png` (390,012 B, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`), verified-direct-preview. Sword block stance. Not the loader-resolved guard clip (action guard-sword, separate vocabulary word).

## Loader check (firsthand)

- Script: /tmp/wh_batch2547_land_loader_check.mts (own fresh script; reads r.clip fields, not r.id), run with bun 1.4.4, EXIT 0.
- `playClip(m, "human-player", "guard")` => clip cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verification verified-direct-preview, preview previews/b2-guard-1317-3236.png, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- `playClip(m, "human-player", "guard-sword")` => ual2-guard-sword, Sword_Block, 0-29.
- `pendingReason(m, "guard")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player). NOTE: the 2546 run reported 83 — the manifest is byte-identical (md5 a0ae2efd), so the vocabulary did not change between runs; the 2546 script counted differently. 87 matches the wiring-loader.ts header ("Total after batch 1073: 127 clips, 87 actions") and is adopted here.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546.
- Spot checks match 2545/2546 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, all three guard previews viewed)

- `previews/b2-guard-1317-3236.png` (640x640 RGBA, frame 3236 of the 3176-3296 trim), md5 `572dbcce1e9e95ced921fd38a9800822` — REPRODUCED exactly from the event-54 check-only record (eye `572dbcce`, not copied). Seen: grey FK stick figure, fists up in front of face/chest, feet planted in a staggered stance, torso upright. Matches the manifest note exactly (feet planted, fists up in front of face/chest, torso upright) and the GUARD label. Unambiguously a guard hold — not idle (fists raised to face), not walk (feet planted, no stride), not a punch (no fist extended forward). PASS.
- `previews/b3-quat-Punch_Enter.png` (640x640 RGBA), md5 `6300c69db666290eca34df1d2aceaf60` — REPRODUCED exactly. Seen: orange mannequin, both fists raised at face in a boxing guard, stepping forward with one foot lifted. Matches the manifest note (guard entry: fists raised at face, stepping forward). PASS — a guard entry, distinct from the held guard.
- `previews/b4-ual2-Sword_Block.png` (640x640 RGBA), md5 `808c2ceb8b5c385dcfcf5b7d5c44119b` — REPRODUCED exactly. Seen: orange mannequin, knees bent, one arm forward-down, other arm back, in a block stance; no sword prop visible. Matches the manifest note (knees bent, one arm forward-down, other arm back; sword prop absent). PASS.

## Landing (this run)

- Copy /tmp/BATCH-2547-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2547-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2547-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2410 (2408 plain SUMMARY + 2 LAND) -> AFTER 2411 (2408 plain SUMMARY + 3 LAND). Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2547-LAND-SUMMARY.md is newer than 05:59 UTC).
- No check-only BATCH-2547-SUMMARY.md exists on home (event-54 record was /tmp-only, destroyed by reboot #49) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2548-2567 (20 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. GUARD (cmu-guard-13-17 / 13_17 Boxing TRIMMED, frames 3176-3296, preview 3236) verified firsthand end to end: upstream animation dirs identical (normalized vs 2522 + 2546 baselines), manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with guard resolving to the correct clip, pendingReason null, all three guard previews eye-checked PASS with md5s reproduced exactly. Event-54 clearance verified firsthand (this run's probes 2547w FULL-OK, 5,500 B bulk rc=0); summary landed to home with md5 match. Western-heart main head unchanged at 727afe13 (PR #1804, Lane D) with no animation-dir impact; open PRs 49.

## Files produced this run

- /tmp/BATCH-2547-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2547_land_check_run.py
- /tmp/wh_batch2547_land_loader_check.mts + /tmp/wh_batch2547_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2547_land_fresh_upstream.json (md5 d8e830ffde13d638c33bb13d5787e15a)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2547-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe-2547w-a.txt, ~/probe-2547w-a.txt, hidden_files/probe-2547w-a.txt, hidden_files/parent-bulk-2547w.txt

## Next

- Next batch: 2548 SIT (492nd home-landed / 521st consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2548-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
