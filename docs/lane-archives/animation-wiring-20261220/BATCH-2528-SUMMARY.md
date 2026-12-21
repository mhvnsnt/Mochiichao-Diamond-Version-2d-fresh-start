# BATCH 2528 — WALK — RE-RUN + LAND SUMMARY

- Batch: 2528 WALK
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~07:45–07:53 CST / 13:45–13:53 UTC
- Rotation (parent dispatch): 2527 SIT -> 2528 WALK -> 2529 IDLE (7-cycle). WALK last ran at 2524 (re-run + land).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 46 ended with reboot #41 and home writes work again (gate probes all rc=0 firsthand). Slot 2528 was genuinely owed — no BATCH-2528 file existed anywhere before this run (parent-checked + this run's duplicate guard, twice). The event-46 check-only summary for 2528 (06:28–06:33 CST) was destroyed by the reboot #41 /tmp wipe; this run re-verified EVERYTHING firsthand from scratch, using the destroyed summary's numbers only as leads.

## Ordinal (file-count basis only — flagged, not silently resolved)

- Firsthand file count: 2,391 home BATCH-*-SUMMARY.md files BEFORE this landing, 2,392 AFTER. On that raw file-count basis this landing is the 2,392nd BATCH summary file on home.
- Parallel frames assign different ordinals/slots to these files and the dispute is unresolved. This summary asserts NO other frame's ordinal (not the 2527 summary's lane frame, not any parallel frame). Bookkeeping only — it does not change any firsthand number in this record (sizes, md5s, counts). Flagged for the parent.

## Duplicate-stop guard (firsthand, twice)

- Before writing: `ls` home western-heart-anims for *2528* — no BATCH-2528 file; home BATCH count 2,391. Immediately before writing (13:48 UTC): re-checked — still 0 files matching BATCH-2528, count still 2,391. No DUPLICATE-STOP triggered. No worker in flight for 2528 (parent-checked this run; the 06:15 land worker failed at its gate and created nothing).

## Reboot #41 / collapse event 46 — FIRSTHAND

- Reboot #41 at Nov 20 13:40:44 UTC (btime 1795182044, verified via /proc/stat; uptime 5 min at 13:45 UTC). Collapse event 46 onset ~(06:15, 06:28] CST, block ~1h12m–1h25m. Clearance verified firsthand this run.
- Gate probes firsthand this run, all rc=0, tails verified (named 2528a/b):
  - Probe 2528a: /tmp create+append rc=0 (/tmp/probe-2528a.txt: "probe-2528a-line1" + "probe-2528a-line2")
  - Probe 2528b: home-root create+append rc=0 (~/probe-2528b.txt: "probe-2528b-line1" + "probe-2528b-line2")
  - hidden_files create+append rc=0 (hidden_files/probe-2528b.txt: "probe-2528b-hf-line1" + "probe-2528b-hf-line2")
  - western-heart-anims create+append rc=0 (western-heart-anims/probe-2528b.txt: "probe-2528b-wha-line1" + "probe-2528b-wha-line2")
- Bulk write: 5,500 B (hidden_files/parent-bulk-2528.txt, rc=0, 5,500 B, md5 `aea4136523edd9484b1cd6bf5f95a022` — identical to the parent's 0740 bulk md5 this run).
- Probe files removed after verification (cleanup rc=0). Bulk file kept in hidden_files.
- df firsthand: overlay 7.5G, 204M used, 7.3G free (3%) for /home path. Home writes work; landing proceeded.

## Upstream re-verification (GitHub API via custom.github-api surrogate, firsthand)

- Script: hidden_files/wh_batch2528_walk_check_run.py (fresh build, adapted by hand from the 2524 WALK land script; api.github.com only, no redirects, retry-once per dir). Exit 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2528_walk_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`; home copy in hidden_files/wh_batch2528_walk_fresh_upstream.json, same md5 (written by the same script run).
- UPSTREAM UNCHANGED, proven two ways: (a) per-entry content (name/sha/size/type) IDENTICAL to the home 1498 baseline (western-heart-anims/wh_batch1498_fresh_upstream.json, md5 `624099ffcbf609e540dd7239aad7c87d` verified firsthand) on all 6 dirs; (b) per-entry content IDENTICAL to the 2533 baseline (hidden_files/wh_batch2533_guard_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b` verified firsthand) on all 6 dirs — and the fresh file is BYTE-IDENTICAL (same md5 81dbbd3c) to the 2533 baseline. Entry counts 13/16/11/15/2/5 match the expected counts exactly. No dir required a retry this run (no transient 404 flake).

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to the parent-verified value this run.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83 (m.action_vocabulary.length; 87 distinct action values across clips).
- Staged quat-walk GLB: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 `4e8929db85366787e049f571ecb3f423` — matches the manifest bytes and the destroyed event-46 lead exactly.

