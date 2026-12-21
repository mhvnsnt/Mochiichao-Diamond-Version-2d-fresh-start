# BATCH 2555 — SIT — LAND SUMMARY

- Batch: 2555 SIT
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 05:25–05:27 CST / 11:25–11:27 UTC
- Rotation (parent dispatch): 2548 SIT -> 2549 WALK -> 2550 IDLE -> 2551 RUN -> 2552 ATTACK-PUNCH -> 2553 DANCE -> 2554 GUARD -> 2555 SIT
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 499th home-landed / 528th consecutive on the parent batch-number basis (2554 GUARD landed 498th/527th; +1 batch = 499th/528th). Known +1 basis dispute (2533-derived 500th/529th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently — frames preserved, not merged.
- Landing filename: BATCH-2555-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2555-SUMMARY.md exists on home — the event-54 check-only record for 2555 was /tmp-only and was destroyed by reboot #49, and any event-55 /tmp record by reboot #50. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 55 CLEARED via VM reboot #50 (boot Nov 21 11:08:36 UTC; prior boot Nov 21 05:47 UTC, reboot #49). Uptime 17 min at run start, no new collapse. /tmp held only the 2552/2553/2554 land-run staging summaries at run start — reboots destroyed all event-54/event-55 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2555 FULL-OK ~05:25 CST: home-root create rc=0, home-root append rc=0 (probe file ~/probe-2555a.txt, tail verified); goal hidden_files create rc=0, hidden_files append rc=0 (probe file hidden_files/probe-2555b.txt, tail verified); 5,500 B bulk write hidden_files/worker-bulk-2555.txt rc=0, 5,500 B exact. Parent's own gate probes 2555a/b FULL-OK ~05:25 CST + parent 5,500 B bulk write hidden_files/parent-bulk-2555.txt rc=0, md5 `23350b3e` — verified present on disk by this worker. Disk 76% / 37G free.
- GATE NOTE: the first probe-2555b attempt targeted `~/workspace/mochiichao-work/western-heart-anims/hidden_files/` — that directory does NOT exist under the lane (no such directory, NOT a quota failure). The probe was run instead against the goal hidden_files path (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`), the path prior land runs used, rc=0. No EDQUOT anywhere; home-root probe passed throughout.
- Prior 2554 GUARD landed before this run started (BATCH-2554-LAND-SUMMARY.md present); no parallel worker in flight for 2555.

## Duplicate check

- Before start: BATCH-2555-LAND-SUMMARY.md absent; BATCH-2555-SUMMARY.md absent (no check-only file on home for 2555 at all).
- Re-checked immediately before landing (~11:27 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2418. No parallel worker in flight for 2555. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2555_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head CHANGED since the 2554 run: was 21e301c5c5948bf4010bf5d151fbe1130ff25b60 (2026-11-21T11:22:19Z), now e82d76bfec7a771407daa7ad07bbe6b971ed9ad1 (2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 43 — [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803] — vs 2554's 44: PR #1812 merged (it was in the 2554 list). The head change is the #1812 merge, a docs-only record.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2555_land_fresh_upstream.json, md5 `4bb24bef`, 65,644 B. Normalized comparison (name/sha/size/type per entry) vs the 2554 baseline: ALL 6 DIRS IDENTICAL. No upstream animation change — the #1812 merge touched no animation dir.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## SIT clips (settled: loader resolves to the Quaternius Sitting_Idle_Loop)

- 8 sit clips in the manifest:
  - quat-sit (settled, loader-resolved) — action `sit`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Sitting_Idle_Loop", frames 0-40. Verification: verified-direct-preview. Preview: `previews/sit.png`, 391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044`.
  - quat-sit-enter — Sitting_Enter, frames 0-31, preview `previews/b3-quat-Sitting_Enter.png` (392,763 B, md5 `41c1303f03d81eb2e35b836ad5e67603`), verified-direct-preview. Sit ENTRY (bending to sit), not the seated hold. Not the loader-resolved sit clip.
  - quat-sit-exit — Sitting_Exit, frames 0-24, preview `previews/b3-quat-Sitting_Exit.png` (391,050 B, md5 `d871814d175dc0461d7ed4628c179c57`), verified-direct-preview. Sit EXIT (rising from seated). Not the loader-resolved sit clip.
  - quat-talk-seated — Sitting_Talking_Loop, frames 0-70, preview `previews/b3-quat-Sitting_Talking_Loop.png` (390,408 B, md5 `da83037610ddfea160d4a25322257344`), verified-direct-preview. Seated talking (manifest action `talk`, separate vocabulary word — the 2548 summary's "talk-seated" wording was imprecise; the clip id is quat-talk-seated). Not the loader-resolved sit clip.
  - cj-sit-13-05 — 13_05 (cape-jones motion), frames 1-4404, staged 3,335,785 B, md5 `a0da61a4` (first 8), preview `previews/b5-sit-1305-2501-side.png` (332,815 B, md5 `0d80b1223d095039c203291bd270aa94`), verified-direct-preview. CMU motion only; baked sit_idle.glb never pulled (RESTRICTED).
  - cj-sit-stand-13-01 — 13_01 (cape-jones motion), frames 1-2314, staged 1,747,390 B, md5 `d2dc1356` (first 8), preview `previews/b5-sitstand-1301-951-side.png` (336,021 B, md5 `d45fae451c07e3deb943f3d33e9ab249`), verified-direct-preview. CMU motion only; baked sit_stand.glb never pulled (RESTRICTED).
  - cj-sit-stand-13-29 — 13_29 (cape-jones motion), frames 1-4593, staged 3,450,144 B, md5 `09f3bec4` (first 8), preview `previews/b5-sitstand-1329-3951-side.png` (336,342 B, md5 `af57fe7f55ff8c25fc36d88d6de4acfd`), verified-direct-preview. CMU motion only; baked sit_stand.glb never pulled (RESTRICTED).
  - cj-sit-couch-113-15 — 113_15 (Sit in chair and get up), frames 1-239 (preview 106; seated hold ~71-150), staged 190,492 B, md5 `7c581567` (first 8), preview `previews/b6-sitcouch-11315-106-side.png` (335,395 B, md5 `3019183259b893c27bd6a7673acab420`), verified-joint-render. CMU motion only; no baked cape-jones GLB pulled.
- All 5 SIT staged files and all 8 SIT preview md5s reproduce the 2541 SIT run's values exactly (first 8 md5 + sizes match; full preview md5s match).

## Loader check (firsthand)

- Script: /tmp/wh_batch2555_land_loader_check.mts (2548 script recreated — /tmp was wiped by reboot #50 — plus pendingReason sit), run with bun, EXIT 0.
- `playClip(m, "human-player", "sit")` => clip quat-sit, clip_name Sitting_Idle_Loop, frames 0-40, verification verified-direct-preview, preview previews/sit.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "sit")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header and the 2548 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548.
- Spot checks match 2548 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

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

- Copy /tmp/BATCH-2555-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2555-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2555-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2418 (2408 plain SUMMARY + 10 LAND) -> AFTER 2419 (2408 plain SUMMARY + 11 LAND). Net +1 = this landing only; no concurrent landing during the run.
- No check-only BATCH-2555-SUMMARY.md exists on home (event-54/event-55 records were /tmp-only, destroyed by reboots #49/#50) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2556-2567 (12 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. SIT (quat-sit / Sitting_Idle_Loop, frames 0-40) verified firsthand end to end: upstream animation dirs identical (normalized vs 2554 baseline) despite the western-heart head moving to e82d76bf (PR #1812 merge, docs-only, no animation-dir impact; open PRs 43), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with sit resolving to the correct clip, pendingReason null, all eight SIT previews eye-checked PASS with md5s reproduced exactly from the 2541 run. Event-55 clearance verified firsthand (this run's probes 2555 FULL-OK, 5,500 B bulk rc=0); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2555-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2555_land_check_run.py
- /tmp/wh_batch2555_land_loader_check.mts + /tmp/wh_batch2555_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2555_land_fresh_upstream.json (md5 4bb24bef)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2555-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: ~/probe-2555a.txt, hidden_files/probe-2555b.txt, hidden_files/worker-bulk-2555.txt

## Next

- Next batch: 2556 RUN (500th home-landed / 529th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2556-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
