# BATCH 2921 WALK - LAND SUMMARY (local staging verification)
Date: 2026-12-05 07:57 CST animation-wiring run (job mochiichao-animation-wiring-continue, worker tag run0757w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain: 2920 GUARD -> 2921 WALK (this batch) -> next 2922 RUN.
- BATCH-2920's "next 2921 SIT" label NOT adopted. Evidence: 40 consecutive LAND batches 2882-2920 follow the 4-cycle GUARD -> WALK -> RUN -> DANCE without exception; SIT next-labels are a known stale-dispatch family. Adjudicated by action to WALK, the earliest unlanded slot in the established rotation. No SIT land written.
- Duplicate guard at start: ls BATCH-2921* in lane home returned rc=2 (absent). BATCH-2922 absent rc=2. No parallel land found.
- Recheck immediately before this write (2026-12-05 14:00:12 UTC): ls BATCH-2921* rc=2 (absent), ls BATCH-2922* rc=2 (absent).
- Previous batch verified firsthand in this session: BATCH-2920-GUARD-LAND-SUMMARY.md = 8,801 B, 89 lines, md5 e549e926ace3bd02dee6997d5c212594. BATCH-2920 landed 2026-12-05 13:57 UTC by run0755w concurrently with this run's start; this run corroborated it (own upstream fetch byte-identical, loader guard_first match, guard eye-check PASS below) and pivoted to 2921 WALK without overwriting. Not a duplicate; no BLOCKED-duplicate.

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/probe_run0757w_hf_2921.txt: create rc=0, append rc=0, 70 B, md5 83b9515d4ba36ac8138c3592e2defa92. Contents verified (2 lines, 2026-12-05T13:59:04Z).
- lane home probe_run0757w_lane_2921.txt: create rc=0, append rc=0, 72 B, md5 f93201e9bf86352aa5ef8be5d1c6805a. Contents verified (2 lines).
- hidden_files/bulk_run0757w_2921.txt: 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e, write rc=0.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Worker script: hidden_files/fetch_upstream_2921_run0757w.py, 3,326 B, md5 7c23764d12dfa5663f6dd6e11d2e1bad (modeled on fetch_upstream_2920_run0755w.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler).
- Worker output: hidden_files/wh_batch2921_walk_run0757w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp worker output vs BATCH-2920 worker output (wh_batch2920_guard_run0755w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp_rc=0, byte-identical. cmp vs BATCH-2920 parent baseline (wh_batch2920_guard0755parent_upstream.json): cmp_rc=0. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Worker script: hidden_files/check_loader_2921_run0757w.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (modeled on check_loader_2917_run0745w.mts; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- WALK first-resolved both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk Walk_Loop frames 0-32 (preview previews/walk.png, verified-direct-preview); index 114 cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 (preview previews/b5-walk-0201-173-side.png, verified-direct-preview); index 115 cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 (preview previews/b5-walk-0701-159-side.png, verified-direct-preview).
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1, 37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk crouch-walk Crouch_Fwd_Loop frames 0-48 (preview previews/b3-quat-Crouch_Fwd_Loop.png); index 72 quat-walk-formal walk-formal Walk_Formal_Loop frames 0-32 (preview previews/b3-quat-Walk_Formal_Loop.png); index 109 ual2-walk-carry walk-carry Walk_Carry_Loop frames 0-48 (preview previews/b4-ual2-Walk_Carry_Loop.png); index 113 ual2-walk-zombie walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 (preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png). All verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match BATCH-2917 WALK measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride walk, one leg forward planted, trailing leg bent behind with foot lifted, arms hanging at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view mid-stride, legs split wide, front leg reaching forward, back leg trailing bent, arms along body. Walk pose, not T-pose. PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view mid-stride, legs split with one knee bent forward and other leg extended back, arms angled in swing. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch moving forward, torso pitched down, knees deeply bent, arms hanging low. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk, mid-stride one leg forward, arms straight at sides, posture tall. Walk-formal pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking while carrying, both arms bent forward as if holding a load, legs mid-stride. Walk-carry pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched zombie lurch, head drooped, torso bent forward, arms dangling, legs in uneven stride. Walk-zombie pose, not T-pose. PASS.
- previews/b2-guard-1317-3236.png (GUARD corroboration of 2920): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- Eye-check totals: walk family previews 7/7 = 100% PASS (strict 3/3 = 100% PASS); including guard corroboration 8/8 = 100% PASS. Sizes/md5s match BATCH-2917 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match. No manifest edits made.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 bytes downloaded (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes): lane-home entries 4,503; BATCH-*.md 2,806; BATCH-*-LAND-SUMMARY.md 374.
- Immediately before this write (after lane probe, 2026-12-05 14:00:12 UTC): lane-home entries 4,504 (4,503 + 1 lane probe file); BATCH-*.md 2,806; BATCH-*-LAND-SUMMARY.md 374. BATCH-2921 absent (rc=2), BATCH-2922 absent (rc=2).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2920).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Walk eye-checks: 7/7 = 100% PASS (8/8 = 100% including guard corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/probe_run0757w_hf_2921.txt (70 B)
- lane home probe_run0757w_lane_2921.txt (72 B)
- hidden_files/bulk_run0757w_2921.txt (5,500 B)
- hidden_files/fetch_upstream_2921_run0757w.py (3,326 B)
- hidden_files/wh_batch2921_walk_run0757w_upstream.json (9,200 B)
- hidden_files/check_loader_2921_run0757w.mts (2,390 B)
- lane home BATCH-2921-WALK-LAND-SUMMARY.md (this file)
- /tmp/pages2921_run0757w.html (9,115 B, curl capture, ephemeral)

## Next batch
2922 RUN.
