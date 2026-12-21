# BATCH 2960 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 10:20 CST autonomous-continue run (job mochiichao-autonomous-continue, run tag run1020w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1020w tag, gate probes are the parent probes below.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2959 DANCE -> 2960 GUARD (this batch) -> next 2961 WALK.
- Duplicate guard at start: ls BATCH-2960* absent (No such file or directory); ls BATCH-2961* absent. Confirmed again immediately before this write (2026-12-05T16:22:03Z): ls BATCH-2960* absent, ls BATCH-2961* absent. Safe to land 2960; no overwrite. No parallel 2960 land appeared during this run; no pivot needed.
- Previous batches verified firsthand in this session: BATCH-2959-DANCE-LAND-SUMMARY.md = 12,060 B, md5 4ca30e71be2fff65f36efcd2661dea42 (wc+md5 verified, read in full this session). BATCH-2956-GUARD-LAND-SUMMARY.md = 12,442 B, md5 cc82d16e162424e542be7159d16aa082 (GUARD baseline, read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1020a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1020a create" / "parent-probe-1020a append"), 52 B, md5 82ba4fefa8ec83fd046674e5f9213361.
- lane home parent-probe-1020b.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1020b create" / "parent-probe-1020b append"), 52 B, md5 0792f3662e98ae9da8e0c758de720a17.
- hidden_files/parent-bulk-1020.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796485433 (unchanged, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_2960_run1020w.py, 3,338 B, md5 88568883f0e345c507b1f4a511297328 (derived from fetch_upstream_2959_run1015w.py via sed; diff shows 3 lines changed: header comment, User-Agent "Muse-GitHub-Api-2960-run1020w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2960_guard_run1020w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2959_dance_run1015w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: e0140e858e6e31201b2cdb7dd39c6ac68f1554c1, 2026-12-05T16:20:07Z, Merge pull request #1887 from mhvnsnt/fix/t7-codes-wh-ids-20261204. MOVED since 2959 (was 7e86d9a68d2276e92e913f44751c9e798619c0b8, PR #1878); the 6 upstream dirs are still byte-identical (cmp rc=0 above), so no new wiring resulted.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 2959.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_2960_run1020w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (copied verbatim from check_loader_2956_run1005w.mts, the GUARD baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader2960_run1020w.txt, 2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter, clip Punch_Enter, frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 21 cmu-guard-13-17 (action guard); index 56 quat-guard-enter (action guard); index 99 ual2-guard-sword, action guard-sword, clip Sword_Block, frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2956 GUARD baseline in BATCH-2956-GUARD-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), strict guard 2 (indices 21, 56), family guard 3 (indices 21, 56, 99), dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92) are byte-identical to the 2956 capture recorded in BATCH-2956. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png (strict + family, GUARD first-resolved): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard, both arms raised and bent in front of the head/torso, legs staggered in a fighting stance. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png (strict): 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin in boxing guard, both fists raised in front of the face, elbows tucked, knees bent, staggered feet. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png (family guard-sword): 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in braced block stance, knees bent, torso twisted, arms extended outward in guard position. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm raised and bent overhead, other arm extended out to the side, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS (strict 2/2 = 100% PASS); including dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2956 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (firsthand)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2960_run1020w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages" (GitHub Pages Site not found page). Pages live: 0/1 = 0%. No JS filename to compare - no build is published.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this run.

## Counts before this land write
- At run start (before probes): lane-home entries 4,633; BATCH-*.md 2,845; BATCH-*-LAND-SUMMARY.md 413.
- Immediately before this write (2026-12-05T16:22:03Z): lane-home entries 4,634 (parent-probe-1020b added); BATCH-*.md 2,845; BATCH-*-LAND-SUMMARY.md 413. BATCH-2960 absent, BATCH-2961 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2959).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Guard eye-checks: 3/3 = 100% PASS (4/4 = 100% including dance corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1020a.txt (52 B)
- lane home parent-probe-1020b.txt (52 B)
- hidden_files/parent-bulk-1020.txt (5,500 B)
- hidden_files/fetch_upstream_2960_run1020w.py (3,338 B)
- hidden_files/wh_batch2960_guard_run1020w_upstream.json (9,200 B)
- hidden_files/check_loader_2960_run1020w.mts (2,398 B)
- lane home BATCH-2960-GUARD-LAND-SUMMARY.md (this file)
- /tmp/loader2960_run1020w.txt (2,403 B, loader output capture, ephemeral)
- /tmp/pages2960_run1020w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch2960_run1020w.txt (fetch stdout capture, ephemeral)

## Next batch
2961 WALK.
