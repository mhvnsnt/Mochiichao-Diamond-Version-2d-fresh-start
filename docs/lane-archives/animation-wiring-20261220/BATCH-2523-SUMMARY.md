# BATCH 2523 — SIT — RE-RUN + LAND SUMMARY

- Batch: 2523 SIT
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~05:50–06:00 CST / 11:50–12:00 UTC
- Rotation (parent dispatch): 2522 GUARD -> 2523 SIT -> 2524 WALK. SIT last ran at 2519 (event-36 record).
- Landing: 467th home-landed / 496th consecutive on the parent batch-number basis (425 + (2523-2481) = 467; 454 + 42 = 496).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand). The original event-44 2523 SIT check-only summary (5,613 B, md5 ebc77e9f per MEMORY.md event-44 entry) was destroyed in the reboot #40 /tmp wipe; this is a fresh re-run from sources, not a copy-back.

## Basis dispute (flagged, not silently re-numbered)

- The parent dispatch for this run instructs the batch-number basis: 2523 = 467th home-landed / 496th consecutive. This is consistent with the landed 2568 record: 2568 = 512th/541st on the same basis, and 512 - (2568-2523) = 467; 541 - 45 = 496.
- Two other figures exist and are NOT adopted: (a) the parallel-frame figures 469th/498th (flagged in the dispatch as a known dispute — the +1 drift from the documented 2516 double-slot overlap; see MEMORY.md event-36 notes (f)); (b) the MEMORY.md event-44 entry's file-count frame, which gives 2523 = 468th/497th. That frame counts one more landed slot than the batch-number basis; it conflicts with the landed 2568 anchor (it would imply 2568 = 513th/542nd, but the landed 2568 summary reads 512th/541st). This run uses the parent-instructed batch-number basis (467th/496th). The dispute is flagged for the parent, not resolved here.

## False duplicate-stop correction (parent-verified, applied this run)

- No 2523 worker was in flight (parent checked /tmp, home, and processes 11:50–11:52 UTC). This run checked correctly via FILES only: no /tmp/BATCH-2523-SUMMARY.md and no home copy existed before writing, and the only files named *2523* under mochiichao-work/ and hidden_files/ are the pre-authored 2523 scripts (gh_check_2523_sit.py, wh_batch2523_sit_*), old probe/bulk files, and unrelated decomp files (narc_2523.bin/png, struct_ov17_022523AC.h). No running 2523 worker process. No DUPLICATE-STOP triggered. This run's own agent-list entry is itself, not a parallel worker (per the 2568 lesson — a previous worker duplicate-stopped on exactly that mistake).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Reboot #40 at ~11:42:24 UTC (boot Nov 20 11:42, uptime 7 min at 11:50:08 UTC, verified firsthand via `who -b` + uptime). /tmp was WIPED: zero /tmp/BATCH-25* files remain; all event-44/45 check scripts destroyed.
- Collapse event 45 ENDED with reboot #40. Gate probes firsthand this run, all rc=0, no error text:
  - /tmp create rc=0 (/tmp/probe2523.txt: "probe-2523-tmp")
  - home-root create+append rc=0 (~/probe2523.txt: "probe-2523-a" + "append-2523-a")
  - hidden_files create+append rc=0 (hidden_files/probe2523.txt: "probe-2523-b" + "append-2523-b")
  - western-heart-anims create+append rc=0 (western-heart-anims/probe2523.txt: "probe-2523-c" + "append-2523-c")
- df firsthand: /home 150G, 112G used, 38G free (75%). Home writes work again; landing proceeded.
- Home is MISSING summaries 2523–2532 (10) + 2534–2544 (11) + 2547–2567 (21) = 42 batches (parent-verified). This run re-lands the OLDEST owed: 2523 SIT. The forward-rotation parent owns 2569 IDLE next — NOT this worker's task.

## Prior-batch verification (firsthand)

