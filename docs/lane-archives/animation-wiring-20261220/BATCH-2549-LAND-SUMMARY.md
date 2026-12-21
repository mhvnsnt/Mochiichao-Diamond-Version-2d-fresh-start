# BATCH 2549 — WALK — LAND SUMMARY

- Batch: 2549 WALK
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 00:17–00:19 CST / 06:17–06:19 UTC
- Rotation (parent dispatch): 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH -> 2546 DANCE -> 2547 GUARD -> 2548 SIT -> 2549 WALK
- Landing: LANDED this run (fresh re-run, /tmp -> home copy rc=0, md5 match — see below). 493rd home-landed / 522nd consecutive on the parent batch-number basis (2548 SIT landed 492nd/521st; +1 batch = 493rd/522nd). Known +1 basis dispute (2533-derived 494th/523rd, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently (505th/534th in its settled-label frame) — frames preserved, not merged.
- Landing filename: BATCH-2549-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2549-SUMMARY.md exists on home — the event-54 check-only record for 2549 was /tmp-only and was destroyed by reboot #49. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47:35 UTC, btime 1795240039; prior boot Nov 21 03:41 UTC, reboot #48). Boot still 05:47:35 UTC at gate time and at landing time — no new reboot, no collapse onset in this run. /tmp held only the 2548/2549 land-run scripts and summaries at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2549w FULL-OK ~00:17 CST: /tmp create rc=0, /tmp append rc=0, home-root create rc=0, home-root append rc=0, goal hidden_files create rc=0, hidden_files append rc=0 (probe files /tmp/probe-2549w-a.txt, ~/probe-2549w-a.txt, hidden_files/probe-2549w-a.txt; tails verified on all three paths, md5 `7022dc3a` on all three). 5,500 B bulk write hidden_files/parent-bulk-2549w.txt rc=0, 5,500 B exact, md5 `23350b3e` ('x'*5500 — same md5 as the 2547/2548 bulk writes, reproduced exactly). Disk 75% / 38G free.
- Prior 2548 SIT landed 00:07–00:11 CST (BATCH-2548-LAND-SUMMARY.md, 14,612 B) before this run started; no parallel worker in flight for 2549.

## Duplicate check

- Before start: BATCH-2549-LAND-SUMMARY.md absent; BATCH-2549-SUMMARY.md absent (no check-only file on home for 2549 at all).
- Re-checked immediately before landing (~06:18 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2412. No parallel worker in flight for 2549. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2549_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head UNCHANGED since the 2548 run: a9840f02dc3b3694900548923c87c5fa6156ecba (2026-11-21T06:05:43Z, "Merge pull request #1800 from mhvnsnt/wh-library-fill/generate-index-20261120"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 48 — [1809, 1808, 1807, 1806, 1803, 1802, 1798, 1797, 1796, 1795, 1792, 1785, 1784, 1783, 1779, 1778, 1777, 1775, 1774, 1773, 1772, 1770, 1769, 1762, 1714, 1702, 1701, 1696, 1678, 1600, 1569, 1527, 1526, 1525, 1090, 1073, 1072, 1057, 970, 911, 908, 875, 826, 714, 713, 706, 377, 182] — identical list and count to 2548. No merges.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2549_land_fresh_upstream.json, md5 `785853b36d3a9b7d4c705198e35bd3fc`, 9,201 B — byte-identical md5 to the 2548 file. Normalized comparison (name/sha/size/type per entry) vs BOTH baselines: ALL 6 DIRS IDENTICAL vs 2548 and vs 2547. No upstream animation change.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## WALK clips (settled: loader resolves to the Quaternius Walk_Loop)

- 7 walk clips in the manifest:
  - quat-walk (settled, loader-resolved) — action `walk`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Walk_Loop", frames 0-32. Verification: verified-direct-preview. Preview: `previews/walk.png`, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`.
  - quat-crouch-walk — Crouch_Fwd_Loop, frames 0-48, preview `previews/b3-quat-Crouch_Fwd_Loop.png` (384,484 B, md5 `0c72d1fcbe4d7c3cfc0c79ab23a69d3b`), verified-direct-preview. Crouched forward-moving walk, distinct from crouch idle.
  - quat-walk-formal — Walk_Formal_Loop, frames 0-32, preview `previews/b3-quat-Walk_Formal_Loop.png` (381,257 B, md5 `6ef02cea0e88d9dbce2b36c493a040b8`), verified-direct-preview. Formal/stiff walk gait.
  - ual2-walk-carry — Walk_Carry_Loop, frames 0-48, preview `previews/b4-ual2-Walk_Carry_Loop.png` (386,824 B, md5 `f0ca0b02c11f4e3743f06c76c4654768`), verified-direct-preview. Carry walk, hands forward cupped.
  - ual2-walk-zombie — Zombie_Walk_Fwd_Loop, frames 0-32, preview `previews/b4-ual2-Zombie_Walk_Fwd_Loop.png` (388,059 B, md5 `977278482c69bf3f4994bac3624c2cf7`), verified-direct-preview. Zombie shambling walk.
  - cj-walk-02-01 — 02_01 (cape-jones motion), frames 1-344, staged 260,091 B, md5 `a2fddb86` (first 8), preview `previews/b5-walk-0201-173-side.png` (319,455 B, md5 `c467137825e49f00278b72c3183fd784`), verified-direct-preview. CMU motion only; baked walk.glb never pulled (RESTRICTED).
  - cj-walk-07-01 — 07_01 (cape-jones motion), frames 1-317, staged 241,649 B, md5 `c3a7d2ff` (first 8), preview `previews/b5-walk-0701-159-side.png` (325,027 B, md5 `1f582443b0547a2d1665bd8c46e70c28`), verified-direct-preview. CMU motion only; baked walk.glb never pulled (RESTRICTED).
- All 7 WALK staged files and all 7 WALK preview md5s reproduce the 2542 WALK run's values exactly (first 8 md5 + sizes match; full preview md5s match). UAL2 staged file also re-verified: staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 `f45bace11b1268608fcaea194a17c1ba` — matches 2542.

## Loader check (firsthand)

- Script: /tmp/wh_batch2549_land_loader_check.mts (2548 script + pendingReason walk), run with bun, EXIT 0.
- `playClip(m, "human-player", "walk")` => clip quat-walk, clip_name Walk_Loop, frames 0-32, verification verified-direct-preview, preview previews/walk.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "walk")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header ("Total after batch 1073: 127 clips, 87 actions") and the 2548 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548.
- Spot checks match 2545/2546/2547/2548 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, all seven WALK previews viewed)

- `previews/walk.png` (378,836 B, md5 `2cadfb9a`) — REPRODUCED exactly from the 2542 WALK run (eye `2cadfb9a`, not copied). Seen: orange mannequin mid-stride, one leg forward / one back, arms swinging, torso upright — a walk stride. Matches the manifest note exactly and the WALK label. Unambiguously a walk — not idle (stride in progress, not a neutral stand), not run (no airborne phase / forward lean of travel), not sit (standing, legs in stride), not attack-punch (no arm extended as a strike), not guard (no fists raised defensively). PASS.
- `previews/b3-quat-Crouch_Fwd_Loop.png` (384,484 B, md5 `0c72d1fc`) — REPRODUCED exactly. Seen: orange mannequin crouched forward, knees bent, torso leaning forward, mid-stride — a crouched forward walk. PASS.
- `previews/b3-quat-Walk_Formal_Loop.png` (381,257 B, md5 `6ef02cea`) — REPRODUCED exactly. Seen: orange mannequin upright and stiff, arms at sides, one leg forward — a formal/stiff walk gait. PASS.
- `previews/b4-ual2-Walk_Carry_Loop.png` (386,824 B, md5 `f0ca0b02`) — REPRODUCED exactly. Seen: orange mannequin mid-stride, both hands forward cupped as if carrying — a carry walk. PASS.
- `previews/b4-ual2-Zombie_Walk_Fwd_Loop.png` (388,059 B, md5 `97727848`) — REPRODUCED exactly. Seen: orange mannequin hunched, head bowed, shambling stride, arms forward-down — a zombie walk. PASS.
- `previews/b5-walk-0201-173-side.png` (319,455 B, md5 `c4671378`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, mid-stride — one leg forward planted, one leg back lifted, arms swinging. PASS.
- `previews/b5-walk-0701-159-side.png` (325,027 B, md5 `1f582443`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, mid-stride — one leg forward, one leg back, arms swinging. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2549-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2549-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2549-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2412 (2408 plain SUMMARY + 4 LAND) -> AFTER 2413 (2408 plain SUMMARY + 5 LAND). Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2549-LAND-SUMMARY.md is newer than 06:17 UTC).
- No check-only BATCH-2549-SUMMARY.md exists on home (event-54 record was /tmp-only, destroyed by reboot #49) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2550-2567 (18 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. WALK (quat-walk / Walk_Loop, frames 0-32) verified firsthand end to end: upstream animation dirs identical (normalized vs 2548 + 2547 baselines) with the western-heart head unchanged at a9840f02 (open PRs 48, no merges), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with walk resolving to the correct clip, pendingReason null, all seven WALK previews eye-checked PASS with md5s reproduced exactly from the 2542 run. Event-54 clearance verified firsthand (this run's probes 2549w FULL-OK, 5,500 B bulk rc=0); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2549-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2549_land_check_run.py
- /tmp/wh_batch2549_land_loader_check.mts + /tmp/wh_batch2549_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2549_land_fresh_upstream.json (md5 785853b36d3a9b7d4c705198e35bd3fc)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2549-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe-2549w-a.txt, ~/probe-2549w-a.txt, hidden_files/probe-2549w-a.txt, hidden_files/parent-bulk-2549w.txt

## Next

- Next batch: 2550 IDLE (494th home-landed / 523rd consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2550-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
