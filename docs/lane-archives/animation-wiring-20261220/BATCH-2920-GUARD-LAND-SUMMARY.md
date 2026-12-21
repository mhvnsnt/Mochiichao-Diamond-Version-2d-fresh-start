# BATCH 2920 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 07:55 CST autonomous-continue run (worker tag run0755w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made).

## Duplicate guard + chain
- Chain: 2919 DANCE -> 2920 GUARD (this batch) -> next 2921 SIT.
- Duplicate guard at start: ls BATCH-2920-GUARD-LAND-SUMMARY.md in lane home returned rc=2 (absent). No parallel land found.
- Recheck immediately before this write: ls again returned rc=2 (absent).
- Previous batch verified firsthand in this session: BATCH-2919-DANCE-LAND-SUMMARY.md = 8,989 B, 90 lines, md5 0f4e5877f5d30191a76fecc8f0c42a27. Matches parent baseline exactly (8,989 B / 0f4e5877...). No mismatch.

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/probe_run0755w_hf_2920.txt: create rc=0, append rc=0, 70 B, md5 4fc65a43520be8d3601c981e621cf25c. Contents verified (2 lines).
- lane home probe_run0755w_lane_2920.txt: create rc=0, append rc=0, 72 B, md5 a0d111af8ce3ab3ca345d9f0693142b2. Contents verified (2 lines).
- hidden_files/bulk_run0755w_2920.txt: 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e, write rc=0.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Worker script: hidden_files/fetch_upstream_2920_run0755w.py, 3,328 B, md5 df7f9a3d69a9e319107630c8eea33053 (modeled on fetch_upstream_2920_guard0755_parent.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler).
- Worker output: hidden_files/wh_batch2920_guard_run0755w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp worker output vs parent baseline (wh_batch2920_guard0755parent_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Worker script: hidden_files/check_loader_2920_run0755w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (modeled on check_loader_2920_guard0755_parent.mts; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter Punch_Enter frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 99 ual2-guard-sword action guard-sword Sword_Block frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match parent measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard hold, both arms raised and bent in front of face with elbows tucked, legs in wide staggered stance. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Orange/gold mannequin in boxing guard, fists up near chin, elbows in, knees bent in staggered stance. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Orange/gold mannequin in defensive block stance, arms out to sides with clenched fists, knees bent crouched. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended down-left, other arm raised and bent up-right, torso twisted, legs staggered. Dance pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS; including dance corroboration 4/4 = 100% PASS. Sizes/md5s match parent measurements exactly.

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
- Immediately before this write (after lane probe): lane-home entries 4,531; BATCH-*.md 2,805; BATCH-*-LAND-SUMMARY.md 373. BATCH-2920 absent (rc=2 on start check and on recheck immediately before write).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs parent baseline).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Guard eye-checks: 3/3 = 100% PASS (4/4 = 100% including dance corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.

## New files created by this worker (new filenames only)
- hidden_files/probe_run0755w_hf_2920.txt (70 B)
- lane home probe_run0755w_lane_2920.txt (72 B)
- hidden_files/bulk_run0755w_2920.txt (5,500 B)
- hidden_files/fetch_upstream_2920_run0755w.py (3,328 B)
- hidden_files/wh_batch2920_guard_run0755w_upstream.json (9,200 B)
- hidden_files/check_loader_2920_run0755w.mts (2,398 B)
- lane home BATCH-2920-GUARD-LAND-SUMMARY.md (this file)
- /tmp/pages2920_run0755w.html (9,115 B, curl capture, ephemeral)

## Next batch
2921 SIT.
