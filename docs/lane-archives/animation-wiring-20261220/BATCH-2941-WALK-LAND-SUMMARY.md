# BATCH 2941 WALK - LAND SUMMARY (local staging verification)
Date: 2026-12-05 09:07 CST scheduled run (job mochiichao-animation-wiring-continue, worker tag run0907w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2940 GUARD -> 2941 WALK (this batch) -> next 2942 RUN.
- Pivot note: this run first verified batch 2940 GUARD end to end (gate probes, upstream fetch, loader, eye-checks, manifest — all firsthand, all matching the 2936 GUARD baseline). At the land write, BATCH-2940-GUARD-LAND-SUMMARY.md already existed (11,625 B, md5 dc770057b34d377f8f53d43d01a8b7b4, landed by parallel autonomous-continue worker run0905w at 2026-12-05T15:08Z). The write was refused (read-first guard); no overwrite made. This run read that file in full and confirmed it matches its own independent 2940 findings exactly (upstream md5 624099ff..., loader output md5 4f7c7407..., eye-check sizes/md5s). This run then pivoted to the next batch, 2941 WALK, and landed it below.
- Duplicate guard for 2941 at pivot: ls BATCH-2941* absent (No such file or directory); ls BATCH-2942* absent. Confirmed again immediately before this write (2026-12-05T15:09:31Z): ls BATCH-2941* absent, ls BATCH-2942* absent. Safe to land 2941; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2940-GUARD-LAND-SUMMARY.md = 11,625 B, md5 dc770057b34d377f8f53d43d01a8b7b4 (read in full this session; corroborates this run's independent 2940 GUARD verification). BATCH-2939-DANCE-LAND-SUMMARY.md = 11,555 B, 93 lines, md5 f9c41ec91e44aa3dc3cb68f0d4fec527 (read in full this session). BATCH-2937-WALK-LAND-SUMMARY.md = 12,895 B, 96 lines, md5 4169c7991149d55dfdb7db958a73fd27 (WALK baseline, read in full this session). BATCH-2936-GUARD-LAND-SUMMARY.md = 11,317 B, 92 lines, md5 e62c9b1f9889f864acbc8a01e756a3a8 (read in full this session).

## Gate probes (all rc=0, new filenames only, tag run0907w, no overwrites; run once for this scheduled run, covering both the 2940 verification and this 2941 land)
- hidden_files/worker-probe-run0907w-hidden.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run0907w hidden line1" / "worker probe run0907w hidden line2 append"), 77 B, md5 4a4767ea0a8c578fb0c5ae66896ee35d.
- lane home worker-probe-run0907w-lane.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run0907w lane line1" / "worker probe run0907w lane line2 append"), 73 B, md5 eb3623c79800389afd72b81db1dd1a67.
- hidden_files/worker-bulk-run0907w.txt: write rc=0, exactly 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Fetch script: hidden_files/fetch_upstream_2941_run0907w.py, 3,326 B, md5 74947b5668242c6327bc6164e33947be (copied from fetch_upstream_2940_run0907w.py, this run's own 2940 script; only header comment, User-Agent, and dest filename changed per diff: 3 lines; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler; User-Agent "Muse-GitHub-Api-2941-run0907w"). Output: hidden_files/wh_batch2941_walk_run0907w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2939_dance_run0900w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented. (This run's own 2940 fetch, wh_batch2940_guard_run0907w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, also cmp rc=0 vs the same baseline.)
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Loader script: hidden_files/check_loader_2941_run0907w.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (copied verbatim from check_loader_2937_run0855w.mts, the WALK baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0. Output capture /tmp/loader2941_run0907w.txt, 3,162 B, md5 225948677ecf41106ded0085f6f9ef68.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- WALK first-resolved both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk Walk_Loop frames 0-32 (preview previews/walk.png, verified-direct-preview); index 114 cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 (preview previews/b5-walk-0201-173-side.png, verified-direct-preview); index 115 cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 (preview previews/b5-walk-0701-159-side.png, verified-direct-preview).
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1, 37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk action crouch-walk Crouch_Fwd_Loop frames 0-48 (preview previews/b3-quat-Crouch_Fwd_Loop.png); index 72 quat-walk-formal action walk-formal Walk_Formal_Loop frames 0-32 (preview previews/b3-quat-Walk_Formal_Loop.png); index 109 ual2-walk-carry action walk-carry Walk_Carry_Loop frames 0-48 (preview previews/b4-ual2-Walk_Carry_Loop.png); index 113 ual2-walk-zombie action walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 (preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png). All verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2937 WALK baseline in BATCH-2937-WALK-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, walk first-resolved quat-walk frames 0-32, strict walk 3 (indices 1, 114, 115), family walk 7 (indices 1, 37, 72, 109, 113, 114, 115), guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output file itself is byte-identical to the 2937 capture (3,162 B, md5 225948677ecf41106ded0085f6f9ef68). No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/walk.png (strict + family, WALK first-resolved): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png (strict): 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view mid-walk, legs split in stride with one foot forward planted and one back lifted, arms swinging at sides. Walk pose, not T-pose. PASS.
- previews/b5-walk-0701-159-side.png (strict): 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view mid-walk stride, legs split wide, arms at sides swinging. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (family crouch-walk): 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch-walk, torso bent forward low, knees deeply bent, hands near knees, one leg stepping forward. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (family walk-formal): 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk stride, legs in step, arms straight at sides. Walk pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (family walk-carry): 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking with both arms raised forward at chest height as if carrying a box, legs in stride. Walk-carry pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (family walk-zombie): 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched zombie walk, head drooped, torso leaning, arms hanging limp, legs dragging in stride. Walk pose, not T-pose. PASS.
- previews/b2-guard-1317-3236.png (GUARD corroboration, read firsthand this run during the 2940 verification): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- Eye-check totals: strict walk previews 3/3 = 100% PASS; family walk previews 7/7 = 100% PASS; including GUARD corroboration 8/8 = 100% PASS. Sizes/md5s match BATCH-2937 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2941_run0907w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes, 2026-12-05T15:07:45Z): lane-home entries 4,558; BATCH-*.md 2,825; BATCH-*-LAND-SUMMARY.md 393.
- At pivot (2026-12-05T15:09:04Z): lane-home entries 4,560; BATCH-*.md 2,826; BATCH-*-LAND-SUMMARY.md 394 (includes the parallel run0905w 2940 land).
- Immediately before this write (2026-12-05T15:09:31Z): lane-home entries 4,560; BATCH-*.md 2,826; BATCH-*-LAND-SUMMARY.md 394. BATCH-2941 absent, BATCH-2942 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2939).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Walk eye-checks: 7/7 = 100% PASS family (3/3 = 100% PASS strict; 8/8 = 100% including GUARD corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-run0907w-hidden.txt (77 B)
- lane home worker-probe-run0907w-lane.txt (73 B)
- hidden_files/worker-bulk-run0907w.txt (5,500 B)
- hidden_files/fetch_upstream_2940_run0907w.py (3,328 B, 2940 verification fetch script)
- hidden_files/wh_batch2940_guard_run0907w_upstream.json (9,200 B, 2940 verification fetch output)
- hidden_files/check_loader_2940_run0907w.mts (2,398 B, 2940 verification loader script)
- hidden_files/fetch_upstream_2941_run0907w.py (3,326 B)
- hidden_files/wh_batch2941_walk_run0907w_upstream.json (9,200 B)
- hidden_files/check_loader_2941_run0907w.mts (2,390 B)
- lane home BATCH-2941-WALK-LAND-SUMMARY.md (this file)
- /tmp/pages2941_run0907w.html (9,115 B, curl capture, ephemeral)
- /tmp/loader2941_run0907w.txt (3,162 B, loader output capture, ephemeral)
- /tmp/pages2940_run0907w.html (9,115 B, 2940 verification curl capture, ephemeral)
- /tmp/loader2940_run0907w.txt (2,403 B, 2940 verification loader output capture, ephemeral)

## Next batch
2942 RUN.
