# BATCH 2919 DANCE - LAND SUMMARY (local staging verification)
Date: 2026-12-05 07:50 CST autonomous-continue run (worker tag run0750w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made).

## Duplicate guard + chain
- Chain: 2918 RUN -> 2919 DANCE (this batch) -> next 2920 GUARD.
- Duplicate guard at start: ls BATCH-2919-DANCE-LAND-SUMMARY.md in lane home returned rc=2 (absent). No parallel land found.
- Recheck immediately before this write: ls again returned rc=2 (absent). BATCH-2920 absent at start (rc=2) and again before write (rc=2).
- Previous batch verified firsthand in this session: BATCH-2918-RUN-LAND-SUMMARY.md = 11,036 B, 90 lines, md5 f093cc8f65cf5c00855400ad2afa21f2. Matches parent baseline exactly (11,036 B / 90 lines / f093cc8f...). No mismatch.

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/probe_run0750w_hf_2919.txt: create rc=0, append rc=0, 60 B, md5 235922d5a810a98883d24aed2e14c55a. Contents verified (2 lines).
- lane home probe_run0750w_lane_2919.txt: create rc=0, append rc=0, 64 B, md5 52c05e1db7c5bf1695ecbb21c25ec087. Contents verified (2 lines).
- hidden_files/bulk_run0750w_2919.txt: 5,500 B, md5 5fe9b0b8254bfe9081ce81a95df04ff2, write rc=0.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Worker script: hidden_files/fetch_upstream_2919_run0750w.py, 3,328 B, md5 d8d84cc0469a9a91da9d68b4fefd0d72 (modeled on fetch_upstream_2919_dance0750_parent.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler).
- Worker output: hidden_files/wh_batch2919_dance_run0750w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp worker output vs parent baseline (wh_batch2919_dance0750parent_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d): cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Worker script: hidden_files/check_loader_2919_run0750w.mts, 2,394 B, md5 e6d452b94002b53524e9ec30dfd976d9 (modeled on check_loader_2919_dance0750_parent.mts; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- DANCE first-resolved both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict dance (action == dance): 3 clips. Index 28 cmu-dance-lambada (frames 1-72, preview previews/b2-dance-lambada-36.png, verified-direct-preview); index 39 quat-dance Dance_Loop frames 0-24 (preview previews/b3-quat-Dance_Loop.png, verified-direct-preview); index 126 cj-dance-15-04 frames 12625-13100 (preview previews/b1073-dance-1504-12800.png, verified-fk-stick-render).
- Family dance (action/id/clip_name contains dance): 3 clips, same 3 as strict (indices 28, 39, 126).
- RUN corroboration both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match parent measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended down-left, other arm raised and bent up-right, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Orange/gold mannequin with elbows bent, fists near waist, knees slightly bent, feet apart, head lowered. Rhythmic dance stance, not T-pose. PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. FK stick render chart (front x-y + side z-y), titled 15_04 dance window source frame 12800. Joint positions show a dynamic non-T pose with limbs in varied positions. PASS (stick render).
- previews/run.png (RUN corroboration): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Orange mannequin in clear sprint pose, torso leaning forward, one leg extended back with foot raised, other leg forward bent, arms pumping. PASS (sprint pose).
- Eye-check totals: dance previews 3/3 = 100% PASS; including run corroboration 4/4 = 100% PASS. Sizes/md5s match parent/2915 measurements exactly.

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
- At run start (before probes): lane-home entries 4,498; BATCH-*.md 2,804; BATCH-*-LAND-SUMMARY.md 372. Matches parent pre-dispatch counts.
- Immediately before this write (after lane probe): lane-home entries 4,499 (4,498 + 1 lane probe file); BATCH-*.md 2,804; BATCH-*-LAND-SUMMARY.md 372. BATCH-2919 absent (rc=2), BATCH-2920 absent (rc=2).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs parent baseline).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Dance eye-checks: 3/3 = 100% PASS (4/4 = 100% including run corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.

## New files created by this worker (new filenames only)
- hidden_files/probe_run0750w_hf_2919.txt (60 B)
- lane home probe_run0750w_lane_2919.txt (64 B)
- hidden_files/bulk_run0750w_2919.txt (5,500 B)
- hidden_files/fetch_upstream_2919_run0750w.py (3,328 B)
- hidden_files/wh_batch2919_dance_run0750w_upstream.json (9,200 B)
- hidden_files/check_loader_2919_run0750w.mts (2,394 B)
- lane home BATCH-2919-DANCE-LAND-SUMMARY.md (this file)
- /tmp/pages2919_run0750w.html (9,115 B, curl capture, ephemeral)

## Next batch
2920 GUARD.
