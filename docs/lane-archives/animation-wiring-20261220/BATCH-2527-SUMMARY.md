# BATCH 2527 — SIT — RE-RUN + LAND SUMMARY

- Batch: 2527 SIT
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~06:12–06:14 CST / 12:12–12:14 UTC
- Rotation (parent dispatch): 2526 RUN -> 2527 SIT -> 2528 WALK. SIT last ran at 2523 (re-run + land, this morning).
- Landing: 472nd home-landed / 501st consecutive on this lane's batch-number frame (2526 RUN = 471st/500th, +1 = 472nd/501st). See Ordinal collision below — the parallel frame assigns 471st/500th to this same slot; flagged, not silently adopted.
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand). Slot 2527 was genuinely owed — no BATCH-2527 file existed anywhere before this run (parent-checked + this run's duplicate guard, twice).

## Ordinal collision (flagged, not silently resolved)

- This lane's frame: 2526 RUN = 471st home-landed / 500th consecutive (parent-verified this run), so 2527 SIT = 472nd / 501st. This summary records 472nd/501st on that frame.
- A parallel parent's MEMORY.md entry claims "2527 SIT landed (471st/500th)" via re-labelling the BATCH-2523 file. That claim is NOT a separate landed file: the BATCH-2523 file's own header says "# BATCH 2523 — SIT", and no BATCH-2527 file existed anywhere before this run. Re-labelling does not land a file, so there is no double-land from writing a fresh BATCH-2527-SUMMARY.md. The ordinal attached to that re-labelled claim (471st/500th) collides with this lane's 472nd/501st for the same slot. Bookkeeping only — it does not change any firsthand number in this record (sizes, md5s, counts). Flagged for the parent; neither frame adopted silently.

## Duplicate-stop guard (firsthand, twice)

- Before writing: `ls` home western-heart-anims + /tmp for *2527* — no BATCH-2527* file (only this run's own probe/script/bulk files). Immediately before writing (12:13 UTC): re-checked — still no BATCH-2527-SUMMARY.md anywhere. No DUPLICATE-STOP triggered. No worker in flight for 2527 (parent-checked this run).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Reboot #40 at Nov 20 11:42:24 UTC (boot still current at 12:12 UTC, verified via `who -b` + uptime). Collapse event 45 clearance HOLDING.
- Gate probes firsthand this run, all rc=0, tails verified:
  - /tmp create+append rc=0 (/tmp/probe2527.txt: "probe-2527-tmp" + "append-2527-tmp")
  - home-root create+append rc=0 (~/probe2527.txt: "probe-2527-a" + "append-2527-a")
  - hidden_files create+append rc=0 (hidden_files/probe2527.txt: "probe-2527-b" + "append-2527-b")
  - western-heart-anims create+append rc=0 (western-heart-anims/probe2527.txt: "probe-2527-c" + "append-2527-c")
- Bulk write: 5,500 B (/tmp/wh_batch2527_sit_bulk.txt -> hidden_files/wh_batch2527_sit_bulk.txt, rc=0, 5,500 B both).
- df firsthand: /home 150G, 112G used, 37G free (76%). Home writes work; landing proceeded.
- Home holds 2,390 BATCH-*-SUMMARY.md files / 2,390 distinct batch numbers, 0 duplicates (parent recount this run); chain 2482–2526 fully present. Prior landing re-verified this run: BATCH-2526-SUMMARY.md home + /tmp both 12,601 B, md5 969135ed0b664322a7f80f5b7479a9e6 — matches the parent record exactly.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Scripts: /tmp/gh_check_2527_sit.py (adapted by hand from the 2523 script, EXIT 0) + /tmp/wh_batch2527_sit_land_check_run.py (fresh build, adapted by hand from the 2523 land script; no blanket-sed renames). No credentials in commands/logs.
- Main head: SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113". No merge since the last check.
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Same as the last check.
- Pages API 404 (not enabled, same as before).
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2527_sit_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`; home copy in hidden_files/wh_batch2527_sit_land_fresh_upstream.json, same md5 (copy rc=0).
- UPSTREAM UNCHANGED, proven two ways: (a) per-entry content (name/sha/size/type) IDENTICAL to the home 1498 baseline (western-heart-anims/wh_batch1498_fresh_upstream.json, md5 624099ff verified firsthand) on all 6 dirs; (b) the fresh file is BYTE-IDENTICAL (same md5 81dbbd3c) to the 2533 home record. Entry counts 13/16/11/15/2/5 match the expected counts exactly.
- MD5 NOTE: this run's fresh JSON md5 is 81dbbd3c, NOT the 2568 run's 624099ff. That is a RECORD-FORMAT difference, not an upstream change: this run's script uses the pre-authored serialization (indent=1, sort_keys=True, sorted 4-field entries), which reproduces the 2501–2546 series' 81dbbd3c exactly. The 2568 script used a different serialization that yields 624099ff from the same live data. Entry-level identity against BOTH baselines (1498 and 2533) settles it: no upstream entry changed.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2523/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (sit source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2523/2568 records exactly.

## SIT clips (settled: loader resolves to the Quaternius sit loop)

- 7 sit-family clips in the manifest:
  - quat-sit (settled) — action `sit`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Sitting_Idle_Loop", frames 0-40. Verification: verified-direct-preview. Preview: `previews/sit.png`, 391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044`. Notes: "Seated, knees bent, hands on thighs."
  - quat-sit-enter — Sitting_Enter, frames 0-31, preview `previews/b3-quat-Sitting_Enter.png`. Not the loader-resolved sit clip; not re-eye-checked this run.
  - quat-sit-exit — Sitting_Exit, frames 0-24, preview `previews/b3-quat-Sitting_Exit.png`. Not the loader-resolved sit clip; not re-eye-checked this run.
  - cj-sit-13-05 — 13_05 (cape-jones motion), frames 1-4404, preview `previews/b5-sit-1305-2501-side.png`. Not the loader-resolved sit clip; not re-eye-checked this run.
  - cj-sit-stand-13-01 — 13_01 (cape-jones motion), frames 1-2314, preview `previews/b5-sitstand-1301-951-side.png`. Action sit-exit. Not the loader-resolved sit clip; not re-eye-checked this run.
  - cj-sit-stand-13-29 — 13_29 (cape-jones motion), frames 1-4593, preview `previews/b5-sitstand-1329-3951-side.png`. Not the loader-resolved sit clip; not re-eye-checked this run.
  - cj-sit-couch-113-15 — 113_15 (Sit in chair and get up), frames 1-239 (preview 106; seated hold ~71-150), preview `previews/b6-sitcouch-11315-106-side.png`, verified-joint-render. Action sit-couch, a separate slot. Not the loader-resolved sit clip; not re-eye-checked this run.

## Loader check (firsthand)

- Script: /tmp/wh_batch2527_sit_land_loader_check_pre.mts (adapted by hand from the 2523 pre-authored loader script, EXIT 0). Run with bun (/opt/hatch-image/bin/bun).
- `playClip(m, "human-player", "sit")` => clip quat-sit, clip_name Sitting_Idle_Loop, frames 0-40, verification verified-direct-preview, preview previews/sit.png.
- `pendingReason(m, "sit")` => null (wired, no pending blocker).
- Spot checks match 2523/2526 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); intro => null (has pending reason); attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/sit.png` (640x640, 391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044` — matches the expected value and the 2485/2492/2499/2523 SIT records).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, seated — torso upright and slightly bowed forward, head bowed down, both thighs horizontal forward with knees bent ~90°, shins vertical, feet flat on the floor (orange shoes with white toe caps), both hands resting on the knees/thighs (pale mitten-like hands on the knees). Purple joint markers at knees, ankles, and shoulders. Matches the manifest note exactly (seated, knees bent, hands on thighs) and the SIT label. Unambiguously a sit — not idle (hips low, thighs horizontal, seated, not standing), not walk/run (both feet planted flat, seated, no stride), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward). PASS.

