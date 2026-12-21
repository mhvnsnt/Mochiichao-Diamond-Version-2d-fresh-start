# BATCH 2927 DANCE - LAND SUMMARY (local staging verification)
Date: 2026-12-05 08:17 CST animation-wiring run (job mochiichao-animation-wiring-continue, worker tag animw0817)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2926 RUN -> 2927 DANCE (this batch) -> next 2928 GUARD.
- Duplicate guard at start (targeting 2926 RUN): ls BATCH-2926* rc=2 (absent); ls BATCH-2927* rc=2 (absent). No parallel land found at start.
- Parallel land during this run: BATCH-2926-RUN-LAND-SUMMARY.md landed by run0815w (autonomous-continue, 2026-12-05 14:18:05 UTC, 9,890 B, 90 lines, md5 26a6236f04593e77e5ccfd5d41fb6ca2) while this run was verifying. This run corroborated it firsthand (own upstream fetch byte-identical, loader RUN numbers identical, RUN eye-checks PASS below) and pivoted to 2927 DANCE without overwriting. Not a duplicate; no BLOCKED-duplicate.
- Recheck immediately before this write (2026-12-05 14:18:39 UTC): ls BATCH-2927* rc=2 (absent), ls BATCH-2928* rc=2 (absent). Safe to land 2927; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2926-RUN-LAND-SUMMARY.md = 9,890 B, 90 lines, md5 26a6236f04593e77e5ccfd5d41fb6ca2. BATCH-2925-WALK-LAND-SUMMARY.md = 11,952 B, 95 lines, md5 9953b14e10fb79bb783eb6225d6c92a1. BATCH-2924-GUARD-LAND-SUMMARY.md = 13,273 B, 104 lines, md5 ac4f50e133ce93cfb4007437cc6711be. All match prior measurements exactly.

