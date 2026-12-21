# BATCH 2957 WALK - LAND SUMMARY (local staging verification)
Date: 2026-12-05 10:07 CST scheduled run (job mochiichao-animation-wiring-continue, worker tag run1007w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2956 GUARD -> 2957 WALK (this batch) -> next 2958 RUN.
- Pivot note: this run first verified batch 2956 GUARD end to end (gate probes, upstream fetch, loader, eye-checks, manifest — all firsthand, all matching the 2952 GUARD baseline). At the post-fetch duplicate check, BATCH-2956-GUARD-LAND-SUMMARY.md already existed (12,442 B, 94 lines, md5 cc82d16e162424e542be7159d16aa082, landed by the parallel autonomous-continue worker run1005w at 2026-12-05T16:07:36Z per its own text). No overwrite made. This run read that file in full and confirmed it matches its own independent 2956 findings exactly (upstream md5 624099ffcbf609e540dd7239aad7c87d, loader output 2,403 B md5 4f7c740787204da01f92b3aef5e9ad92, eye-check sizes/md5s, manifest md5s, staging 58 files / 115,629,453 B, previews 209, Pages 404). This run then pivoted to the next batch, 2957 WALK, and landed it below (same pivot pattern as BATCH-2952).
- Duplicate guard for 2957 at pivot: ls BATCH-2957* absent (No such file or directory); ls BATCH-2958* absent. Confirmed again immediately before this write (2026-12-05T16:08:47Z): ls BATCH-2957* absent, ls BATCH-2958* absent. Safe to land 2957; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2956-GUARD-LAND-SUMMARY.md = 12,442 B, 94 lines, md5 cc82d16e162424e542be7159d16aa082 (read in full this session; corroborates this run's independent 2956 GUARD verification). BATCH-2953-WALK-LAND-SUMMARY.md = 13,727 B, md5 3fadf670e6c6ddc229e61ec34d0761c2 (WALK baseline, read in full this session). BATCH-2955-DANCE-LAND-SUMMARY.md = 12,012 B, read in full this session. BATCH-2954-RUN-LAND-SUMMARY.md read in full this session. No mismatch.

## Gate probes (all rc=0, new filenames only, tag run1007w, no overwrites; run once for this scheduled run, covering both the 2956 verification and this 2957 land)
- hidden_files/worker-probe-run1007w-hidden.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run1007w hidden line1" / "worker probe run1007w hidden line2 append"), 77 B, md5 47f852ceea33cd097b147d6923967ed5.
- lane home worker-probe-run1007w-lane.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run1007w lane line1" / "worker probe run1007w lane line2 append"), 73 B, md5 49a75e6e29659c7de36a75c45e8a4d39.
- hidden_files/worker-bulk-run1007w.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796485433 (unchanged, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Fetch script: hidden_files/fetch_upstream_2957_run1007w.py, 3,336 B, md5 e3bddd0b40efead377cb63b41040dd35 (derived from fetch_upstream_2956_run1007w.py, this run's own 2956 script, via sed; diff shows 3 lines changed: header comment, User-Agent "Muse-GitHub-Api-2957-run1007w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2957_walk_run1007w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2956_guard_run1005w_upstream.json (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented. (This run's own 2956 fetch, wh_batch2956_guard_run1007w_upstream.json, also cmp rc=0 vs wh_batch2955_dance_run1000w_upstream.json and vs wh_batch2956_guard_run1005w_upstream.json, same md5.)
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 7e86d9a68d2276e92e913f44751c9e798619c0b8, 2026-12-05T15:49:43Z, Merge pull request #1878 from mhvnsnt/feat/t7-chain-arm-breaker-20261204. Unchanged since 2956.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 2956.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.

## Loader check (worker-run, firsthand)
- Loader script: hidden_files/check_loader_2957_run1007w.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (copied verbatim from check_loader_2953_run0950w.mts, the WALK baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0. Output capture /tmp/loader2957_run1007w.txt, 3,162 B, md5 225948677ecf41106ded0085f6f9ef68.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- WALK first-resolved both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk Walk_Loop frames 0-32 (preview previews/walk.png, verified-direct-preview); index 114 cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 (preview previews/b5-walk-0201-173-side.png, verified-direct-preview); index 115 cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 (preview previews/b5-walk-0701-159-side.png, verified-direct-preview).
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1, 37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk action crouch-walk Crouch_Fwd_Loop frames 0-48 (preview previews/b3-quat-Crouch_Fwd_Loop.png); index 72 quat-walk-formal action walk-formal Walk_Formal_Loop frames 0-32 (preview previews/b3-quat-Walk_Formal_Loop.png); index 109 ual2-walk-carry action walk-carry Walk_Carry_Loop frames 0-48 (preview previews/b4-ual2-Walk_Carry_Loop.png); index 113 ual2-walk-zombie action walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 (preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png). All verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2953 WALK baseline in BATCH-2953-WALK-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, walk first-resolved quat-walk frames 0-32, strict walk 3 (indices 1, 114, 115), family walk 7 (indices 1, 37, 72, 109, 113, 114, 115), guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output capture size + md5 (3,162 B, md5 225948677ecf41106ded0085f6f9ef68) are identical to the 2953 capture recorded in BATCH-2953. No mismatch. (This run's own 2956 GUARD loader output, /tmp/loader2956_run1007w.txt, 2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92, is likewise byte-identical to the 2952 GUARD baseline capture and to the landed 2956 file's capture.)

## Eye-checks (firsthand, muse.read on each preview)
- previews/walk.png (strict + family, WALK first-resolved): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png (strict): 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view mid-walk, legs split in stride with one foot forward planted and one back lifted, arms swinging at sides. Walk pose, not T-pose. PASS.
- previews/b5-walk-0701-159-side.png (strict): 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view mid-walk stride, legs split wide, arms at sides swinging. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (family crouch-walk): 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch-walk, torso bent forward low, knees deeply bent, hands near knees, one leg stepping forward. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (family walk-formal): 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk stride, legs in step, arms straight at sides. Walk pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (family walk-carry): 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking with both arms raised forward at chest height as if carrying a box, legs in stride. Walk-carry pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (family walk-zombie): 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched zombie walk, head drooped, torso leaning, arms hanging limp, legs dragging in stride. Walk pose, not T-pose. PASS.
- previews/b2-guard-1317-3236.png (GUARD corroboration): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png (2956 verification): 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin in boxing guard, both fists raised in front of the face, elbows tucked, knees bent, staggered feet. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png (2956 verification): 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in braced block stance, knees bent, torso twisted, arms extended outward in guard position. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (2956 DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm raised and bent overhead, other arm extended out to the side, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- Eye-check totals: strict walk previews 3/3 = 100% PASS; family walk previews 7/7 = 100% PASS; including GUARD corroboration 8/8 = 100% PASS; including the 2956 verification previews 11/11 = 100% PASS. Sizes/md5s match BATCH-2953 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2957_run1007w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes): lane-home entries 4,625; BATCH-*.md 2,841; BATCH-*-LAND-SUMMARY.md 409.
- Immediately before this write (2026-12-05T16:08:47Z): lane-home entries 4,626; BATCH-*.md 2,842; BATCH-*-LAND-SUMMARY.md 410. BATCH-2957 absent, BATCH-2958 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2956).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Walk eye-checks: 7/7 = 100% PASS family (3/3 = 100% PASS strict; 8/8 = 100% including GUARD corroboration; 11/11 = 100% including the 2956 verification previews).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-run1007w-hidden.txt (77 B)
- lane home worker-probe-run1007w-lane.txt (73 B)
- hidden_files/worker-bulk-run1007w.txt (5,500 B)
- hidden_files/fetch_upstream_2956_run1007w.py (3,338 B, 2956 verification fetch script)
- hidden_files/wh_batch2956_guard_run1007w_upstream.json (9,200 B, 2956 verification fetch output)
- hidden_files/check_loader_2956_run1007w.mts (2,398 B, 2956 verification loader script)
- hidden_files/fetch_upstream_2957_run1007w.py (3,336 B)
- hidden_files/wh_batch2957_walk_run1007w_upstream.json (9,200 B)
- hidden_files/check_loader_2957_run1007w.mts (2,390 B)
- lane home BATCH-2957-WALK-LAND-SUMMARY.md (this file)
- /tmp/loader2956_run1007w.txt (2,403 B, 2956 verification loader output capture, ephemeral)
- /tmp/loader2957_run1007w.txt (3,162 B, loader output capture, ephemeral)
- /tmp/pages2956_run1007w.html (9,115 B, 2956 verification curl capture, ephemeral)
- /tmp/pages2957_run1007w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch2956_run1007w.txt (fetch stdout capture, ephemeral)
- /tmp/fetch2957_run1007w.txt (fetch stdout capture, ephemeral)

## Next batch
2958 RUN.
