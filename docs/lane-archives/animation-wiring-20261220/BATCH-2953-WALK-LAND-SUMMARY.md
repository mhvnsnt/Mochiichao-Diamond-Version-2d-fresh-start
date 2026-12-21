# BATCH 2953 WALK - LAND SUMMARY (local staging verification)
Date: 2026-12-05 09:50 CST scheduled run (job mochiichao-autonomous-continue, worker tag run0950w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream entries are unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2952 GUARD -> 2953 WALK (this batch) -> next 2954 RUN.
- Duplicate guard at run start: ls BATCH-2953* absent (No such file or directory); ls BATCH-2954* absent. Confirmed again immediately before this write (2026-12-05T15:53:01Z): ls BATCH-2953* absent, ls BATCH-2954* absent. Safe to land 2953; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2952-GUARD-LAND-SUMMARY.md = 14,766 B, md5 bddd99f66bae274929134ebb6f72191c (read in full this session). BATCH-2949-WALK-LAND-SUMMARY.md = 15,522 B, md5 13bc1fa5e93ff82adc580e8d4ac1d587 (WALK baseline, read in full this session).

## Gate probes (all rc=0, new filenames only, tag run0950w, no overwrites)
- hidden_files/worker-probe-run0950w-hidden.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker-probe-run0950w-hidden create" / "worker-probe-run0950w-hidden append"), 72 B, md5 26a187fda252663b60ad596e3a56b86d.
- lane home worker-probe-run0950w-lane.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker-probe-run0950w-lane create" / "worker-probe-run0950w-lane append"), 68 B, md5 f0744ff92fb646bdff773d181c0b96b2.
- hidden_files/worker-bulk-run0950w.txt: write rc=0, exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796485433.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Fetch script: hidden_files/fetch_upstream_2953_run0950w.py, 3,326 B, md5 001dfd1d88ceb5875ca91fb54e14bb5c (copied from fetch_upstream_2952_run0947w.py; only header comment, User-Agent, and dest filename changed per diff: 3 lines; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler; User-Agent "Muse-GitHub-Api-2953-run0950w"). Output: hidden_files/wh_batch2953_walk_run0950w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2952_guard_run0947w_upstream.json (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 7e86d9a68d2276e92e913f44751c9e798619c0b8, 2026-12-05T15:49:43Z, Merge pull request #1878 from mhvnsnt/feat/t7-chain-arm-breaker-20261204. NOTE: western-heart main MOVED since the 2952 fetch (2952 recorded 39c142e5add6e38fc4afa3833681181f5ea13155, Merge PR #1889, 2026-12-05T03:07:36Z — correct at its fetch time). The 6 upstream candidate dirs are nevertheless byte-identical (0/62 changed), so no new wiring was invented for any new files.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.
- Repo API (fresh-start): private=false, fork=false. KNOWN DISCREPANCY vs the MEMORY private record — flagged here, not re-decided by this worker.

## Loader check (worker-run, firsthand)
- Loader script: hidden_files/check_loader_2953_run0950w.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (copied verbatim from check_loader_2949_run0937w.mts, the WALK baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader2953_run0950w.txt, 3,162 B, md5 225948677ecf41106ded0085f6f9ef68.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- WALK first-resolved both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk Walk_Loop frames 0-32 (preview previews/walk.png, verified-direct-preview); index 114 cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 (preview previews/b5-walk-0201-173-side.png, verified-direct-preview); index 115 cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 (preview previews/b5-walk-0701-159-side.png, verified-direct-preview).
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1, 37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk action crouch-walk Crouch_Fwd_Loop frames 0-48 (preview previews/b3-quat-Crouch_Fwd_Loop.png); index 72 quat-walk-formal action walk-formal Walk_Formal_Loop frames 0-32 (preview previews/b3-quat-Walk_Formal_Loop.png); index 109 ual2-walk-carry action walk-carry Walk_Carry_Loop frames 0-48 (preview previews/b4-ual2-Walk_Carry_Loop.png); index 113 ual2-walk-zombie action walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 (preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png). All verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2949 WALK baseline in BATCH-2949-WALK-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, walk first-resolved quat-walk frames 0-32, strict walk 3 (indices 1, 114, 115), family walk 7 (indices 1, 37, 72, 109, 113, 114, 115), guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output file itself is byte-identical to the 2949 capture (3,162 B, md5 225948677ecf41106ded0085f6f9ef68). No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/walk.png (strict + family, WALK first-resolved): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png (strict): 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view mid-walk, legs split in stride with one foot forward planted and one back lifted, arms swinging at sides. Walk pose, not T-pose. PASS.
- previews/b5-walk-0701-159-side.png (strict): 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view mid-walk stride, legs split wide, arms at sides swinging. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (family crouch-walk): 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch-walk, torso bent forward low, knees deeply bent, hands near knees, one leg stepping forward. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (family walk-formal): 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk stride, legs in step, arms straight at sides. Walk pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (family walk-carry): 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking with both arms raised forward at chest height as if carrying a box, legs in stride. Walk-carry pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (family walk-zombie): 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched zombie walk, head drooped, torso leaning, arms hanging limp, legs dragging in stride. Walk pose, not T-pose. PASS.
- previews/b2-guard-1317-3236.png (GUARD corroboration): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- Eye-check totals: strict walk previews 3/3 = 100% PASS; family walk previews 7/7 = 100% PASS; including GUARD corroboration 8/8 = 100% PASS. Sizes/md5s match BATCH-2949 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run: staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2953_run0950w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes): lane-home entries 4,590; BATCH-*.md 2,838; BATCH-*-LAND-SUMMARY.md 406.
- Immediately before this write (2026-12-05T15:53:01Z): lane-home entries 4,591; BATCH-*.md 2,838; BATCH-*-LAND-SUMMARY.md 406. BATCH-2953 absent, BATCH-2954 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2952; western-heart main moved 39c142e5 -> 7e86d9a6 but the 6 candidate dirs are byte-identical).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Walk eye-checks: 7/7 = 100% PASS family (3/3 = 100% PASS strict; 8/8 = 100% including GUARD corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-run0950w-hidden.txt (72 B)
- lane home worker-probe-run0950w-lane.txt (68 B)
- hidden_files/worker-bulk-run0950w.txt (5,500 B)
- hidden_files/fetch_upstream_2953_run0950w.py (3,326 B)
- hidden_files/wh_batch2953_walk_run0950w_upstream.json (9,200 B)
- hidden_files/check_loader_2953_run0950w.mts (2,390 B)
- lane home BATCH-2953-WALK-LAND-SUMMARY.md (this file)
- /tmp/pages2953_run0950w.html (9,115 B, curl capture, ephemeral)
- /tmp/loader2953_run0950w.txt (3,162 B, loader output capture, ephemeral)

## Next batch
2954 RUN.