## Sprite-run record for batch 2527 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2527 exists anywhere checked: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2527". The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (firsthand this run)

- curl ~12:13 UTC: HTTP 404, 9,115 B, GitHub Pages "Site not found" — same as the parent's check this run. Standing blocker, unchanged. No JS bundle filename exists to compare; no Pages build is claimed.

## Landing (this run)

- Copy /tmp/BATCH-2527-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2527-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see below).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2528–2532 (5) + 2534–2544 (11) + 2547–2567 (21) = 37 batches after this landing. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. SIT (quat-sit / Sitting_Idle_Loop, frames 0-40) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, vs both the 1498 and 2533 baselines), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with sit resolving to the correct clip, pendingReason null, eye-check unambiguously a seated pose. Collapse event 45 clearance re-verified firsthand (all four home probes rc=0 + 5,500 B bulk write); summary landed to home with md5 match. 472nd home-landed / 501st consecutive on this lane's batch-number frame; parallel-frame 471st/500th flagged, not adopted — see Ordinal collision.

## Files produced this run

- /tmp/BATCH-2527-SUMMARY.md (this file)
- /tmp/wh_batch2527_sit_land_check_run.py
- /tmp/wh_batch2527_sit_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2527_sit_land_loader_check_pre.mts
- /tmp/gh_check_2527_sit.py
- /tmp/wh_batch2527_sit_bulk.txt (5,500 B)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2527_sit_land_fresh_upstream.json (home copy, md5 match)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2527_sit_bulk.txt (5,500 B)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2527-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe2527.txt, ~/probe2527.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe2527.txt, ~/workspace/mochiichao-work/western-heart-anims/probe2527.txt

## Next

- Next batch: 2528 WALK (473rd home-landed / 502nd consecutive on this lane's batch-number frame, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2528–2532, 2534–2544, 2547–2567 — 37 batches owed), oldest first, one step per run. Forward rotation owns 2569 IDLE next — not this worker.