- Batch 2568 WALK was LANDED by the previous worker and verified firsthand this run by read-back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2568-SUMMARY.md, 11,908 B, md5 42aff521e28065e4b2dc3e1e8a253902 — matches its /tmp copy and the parent's record. 512th home-landed / 541st consecutive on the parent batch-number basis.
- Same boot as the parent's ~11:49–11:52 UTC gate probes (reboot #40). No new reboot during this run.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Scripts: /tmp/gh_check_2523_sit.py (copy of the pre-authored hidden_files script, read firsthand, EXIT 0) + /tmp/wh_batch2523_sit_land_check_run.py (fresh build in /tmp, adapted by hand from the pre-authored land_check_run.py; baseline corrected to the 1498 file — the pre-authored PREV list omitted it). No credentials in commands/logs. No blanket-sed renames (checked by hand).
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
- Fresh upstream JSON: /tmp/wh_batch2523_sit_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`; home copy in hidden_files/wh_batch2523_sit_land_fresh_upstream.json, same md5 (copy rc=0).
- UPSTREAM UNCHANGED, proven two ways: (a) per-entry content (name/sha/size/type) IDENTICAL to the home 1498 baseline (western-heart-anims/wh_batch1498_fresh_upstream.json, md5 624099ff verified firsthand) on all 6 dirs; (b) the fresh file is BYTE-IDENTICAL (cmp clean, same md5 81dbbd3c) to the 2533 home record. Entry counts 13/16/11/15/2/5 match the expected counts exactly.
- MD5 NOTE: this run's fresh JSON md5 is 81dbbd3c, NOT the 2568 run's 624099ff. That is a RECORD-FORMAT difference, not an upstream change: this run's script uses the pre-authored serialization (indent=1, sort_keys=True, sorted 4-field entries), which reproduces the 2501–2546 series' 81dbbd3c exactly — byte-identical to the 2533 record. The 2568 script used a different serialization that yields 624099ff from the same live data (its 8-variant attempt did not try this exact combination). Entry-level identity against BOTH baselines (1498 and 2533) settles it: no upstream entry changed.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (sit source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2568 record exactly.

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

- Scripts: /tmp/wh_batch2523_sit_land_loader_check.mts (fresh, EXIT 0) + /tmp/wh_batch2523_sit_land_loader_check_pre.mts (copy of the pre-authored loader script, EXIT 0, full-JSON output). Run with bun (/opt/hatch-image/bin/bun). Note: playClip returns {path, clip} — the fresh script's first pass read c.id/c.clip_name directly and got undefined; the pre-authored full-JSON output gives the correct shape, and all values below come from that output.
- `playClip(m, "human-player", "sit")` => clip quat-sit, clip_name Sitting_Idle_Loop, frames 0-40, verification verified-direct-preview, preview previews/sit.png.
- `pendingReason(m, "sit")` => null (wired, no pending blocker).
- Spot checks match 2568 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); intro => null (has pending reason, 1687 chars); attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/sit.png` (640x640, 391,031 B, md5 `e2b5b39e92410ad78d3176a8ed98d044` — matches the expected value and the 2485/2492/2499 SIT records).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, seated — torso upright and slightly bowed forward, head bowed down, both thighs horizontal forward with knees bent ~90°, shins vertical, feet flat on the floor (orange shoes with white toe caps), both hands resting on the knees/thighs (pale mitten-like hands on the knees). Purple joint markers at knees, ankles, and shoulders. Matches the manifest note exactly (seated, knees bent, hands on thighs) and the SIT label. Unambiguously a sit — not idle (hips low, thighs horizontal, seated, not standing), not walk/run (both feet planted flat, seated, no stride), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward). PASS.

## Sprite-run record for batch 2523 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2523 exists anywhere checked: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2523". The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (firsthand this run)

- curl ~11:57 UTC: HTTP 503, 95 bytes, {"error":"usage_exceeded","message":"Usage exceeded"} — Netlify site paused on usage limits (flapped from the 2568 run's 404 "Site not found"). Standing blocker, unchanged in substance; upgrade/wait/credits is Mars's call. No JS bundle filename exists to compare; no Pages build is claimed.

## Landing (this run)

- Copy /tmp/BATCH-2523-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2523-SUMMARY.md, rc=0, md5 match (verified after copy by read-back).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2524–2532 (9) + 2534–2544 (11) + 2547–2567 (21) = 41 batches after this landing. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. SIT (quat-sit / Sitting_Idle_Loop, frames 0-40) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, vs both the 1498 and 2533 baselines), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with sit resolving to the correct clip, pendingReason null, eye-check unambiguously a seated pose. Collapse event 45 clearance re-verified firsthand (all four home probes rc=0); summary landed to home with md5 match. 467th home-landed / 496th consecutive (parent batch-number basis; parallel-frame 469th/498th and MEMORY.md file-count-frame 468th/497th flagged, not adopted — see Basis dispute).

## Files produced this run

- /tmp/BATCH-2523-SUMMARY.md (this file)
- /tmp/wh_batch2523_sit_land_check_run.py
- /tmp/wh_batch2523_sit_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2523_sit_land_loader_check.mts
- /tmp/wh_batch2523_sit_land_loader_check_pre.mts
- /tmp/gh_check_2523_sit.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2523_sit_land_fresh_upstream.json (home copy, md5 match)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2523-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe2523.txt, ~/probe2523.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe2523.txt, ~/workspace/mochiichao-work/western-heart-anims/probe2523.txt

## Next

- Next batch: 2524 WALK (468th home-landed / 497th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2524–2532, 2534–2544, 2547–2567 — 41 batches owed), oldest first, one step per run. Forward rotation owns 2569 IDLE next — not this worker.
