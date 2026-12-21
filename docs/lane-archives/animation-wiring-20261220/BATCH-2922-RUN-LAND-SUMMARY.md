# BATCH 2922 RUN - LAND SUMMARY (local staging verification)
Date: 2026-12-05 08:00 CST autonomous-continue run (job mochiichao-autonomous-continue, worker tag run0800w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain: 2920 GUARD -> 2921 WALK -> 2922 RUN (this batch) -> next 2923 DANCE.
- The 4-cycle is GUARD -> WALK -> RUN -> DANCE; any stale SIT next-labels ignored. BATCH-2921 itself states next 2922 RUN, consistent with the rotation.
- Duplicate guard at start: ls BATCH-2922* in lane home returned rc=2 (absent). BATCH-2923 absent rc=2. No parallel land found.
- Recheck immediately before this write (2026-12-05 14:02:31 UTC): ls BATCH-2922* rc=2 (absent), ls BATCH-2923* rc=2 (absent).
- Previous batch verified firsthand in this session: BATCH-2921-WALK-LAND-SUMMARY.md = 12,144 B, 97 lines, md5 20e8cd530d98ccc955e75a3d063d6528. Matches parent verification exactly.

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/probe_run0800w_hf_2922.txt: create rc=0, append rc=0, 79 B, md5 48195614d806ce3c023c42b98feb291e. Contents verified (2 lines, 2026-12-05T14:01:46Z).
- lane home probe_run0800w_lane_2922.txt: create rc=0, append rc=0, 83 B, md5 fb8d209f6296e11f9b3e116bb3d3362a. Contents verified (2 lines).
- hidden_files/bulk_run0800w_2922.txt: 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, write rc=0.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Worker script: hidden_files/fetch_upstream_2922_run0800w.py, 3,324 B, md5 e2ef3022be0443460a6426a79041031e (modeled on fetch_upstream_2921_run0757w.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler).
- Worker output: hidden_files/wh_batch2922_run_run0800w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp worker output vs BATCH-2921 worker output (wh_batch2921_walk_run0757w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Worker script: hidden_files/check_loader_2922_run0800w.mts, 2,380 B, md5 c4c392ace8e5e4270c6b3adddd7e7ade (copied from wh_batch2918_animw0747_loader_check.mts, the RUN first-resolved pattern from BATCH-2918-RUN; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- RUN first-resolved both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run (action == run): 2 clips. Index 2 quat-run Sprint_Loop frames 0-16 (preview previews/run.png, verified-direct-preview); index 116 cj-run-02-03 02_03 (cape-jones motion) frames 1-174 (preview previews/b5-run-0203-88-side.png, verified-direct-preview).
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116. Same set as strict. Both verified-direct-preview.
- WALK corroboration both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match BATCH-2918 RUN measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving forward and rear leg kicked back behind. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide with front leg reaching down-forward and back leg trailing bent, arms bent pumping. Run pose, not T-pose. PASS.
- previews/walk.png (WALK corroboration of 2921): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride walk, one leg forward planted, trailing leg bent behind with foot lifted, arms hanging at sides, torso upright. Walk pose, not T-pose. PASS.
- Eye-check totals: run family previews 2/2 = 100% PASS (strict 2/2 = 100% PASS); including walk corroboration 3/3 = 100% PASS. Sizes/md5s match BATCH-2918 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match. No manifest edits made.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 bytes downloaded (GitHub Pages Site not found page, md5 1eb970ce5a18bec7165f016df8238566). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes): lane-home entries 4,506; BATCH-*.md 2,807; BATCH-*-LAND-SUMMARY.md 375.
- Immediately before this write (after lane probe, 2026-12-05 14:02:31 UTC): lane-home entries 4,507 (4,506 + 1 lane probe file); BATCH-*.md 2,807; BATCH-*-LAND-SUMMARY.md 375. BATCH-2922 absent (rc=2), BATCH-2923 absent (rc=2).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2921).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Run eye-checks: 2/2 = 100% PASS (3/3 = 100% including walk corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/probe_run0800w_hf_2922.txt (79 B)
- lane home probe_run0800w_lane_2922.txt (83 B)
- hidden_files/bulk_run0800w_2922.txt (5,500 B)
- hidden_files/fetch_upstream_2922_run0800w.py (3,324 B)
- hidden_files/wh_batch2922_run_run0800w_upstream.json (9,200 B)
- hidden_files/check_loader_2922_run0800w.mts (2,380 B)
- lane home BATCH-2922-RUN-LAND-SUMMARY.md (this file)
- /tmp/pages2922_run0800w.html (9,115 B, curl capture, ephemeral)

## Next batch
2923 DANCE.