## Gate probes (all rc=0, new filenames only, no overwrites)
- 2926 RUN probes (corroboration pass): hidden_files/probe_animw0817_hf_2926.txt create rc=0, append rc=0, contents verified (2 lines: create + append, 2026-12-05T14:17:41Z), 104 B, 2 lines, md5 63a6f1aa8e5a30e503d9277e2a722ead; lane home probe_animw0817_lane_2926.txt create rc=0, append rc=0, contents verified (2 lines), 108 B, 2 lines, md5 71c91c208389cb0fc99c2cd443c773f2; hidden_files/bulk_animw0817_2926.txt write rc=0, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- 2927 DANCE probes: hidden_files/probe_animw0817_hf_2927.txt create rc=0, append rc=0, contents verified (2 lines: create + append), 104 B, 2 lines, md5 6c3d0a3421d9ee82095ee0cbccee6df0; lane home probe_animw0817_lane_2927.txt create rc=0, append rc=0, contents verified (2 lines), 108 B, 2 lines, md5 e643ef1705f0f2baba28f598fed51c1d; hidden_files/bulk_animw0817_2927.txt write rc=0, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 6/6 = 100% probes passed (3/3 for 2926 + 3/3 for 2927). No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- 2926 RUN fetch (corroboration): hidden_files/fetch_upstream_2926_animw0817.py, 3,328 B, md5 5018f71bc8650c16ddbacfe86e72aa11; output hidden_files/wh_batch2926_walk_animw0817_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. cmp vs run0815w 2926 output (wh_batch2926_run_run0815w_upstream.json): cmp_rc=0, byte-identical. cmp vs BATCH-2925 output (wh_batch2925_walk_run0810w_upstream.json): cmp_rc=0, byte-identical.
- 2927 DANCE fetch: hidden_files/fetch_upstream_2927_animw0817.py, 3,331 B, md5 b788f45198ebdd18bd9e55b44a015357 (modeled on fetch_upstream_2926_animw0817.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler); output hidden_files/wh_batch2927_dance_animw0817_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0 both. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp 2927 output vs 2926 run0815w output: cmp_rc=0, byte-identical. cmp vs own 2926 output: cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- 2926 RUN loader (corroboration): hidden_files/check_loader_2926_animw0817.mts, 2,380 B, md5 c4c392ace8e5e4270c6b3adddd7e7ade. Run with bun 1.4.4, rc=0. Total clips 128; human-player 88/88 resolved, human-npc 88/88 resolved; RUN first-resolved quat-run both slots; strict run 2 (indices 2, 116); family run 2; WALK first-resolved quat-walk both slots; pending 3 (reason_lens 1687/1227/143); retarget pending 128/128. Matches run0815w 2926 measurements exactly.
- 2927 DANCE loader: hidden_files/check_loader_2927_animw0817.mts, 2,394 B, md5 e6d452b94002b53524e9ec30dfd976d9 (copied from check_loader_2923_run0807w.mts, the DANCE first-resolved pattern; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- DANCE first-resolved both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict dance (action == dance): 3 clips. Index 28 cmu-dance-lambada (frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verified-direct-preview); index 39 quat-dance Dance_Loop frames 0-24 (preview previews/b3-quat-Dance_Loop.png, verified-direct-preview); index 126 cj-dance-15-04 frames 12625-13100 (preview previews/b1073-dance-1504-12800.png, verified-fk-stick-render).
- Family dance (action/id/clip_name contains dance): 3 clips, indices 28, 39, 126. Same set as strict.
- RUN corroboration both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match BATCH-2923 DANCE measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended down-left, other arm raised and bent up-right, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Gold mannequin elbows bent, fists near waist, knees slightly bent, feet apart, head lowered. Dance stance, not T-pose. PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. FK stick render chart (front x-y + side z-y), titled 15_04 dance window source frame 12800. Dynamic non-T pose. PASS (stick render).
- previews/run.png (RUN corroboration of 2926): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped, legs in sprint stride. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (2926 corroboration): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide, arms bent pumping. Run pose, not T-pose. PASS.
- previews/walk.png (2926 corroboration): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- Eye-check totals: dance family previews 3/3 = 100% PASS (strict 3/3 = 100% PASS); including run corroboration 4/4 = 100% PASS; including 2926 corroboration set 6/6 = 100% PASS. Sizes/md5s match BATCH-2923/2926 measurements exactly.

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
- At run start (before probes): lane-home entries 4,519; BATCH-*.md 2,811; BATCH-*-LAND-SUMMARY.md 379.
- Immediately before this write (after lane probe 2927, 2026-12-05 14:18:39 UTC): lane-home entries 4,522 (4,519 + 1 lane probe 2926 + 1 BATCH-2926 land + 1 lane probe 2927); BATCH-*.md 2,812; BATCH-*-LAND-SUMMARY.md 380. BATCH-2927 absent (rc=2), BATCH-2928 absent (rc=2).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2926).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Dance eye-checks: 3/3 = 100% PASS (4/4 = 100% including run corroboration; 6/6 = 100% including 2926 set).
- Gate probes: 6/6 = 100% passed (2926 3/3 + 2927 3/3).
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/probe_animw0817_hf_2926.txt (104 B)
- lane home probe_animw0817_lane_2926.txt (108 B)
- hidden_files/bulk_animw0817_2926.txt (5,500 B)
- hidden_files/fetch_upstream_2926_animw0817.py (3,328 B)
- hidden_files/wh_batch2926_walk_animw0817_upstream.json (9,200 B)
- hidden_files/check_loader_2926_animw0817.mts (2,380 B)
- hidden_files/probe_animw0817_hf_2927.txt (104 B)
- lane home probe_animw0817_lane_2927.txt (108 B)
- hidden_files/bulk_animw0817_2927.txt (5,500 B)
- hidden_files/fetch_upstream_2927_animw0817.py (3,331 B)
- hidden_files/wh_batch2927_dance_animw0817_upstream.json (9,200 B)
- hidden_files/check_loader_2927_animw0817.mts (2,394 B)
- lane home BATCH-2927-DANCE-LAND-SUMMARY.md (this file)
- /tmp/pages2926_animw0817.html (9,115 B, curl capture, ephemeral)
- /tmp/pages2927_animw0817.html (9,115 B, curl capture, ephemeral)

## Next batch
2928 GUARD.