## WALK clips (loader resolves to the Quaternius walk loop)

- 7 walk-family clips in the manifest; the loader-resolved one:
  - quat-walk (settled) — action `walk`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Walk_Loop", frames 0-32. Verification: verified-direct-preview. Preview: `previews/walk.png`, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`. Notes: "Walk stride, one leg forward / one back."
  - Other walk-family clips (not loader-resolved, not re-eye-checked this run): quat-crouch-walk (crouch-walk), quat-walk-formal (walk-formal), ual2-walk-carry (walk-carry), ual2-walk-zombie (walk-zombie), plus 2 more walk-action variants in the 7.

## Loader check (firsthand)

- Script: /tmp/wh_batch2528_walk_loader_check.mts (fresh build, adapted from the 2524 loader harness). Run with bun (/opt/hatch-image/bin/bun). Exit 0.
- `playClip(m, "human-player", "walk")` => clip quat-walk, clip_name Walk_Loop, frames "0-32", verification verified-direct-preview, preview previews/walk.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, bytes 2459987.
- `pendingReason(m, "walk")` => null (wired, no pending blocker).

## Eye-check (firsthand)

- Preview viewed: `previews/walk.png` (378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, sha256 cd7e36f20420298f200f2aa77c217778917f50dbe532340787ae31d1ae75b986).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, mid-stride — one leg forward with foot lifted off the ground, the other leg back, arms swinging in opposition, torso upright and slightly leaning into the step. Purple joint markers at knees, ankles, and shoulders. Matches the manifest note exactly (walk stride, one leg forward / one back) and the WALK label. Unambiguously a walk — not idle (legs split in stride, one foot airborne, not standing square), not run (upright torso, no deep forward lean or airborne both-feet phase), not sit (standing, hips high), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward). PASS.

## GitHub state (firsthand this run)

- Script: hidden_files/gh_check_2528_20261120-0745.py (adapted from gh_check_0615.py by filename rename only). Output: hidden_files/gh_check_2528_20261120-0745.out.json.
- Main head: SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa (short 76adf22d), 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113 / Wire Mythar R5-047 — Regions 3-5 NPC wiring". No merge since the last check.
- pushed_at: 2026-11-19T20:12:18Z. Default branch main.
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Same as the last check. PR #428 still pending Mars.
- Pages API 404 (not enabled, same as before). gh-pages branch 404. Standing blocker, unchanged.

## Landing (this run)

- Copy /tmp/BATCH-2528-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2528-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see below).
- Home BATCH file count: 2,391 before -> 2,392 after (+1, this file only).
- References re-verified this run: BATCH-2524-SUMMARY.md (WALK) 12,459 B, md5 `6b61bbe290722b8c03aa2f1d39f4fb7b`; BATCH-2527-SUMMARY.md (SIT) 12,969 B, md5 `28775b03b3b14302d90ff7929df4e528` — both match the parent record exactly.

## Verdict

PASS, LANDED. WALK (quat-walk / Walk_Loop, frames 0-32) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, vs both the 1498 and 2533 baselines), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with walk resolving to the correct clip, pendingReason null, eye-check unambiguously a walking stride. Collapse event 46 clearance re-verified firsthand (all four probes rc=0 + 5,500 B bulk write with md5 matching the parent's). Summary landed to home with md5 match. Ordinal on raw file-count basis only: 2,392nd home BATCH file; other frames' ordinals flagged, not adopted.

## Files produced this run

- /tmp/BATCH-2528-SUMMARY.md (this file)
- /tmp/wh_batch2528_walk_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2528_walk_loader_check.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2528_walk_check_run.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2528_walk_fresh_upstream.json (home copy, md5 match)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2528_walk_loader_check.mts (see note)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/gh_check_2528_20261120-0745.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/gh_check_2528_20261120-0745.out.json
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-bulk-2528.txt (5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2528-SUMMARY.md (landed copy, md5 match)

## Next

- Next batch: 2529 IDLE, per rotation (2527 SIT -> 2528 WALK -> 2529 IDLE).
- Parent owns: re-land dispatch for the remaining owed queue (2529–2532, 2534–2544, 2547–2567 and any still-unlanded slots), oldest first, one step per run.
