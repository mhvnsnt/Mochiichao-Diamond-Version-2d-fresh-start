# BATCH 2548 — SIT — LAND SUMMARY

- Batch: 2548 SIT
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 00:07–00:11 CST / 06:07–06:11 UTC
- Rotation (parent dispatch): 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH -> 2546 DANCE -> 2547 GUARD -> 2548 SIT
- Landing: LANDED this run (fresh re-run, /tmp -> home copy rc=0, md5 match — see below). 492nd home-landed / 521st consecutive on the parent batch-number basis (2547 GUARD landed 491st/520th; +1 batch = 492nd/521st). Known +1 basis dispute (2533-derived 493rd/522nd, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently (504th/533rd in its settled-label frame) — frames preserved, not merged.
- Landing filename: BATCH-2548-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2548-SUMMARY.md exists on home — the event-54 check-only record for 2548 was /tmp-only and was destroyed by reboot #49. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47:35 UTC, /proc/1 mtime 1795240055; prior boot Nov 21 03:41 UTC, reboot #48). Uptime 20 min at run start, no new collapse. /tmp held only the 2546/2547 land-run scripts and summaries at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2548w FULL-OK ~00:08 CST: /tmp create rc=0, /tmp append rc=0, home-root create rc=0, home-root append rc=0, goal hidden_files create rc=0, hidden_files append rc=0 (probe files /tmp/probe-2548w-a.txt, ~/probe-2548w-a.txt, hidden_files/probe-2548w-a.txt; tails verified on all three paths, md5 `3ecc6f56` on all three). 5,500 B bulk write hidden_files/parent-bulk-2548w.txt rc=0, 5,500 B exact, md5 `23350b3e` ('x'*5500 — same md5 as the 2547 bulk write, reproduced exactly). Disk 75% / 38G free.
- Prior 2547 GUARD landed 23:59–00:06 CST (BATCH-2547-LAND-SUMMARY.md, 12,066 B) before this run started; no parallel worker in flight for 2548.

## Duplicate check

- Before start: BATCH-2548-LAND-SUMMARY.md absent; BATCH-2548-SUMMARY.md absent (no check-only file on home for 2548 at all).
- Re-checked immediately before landing (~06:10 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2411. No parallel worker in flight for 2548. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2548_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head CHANGED since the 2547 run: was 727afe1312ef383b19812ea2d41144cf6dc38ce6 (2026-11-21T03:49:54Z, "Merge pull request #1804 from mhvnsnt/lane-d-cainelias-frames — Lane D: cainelias 5 No Mercy moves — measured clip frames"), now a9840f02dc3b3694900548923c87c5fa6156ecba (2026-11-21T06:05:43Z, "Merge pull request #1800 from mhvnsnt/wh-library-fill/generate-index-20261120"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 48 — [1809, 1808, 1807, 1806, 1803, 1802, 1798, 1797, 1796, 1795, 1792, 1785, 1784, 1783, 1779, 1778, 1777, 1775, 1774, 1773, 1772, 1770, 1769, 1762, 1714, 1702, 1701, 1696, 1678, 1600, 1569, 1527, 1526, 1525, 1090, 1073, 1072, 1057, 970, 911, 908, 875, 826, 714, 713, 706, 377, 182] — vs 2547's 49: PR #1800 merged (it was in the 2547 list), PR #1809 newly opened. The head change is the #1800 merge.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2548_land_fresh_upstream.json, md5 `785853b36d3a9b7d4c705198e35bd3fc`, 9,201 B. Normalized comparison (name/sha/size/type per entry) vs BOTH baselines: ALL 6 DIRS IDENTICAL vs 2547 and vs 2546. No upstream animation change — the #1800 merge (library-fill generate-index) touched no animation dir.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## SIT clips (settled: loader resolves to the Quaternius Sitting_Idle_Loop)

- 8 sit clips in the manifest:
  - quat-sit (settled, loader-resolved) — action `sit`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Sitting_Idle_Loop", frames 0-40. Verification: verified-direct-preview. Preview: `previews/sit.png`, 391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044`.
  - quat-sit-enter — Sitting_Enter, frames 0-31, preview `previews/b3-quat-Sitting_Enter.png` (392,763 B, md5 `41c1303f03d81eb2e35b836ad5e67603`), verified-direct-preview. Sit ENTRY (bending to sit), not the seated hold. Not the loader-resolved sit clip.
  - quat-sit-exit — Sitting_Exit, frames 0-24, preview `previews/b3-quat-Sitting_Exit.png` (391,050 B, md5 `d871814d175dc0461d7ed4628c179c57`), verified-direct-preview. Sit EXIT (rising from seated). Not the loader-resolved sit clip.
  - quat-talk-seated — Sitting_Talking_Loop, frames 0-70, preview `previews/b3-quat-Sitting_Talking_Loop.png` (390,408 B, md5 `da83037610ddfea160d4a25322257344`), verified-direct-preview. Seated talking (action talk-seated, separate vocabulary word). Not the loader-resolved sit clip.
  - cj-sit-13-05 — 13_05 (cape-jones motion), frames 1-4404, staged 3,335,785 B, md5 `a0da61a4` (first 8), preview `previews/b5-sit-1305-2501-side.png` (332,815 B, md5 `0d80b1223d095039c203291bd270aa94`), verified-direct-preview. CMU motion only; baked sit_idle.glb never pulled (RESTRICTED).
  - cj-sit-stand-13-01 — 13_01 (cape-jones motion), frames 1-2314, staged 1,747,390 B, md5 `d2dc1356` (first 8), preview `previews/b5-sitstand-1301-951-side.png` (336,021 B, md5 `d45fae451c07e3deb943f3d33e9ab249`), verified-direct-preview. CMU motion only; baked sit_stand.glb never pulled (RESTRICTED).
  - cj-sit-stand-13-29 — 13_29 (cape-jones motion), frames 1-4593, staged 3,450,144 B, md5 `09f3bec4` (first 8), preview `previews/b5-sitstand-1329-3951-side.png` (336,342 B, md5 `af57fe7f55ff8c25fc36d88d6de4acfd`), verified-direct-preview. CMU motion only; baked sit_stand.glb never pulled (RESTRICTED).
  - cj-sit-couch-113-15 — 113_15 (Sit in chair and get up), frames 1-239 (preview 106; seated hold ~71-150), staged 190,492 B, md5 `7c581567` (first 8), preview `previews/b6-sitcouch-11315-106-side.png` (335,395 B, md5 `3019183259b893c27bd6a7673acab420`), verified-joint-render. CMU motion only; no baked cape-jones GLB pulled.
- All 5 SIT staged files and all 8 SIT preview md5s reproduce the 2541 SIT run's values exactly (first 8 md5 + sizes match; full preview md5s match).

## Loader check (firsthand)

- Script: /tmp/wh_batch2548_land_loader_check.mts (2547 script + pendingReason sit), run with bun, EXIT 0.
- `playClip(m, "human-player", "sit")` => clip quat-sit, clip_name Sitting_Idle_Loop, frames 0-40, verification verified-direct-preview, preview previews/sit.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "sit")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header ("Total after batch 1073: 127 clips, 87 actions") and the 2547 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547.
- Spot checks match 2545/2546/2547 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, all eight SIT previews viewed)

- `previews/sit.png` (391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044`) — REPRODUCED exactly from the 2541 SIT run (eye `e2b5b39e`, not copied). Seen: orange mannequin seated, knees bent ~90°, hands resting on the thighs, feet flat on the ground plane, torso upright, head slightly bowed — a seated idle hold. Matches the manifest note exactly and the SIT label. Unambiguously a sit — not idle (seated, not neutral standing), not walk/run (seated in place, no stride), not attack-punch (no arm extended as a strike), not guard (no fists raised defensively). PASS.
- `previews/b3-quat-Sitting_Enter.png` (392,763 B, md5 `41c1303f03d81eb2e35b836ad5e67603`) — REPRODUCED exactly. Seen: orange mannequin bent forward, knees bent, hands forward/down — bending to sit, the transition into the seated hold. PASS — a sit entry, distinct from the held sit.
- `previews/b3-quat-Sitting_Exit.png` (391,050 B, md5 `d871814d175dc0461d7ed4628c179c57`) — REPRODUCED exactly. Seen: orange mannequin rising from seated — bent forward, knees bent, hands on thighs, hips midway up — the rise out of the seat. PASS — a sit exit, distinct from the held sit.
- `previews/b3-quat-Sitting_Talking_Loop.png` (390,408 B, md5 `da83037610ddfea160d4a25322257344`) — REPRODUCED exactly. Seen: orange mannequin seated, knees bent, hands gesturing forward — seated talking. PASS.
- `previews/b5-sit-1305-2501-side.png` (332,815 B, md5 `0d80b1223d095039c203291bd270aa94`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, seated hold — hips low, thigh horizontal forward, shin down, foot forward on the ground plane. PASS.
- `previews/b5-sitstand-1301-951-side.png` (336,021 B, md5 `d45fae451c07e3deb943f3d33e9ab249`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, mid-rise — knees bent, torso leaning forward, hips midway between perched and standing. PASS.
- `previews/b5-sitstand-1329-3951-side.png` (336,342 B, md5 `af57fe7f55ff8c25fc36d88d6de4acfd`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, seated hold — hips low, thigh horizontal forward, legs folded. The render's limbs overlap somewhat, but the seated hold reads: low hips, horizontal thigh, shin down. PASS.
- `previews/b6-sitcouch-11315-106-side.png` (335,395 B, md5 `3019183259b893c27bd6a7673acab420`) — REPRODUCED exactly. Seen: grey joint-render figure, side view, seated hold — hips low, thighs horizontal forward, shins vertical, feet on the ground plane, torso upright, arms forward resting. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2548-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2548-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2548-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2411 (2408 plain SUMMARY + 3 LAND) -> AFTER 2412 (2408 plain SUMMARY + 4 LAND). Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2548-LAND-SUMMARY.md is newer than 06:07 UTC).
- No check-only BATCH-2548-SUMMARY.md exists on home (event-54 record was /tmp-only, destroyed by reboot #49) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2549-2567 (19 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. SIT (quat-sit / Sitting_Idle_Loop, frames 0-40) verified firsthand end to end: upstream animation dirs identical (normalized vs 2546 + 2547 baselines) despite the western-heart head moving to a9840f02 (PR #1800 merge, no animation-dir impact; open PRs 48), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with sit resolving to the correct clip, pendingReason null, all eight SIT previews eye-checked PASS with md5s reproduced exactly from the 2541 run. Event-54 clearance verified firsthand (this run's probes 2548w FULL-OK, 5,500 B bulk rc=0); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2548-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2548_land_check_run.py
- /tmp/wh_batch2548_land_loader_check.mts + /tmp/wh_batch2548_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2548_land_fresh_upstream.json (md5 785853b36d3a9b7d4c705198e35bd3fc)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2548-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe-2548w-a.txt, ~/probe-2548w-a.txt, hidden_files/probe-2548w-a.txt, hidden_files/parent-bulk-2548w.txt

## Next

- Next batch: 2549 WALK (493rd home-landed / 522nd consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2549-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
