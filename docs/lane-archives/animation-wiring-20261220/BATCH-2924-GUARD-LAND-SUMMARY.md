# BATCH 2924 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 08:07 CST animation-wiring run (job mochiichao-animation-wiring-continue, worker tag run0807w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain: 2923 DANCE -> 2924 GUARD (this batch) -> next 2925 WALK. The 4-cycle is GUARD -> WALK -> RUN -> DANCE.
- Duplicate guard at start (targeting 2923 DANCE): ls BATCH-2923* returned rc=2 (absent); ls BATCH-2924* returned rc=2 (absent). No parallel land found at start.
- Parallel land during this run: BATCH-2923-DANCE-LAND-SUMMARY.md landed by run0805w (autonomous-continue) while this run was verifying. This run corroborated it firsthand (own upstream fetch byte-identical, loader dance numbers identical, dance eye-checks PASS below) and pivoted to 2924 GUARD without overwriting. Not a duplicate; no BLOCKED-duplicate.
- Recheck immediately before this write (2026-12-05 14:09:48 UTC): ls BATCH-2924* rc=2 (absent), ls BATCH-2925* rc=2 (absent).
- Previous batch verified firsthand in this session: BATCH-2923-DANCE-LAND-SUMMARY.md = 8,938 B, 90 lines, md5 3258bbae8431b01371bc1cccd337a636. BATCH-2922-RUN-LAND-SUMMARY.md = 10,000 B, 92 lines, md5 3a02addbb01b758e628dce1ff6518dbb. Both match run0805w/parent baselines exactly.

## Gate probes (all rc=0, new filenames only, no overwrites)
- 2923 DANCE probes (corroboration pass): hidden_files/probe_run0807w_hf_2923.txt 98 B, md5 8446c48c7df82537c3455064481d29a8 (create rc=0, append rc=0, 2 lines, 2026-12-05T14:08:12Z); lane home probe_run0807w_lane_2923.txt 102 B, md5 9e64ad850ea6decb71b9ca3b4d5f7522 (create rc=0, append rc=0, 2 lines); hidden_files/bulk_run0807w_2923.txt 5,500 B, md5 ee1271f05a1e3684d78a786f17ed023d, write rc=0.
- 2924 GUARD probes: hidden_files/probe_run0807w_hf_2924.txt 98 B, md5 170f2c50ffcfa5d2ff31c857c7878025 (create rc=0, append rc=0, 2 lines, 2026-12-05T14:09:15Z); lane home probe_run0807w_lane_2924.txt 102 B, md5 2e7a5f140e883a007fb0e9152ae51f47 (create rc=0, append rc=0, 2 lines); hidden_files/bulk_run0807w_2924.txt 5,500 B, md5 eb02ee5c9b70c6f1aeb3431da75cc0ab, write rc=0.
- Gate result: 6/6 = 100% probes passed (3/3 for 2923 + 3/3 for 2924). No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- 2923 DANCE fetch (corroboration): hidden_files/fetch_upstream_2923_run0807w.py, 3,328 B, md5 9911b02f74bac3232620416dd2ba1f72; output hidden_files/wh_batch2923_dance_run0807w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. cmp vs BATCH-2922 output (wh_batch2922_run_run0800w_upstream.json): cmp_rc=0, byte-identical. cmp vs run0805w 2923 output (wh_batch2923_dance_run0805w_upstream.json): cmp_rc=0, byte-identical.
- 2924 GUARD fetch: hidden_files/fetch_upstream_2924_run0807w.py, 3,328 B, md5 5f3096f65b58af26e872d24f71d171c5 (modeled on fetch_upstream_2923_run0807w.py; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler); output hidden_files/wh_batch2924_guard_run0807w_upstream.json, 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0 both. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp 2924 output vs 2923 run0807w output: cmp_rc=0, byte-identical. cmp vs 2923 run0805w output: cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- 2923 DANCE loader (corroboration): hidden_files/check_loader_2923_run0807w.mts, 2,394 B, md5 e6d452b94002b53524e9ec30dfd976d9. Run with bun 1.4.4, rc=0. Total clips 128; human-player 88/88 resolved, human-npc 88/88 resolved; DANCE first-resolved cmu-dance-lambada both slots; strict dance 3 (indices 28, 39, 126); family dance 3; RUN first-resolved quat-run both slots; pending 3 (reason_lens 1687/1227/143); retarget pending 128/128. Matches run0805w 2923 measurements exactly.
- 2924 GUARD loader: hidden_files/check_loader_2924_run0807w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (modeled on check_loader_2920_run0755w.mts; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter Punch_Enter frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 99 ual2-guard-sword action guard-sword Sword_Block frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- All loader numbers match BATCH-2920 GUARD measurements exactly. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin boxing guard, fists up near chin, elbows in, staggered stance. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin defensive block, arms out to sides with clenched fists, knees bent crouched. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration of 2923): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended down-left, other arm raised and bent up-right, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- previews/b3-quat-Dance_Loop.png (2923 corroboration): 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Gold mannequin elbows bent, fists near waist, knees slightly bent, feet apart, head lowered. Dance stance, not T-pose. PASS.
- previews/b1073-dance-1504-12800.png (2923 corroboration): 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. FK stick render chart (front x-y + side z-y), titled 15_04 dance window source frame 12800. Dynamic non-T pose. PASS (stick render).
- previews/run.png (2923 RUN corroboration): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped, legs in sprint stride. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (2923 RUN corroboration): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide, arms bent pumping. Run pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS (strict 2/2 = 100% PASS); including dance corroboration 4/4 = 100% PASS; including 2923 corroboration set 8/8 = 100% PASS. Sizes/md5s match BATCH-2920/2923 measurements exactly.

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
- At run start (before probes): lane-home entries 4,510; BATCH-*.md 2,808; BATCH-*-LAND-SUMMARY.md 376.
- Immediately before this write (after lane probe 2924, 2026-12-05 14:09:48 UTC): lane-home entries 4,513 (4,510 + 1 lane probe 2923 + 1 BATCH-2923 land + 1 lane probe 2924); BATCH-*.md 2,809; BATCH-*-LAND-SUMMARY.md 377. BATCH-2924 absent (rc=2), BATCH-2925 absent (rc=2).

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2923).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Guard eye-checks: 3/3 = 100% PASS (4/4 = 100% including dance corroboration; 8/8 = 100% including 2923 set).
- Gate probes: 6/6 = 100% passed (2923 3/3 + 2924 3/3).
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/probe_run0807w_hf_2923.txt (98 B)
- lane home probe_run0807w_lane_2923.txt (102 B)
- hidden_files/bulk_run0807w_2923.txt (5,500 B)
- hidden_files/fetch_upstream_2923_run0807w.py (3,328 B)
- hidden_files/wh_batch2923_dance_run0807w_upstream.json (9,200 B)
- hidden_files/check_loader_2923_run0807w.mts (2,394 B)
- hidden_files/probe_run0807w_hf_2924.txt (98 B)
- lane home probe_run0807w_lane_2924.txt (102 B)
- hidden_files/bulk_run0807w_2924.txt (5,500 B)
- hidden_files/fetch_upstream_2924_run0807w.py (3,328 B)
- hidden_files/wh_batch2924_guard_run0807w_upstream.json (9,200 B)
- hidden_files/check_loader_2924_run0807w.mts (2,398 B)
- lane home BATCH-2924-GUARD-LAND-SUMMARY.md (this file)
- /tmp/pages2923_run0807w.html (9,115 B, curl capture, ephemeral)
- /tmp/pages2924_run0807w.html (9,115 B, curl capture, ephemeral)

## Next batch
2925 WALK.
