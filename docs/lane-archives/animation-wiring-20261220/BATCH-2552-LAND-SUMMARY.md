# BATCH 2552 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2552 ATTACK-PUNCH
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 05:11–05:14 CST / 11:11–11:14 UTC
- Rotation (parent dispatch): 2546 DANCE -> 2547 GUARD -> 2548 SIT -> 2549 WALK -> 2550 IDLE -> 2551 RUN -> 2552 ATTACK-PUNCH (settled rotation DANCE→GUARD→SIT→WALK→IDLE→RUN→ATTACK-PUNCH, repeating)
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 496th home-landed / 525th consecutive on the parent batch-number basis (2551 RUN landed 495th/524th; +1 batch = 496th/525th). Known +1 basis dispute (2533-derived 496th/525th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently — frames preserved, not merged.
- Landing filename: BATCH-2552-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2552-SUMMARY.md exists on home — the event-55 check-only record for 2552 was /tmp-only and was destroyed by reboot #50. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 55 CLEARED via VM reboot #50 (boot Nov 21 11:08 UTC; onset (03:18:56, 03:48:13] CST). Boot still 11:08 UTC at gate time and at landing time (who -b, uptime 4 min at 11:12 UTC — no new reboot, no collapse onset in this run). /tmp at run start held only the parent's post-reboot gate/pages files (gate-2605a.txt, pages-check-2605.txt) plus ui-art check files — no event-55 check-only records survived, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- Parent gate probes 2605a (home-root) + 2605b (goal hidden_files) FULL-OK ~05:10 CST (creates + appends rc=0, tails verified; 5,500 B bulk write rc=0, md5 `23350b3e` per dispatch).
- This run's gate probes 2552 FULL-OK 11:11:16 UTC: home-root create rc=0, home-root append rc=0, lane-home (western-heart-anims) create rc=0, lane-home append rc=0, /tmp create rc=0, /tmp append rc=0 (probe files ~/probe-2552a.txt, lane-home probe-2552b.txt, /tmp/probe-2552c.txt; tails verified on all three paths). 5,500 B bulk write OK (lane-home parent-bulk-2552.txt, 5,500 B, md5 `4d7369bf`, rc=0 — same 'X'*5500 fill as the 2545 run's bulk md5; the parent's 2605 bulk md5 `23350b3e` is a different fill, both rc=0). Disk 76% / 37G free.
- Prior 2551 RUN landed 06:30 UTC (BATCH-2551-LAND-SUMMARY.md) before this run started; no parallel worker in flight for 2552.

## Duplicate check

- Before start: BATCH-2552-LAND-SUMMARY.md absent; BATCH-2552-SUMMARY.md absent (no check-only file on home for 2552 at all).
- Re-checked immediately before landing (~11:12 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2415. No parallel worker in flight for 2552. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2552_land_check_run.py (2545 script with batch numbers substituted; baselines 2551 + 2545-land), rc=0 for the fetch portion. No credentials in commands/logs (auth via the connector helper's surrogate mechanism). One script bug hit firsthand and worked around in-run: the diff block assumed the 2551 JSON was the raw dirs dict, but the 2551 file is a wrapper ({dirs, head_sha, head_date, head_message, open_pr_count, open_prs}); the comparison was re-run by hand against b['dirs'] — result below. The fetch + write portion completed before the crash (fresh JSON written, md5 printed).
- Western-heart main head CHANGED since the 2551 run: bcafff1ac891780b6ec92574de1996a80a22902c -> 38b0dba3911ad2db375c902ea6d6593955b5b1bb (2026-11-21T08:25:59Z, "Merge pull request #1813 from mhvnsnt/lane-e-phase2-docs"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Merges since 2551: #1809 merged 06:30:27Z (Lane E: wire real T7 clip anim_refs for 111 already-playing moves), #1807 merged 07:34:19Z (Lane X1: King T3 pack re-baked onto shipped pantera.glb), #1813 merged 08:26:00Z (Lane E Phase 2 docs close-out). New open PRs: #1810 (Vendor Dantarion sf4tools), #1811 (SFxT teardown hunt record), #1812 (USFIV teardown hunt record).
- Open PRs (western-heart): 48 — [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1802, 1803, 1806, 1810, 1811, 1812] — 47 -> 48: #1807 + #1809 merged out, #1810/#1811/#1812/#1813 opened, #1813 merged. Arithmetic checks (47 - 2 + 4 - 1 = 48).
- Game repo (context only, verified firsthand this run): fresh-start main sha 76adf22da68cbbcc081406d88465a8e1ec7d85aa — still 76adf22d (PR #427 merge). No game-repo change.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2552_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`, 8,196 B. Normalized comparison (name/sha/size/type per entry) vs 2551 (via its `dirs` key) AND vs the 2545-land raw JSON: ALL 6 DIRS IDENTICAL vs both. The three merges (#1807, #1809, #1813) have NO animation-dir impact. Fresh JSON md5 `81dbbd3c` reproduces the 2545 expected value exactly.
- Pages: not re-curled this run (parent's 404 check at 11:10 UTC stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548/2549/2550/2551. NO manifest edit made (no value provably wrong).
- Manifest counts (m.counts): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0, byte mismatches 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.
- Staged glTF on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423` (first 8 `4e8929db`) — matches manifest bytes and the 2545/2551 values.

## ATTACK-PUNCH clips (settled: loader resolves to the Quaternius Punch_Jab)

- Attack-punch family in manifest: 10 clips (quat-attack-punch, cmu-attack-punch-14-01, cmu-attack-punch-144-20, cmu-attack-punch-144-13, fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10, cmu-attack-punch-143-23, cmu-attack-punch-135-09, quat-attack-punch-cross).
- Settled clip quat-attack-punch: Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png, license CC0 1.0 (Quaternius Universal Animation Library). Staged 2,459,987 B (matches manifest bytes), md5 `4e8929db` (first 8).
- quat-attack-punch-cross: Punch_Cross, frames 0-24, verification verified-direct-preview, preview previews/b3-quat-Punch_Cross.png (381,002 B, md5 `d622a3cc78bf818cbfb046ac2beef7de`), same staged glTF. playClip for "attack-punch-cross" returns null (no such action word in the vocabulary — cross is a clip variant, not a resolved action; same as 2545).
- The settled attack-punch preview md5 `9060908c` reproduces the event-55 check-only record's eye value for 2552 ATTACK-PUNCH exactly (first 8 md5; full md5 verified this run) and the 2545 AP baseline exactly — reproduced from sources, not copied back.

## Loader check (firsthand)

- Script: /tmp/wh_batch2552_land_loader_check.mts (2545 script reused as-is) + /tmp/wh_batch2552_land_loader_spotcheck.mts (2545 spotcheck, reads r.clip correctly), run with bun, BOTH EXIT 0.
- `playClip(m, "human-player", "attack-punch")` => clip quat-attack-punch, clip_name Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "attack-punch")` => null (wired, no pending blocker).
- `playClip(m, "human-player", "attack-punch-cross")` => null (expected — no such action word; see above).
- Vocabulary, resolved firsthand: listActions(m, "human-player") = 87, manifest action_vocabulary.length = 83. Both are correct under their own definitions — the loader header's "Total after batch 1073: 127 clips, 87 actions" is the distinct-clip-action count (87), while the manifest's action_vocabulary list (83) holds 3 template entries (attack-<name>, intro, reaction-<name>) and lacks 7 concrete words (attack-punch, attack-karate-kick, attack-block, attack-mixed, attack-front-kick, reaction-anger, reaction-laugh). This reconciles the 2551 run's 87 with the 2545 run's 83 — no manifest change, no loader change, just two measures. (Checked with /tmp/wh_batch2552_vocab.mts, exit 0.)
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548/2549/2550/2551.
- `pendingReason(m, "intro")` => the long recorded reason (intro stays unwired, no segment invented).
- Spot checks match 2545/2551 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.
- NOTE (known artifact, documented in 2545): the pre-existing loader check's spot-check lines print "undefined" because they read r.id on a {path, clip} result — the loader itself is fine; the spotcheck script reads r.clip and prints the correct values above.

## Eye-check (firsthand, both ATTACK-PUNCH previews viewed)

- `previews/attack-punch-quaternius.png` (378,725 B, md5 `9060908c6e8981d004c52834b6462d5e`) — REPRODUCED exactly from the 2545 AP baseline and the event-55 check-only eye value (md5 `9060908c`, not copied). Seen: orange Quaternius mannequin (purple joint accents), frame 12 of 20: boxing guard, both fists raised at face/chest, elbows tucked, torso turned, feet in a staggered fighting stance, one fist extended forward ahead of the body. Unambiguously a punch mid-extension: not idle (arms would hang/relax), not guard (both fists would stay at the face, no forward extension), not walk/run (legs would be mid-stride, arms swinging), not sit (seated), not kick (no leg raised/extended). PASS.
- `previews/attack-punch.png` (350,582 B, md5 `538fcd1ef664e4c1f35312a810255c8a`) — REPRODUCED exactly from the 2545 AP baseline. Seen: grey FK stick figure in a staggered boxing stance: one arm fully extended horizontally forward at shoulder height, the other arm bent with hand tucked at chest/face, legs wide in a fighting stance. Unambiguously a punch: not idle, guard, walk, run, sit, or kick. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2552-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2552-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2552-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2415 -> AFTER 2416. Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2552-LAND-SUMMARY.md is newer than 11:11 UTC).
- No check-only BATCH-2552-SUMMARY.md exists on home (event-55 record was /tmp-only, destroyed by reboot #50) — nothing left untouched to verify.
- Still owed (re-land queue, NOT re-run by this run): home is missing summaries 2553-2567 (15 batches). Parent owns re-land dispatch, oldest first, one step per run.

## Verdict

LAND PASS. ATTACK-PUNCH (quat-attack-punch / Punch_Jab, frames 0-20) verified firsthand end to end: upstream animation dirs identical (normalized vs 2551 and vs 2545-land) despite the western-heart head moving to 38b0dba3 (PRs #1807, #1809, #1813 merged, no animation-dir impact; open PRs 47 -> 48), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with attack-punch resolving to the correct clip, pendingReason null, both ATTACK-PUNCH previews eye-checked PASS with md5s reproduced exactly (settled attack-punch-quaternius.png md5 `9060908c` matches the event-55 check-only eye value and the 2545 AP baseline). Event-55 clearance verified firsthand (this run's probes 2552 FULL-OK); summary landed to home with md5 match. Vocab 83 vs 87 reconciled firsthand (two measures, both correct).

## Files produced this run

- /tmp/BATCH-2552-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2552_land_check_run.py
- /tmp/wh_batch2552_land_loader_check.mts + /tmp/wh_batch2552_land_loader_check.log
- /tmp/wh_batch2552_land_loader_spotcheck.mts + /tmp/wh_batch2552_land_loader_spotcheck.log
- /tmp/wh_batch2552_vocab.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2552_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- ~/workspace/mochiichao-work/western-heart-anims/parent-bulk-2552.txt (5,500 B, md5 4d7369bf)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2552-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: ~/probe-2552a.txt, lane-home probe-2552b.txt, /tmp/probe-2552c.txt

## Next

- Next batch: 2553 DANCE (497th home-landed / 526th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2553-2567 next), oldest first, one step per run.
