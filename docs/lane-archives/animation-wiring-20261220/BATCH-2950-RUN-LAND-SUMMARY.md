# BATCH 2950 RUN - LAND SUMMARY (local staging verification)
Date: 2026-12-05 09:40 CST autonomous-continue run (job mochiichao-autonomous-continue, worker tag run0940w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2949 WALK -> 2950 RUN (this batch) -> next 2951 DANCE.
- Duplicate guard at start: ls BATCH-2950* absent (No such file or directory); ls BATCH-2951* absent. Confirmed again immediately before this write (2026-12-05T15:41:55Z): ls BATCH-2950* absent, ls BATCH-2951* absent. Safe to land 2950; no overwrite. No parallel 2950 land appeared during this run; no pivot needed.
- Previous batches verified firsthand in this session: BATCH-2949-WALK-LAND-SUMMARY.md = 15,522 B, 104 lines, md5 13bc1fa5e93ff82adc580e8d4ac1d587 (read in full this session). BATCH-2946-RUN-LAND-SUMMARY.md = 12,068 B, 94 lines, md5 058c0628a81999c0371ec811fbff8379 (RUN baseline, read in full this session). All sizes/md5s match expected; no mismatch.

## Gate probes (all rc=0, new filenames only, tag run0940w, no overwrites)
- hidden_files/worker-probe-run0940w-hidden.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "probe run0940w create" / "append line"), 34 B, md5 8d4e5966e82b3211282b01e2f173345a.
- lane home worker-probe-run0940w-lane.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "probe run0940w create" / "append line"), 34 B, md5 8d4e5966e82b3211282b01e2f173345a.
- hidden_files/worker-bulk-run0940w.txt: write rc=0, exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Fetch script: hidden_files/fetch_upstream_2950_run0940w.py, 3,324 B, md5 70c291c3d68b0a09852d87cb14e3fb97 (copied from fetch_upstream_2949_run0937w.py; only header comment, User-Agent, and dest filename changed per diff: 3 lines; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler; User-Agent "Muse-GitHub-Api-2950-run0940w"). Output: hidden_files/wh_batch2950_run_run0940w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2949_walk_run0937w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Loader script: hidden_files/check_loader_2950_run0940w.mts, 2,639 B, md5 95ced3e020452771f0dc8b19cf46c560 (copied verbatim from check_loader_2946_run0925w.mts, the RUN baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0. Output capture /tmp/loader2950_run0940w.txt, 2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- RUN first-resolved both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run (action == run): 2 clips. Index 2 quat-run Sprint_Loop frames 0-16 (preview previews/run.png, verified-direct-preview); index 116 cj-run-02-03 02_03 (cape-jones motion) frames 1-174 (preview previews/b5-run-0203-88-side.png, verified-direct-preview).
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116. Same set as strict. Both verified-direct-preview.
- WALK corroboration both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2946 RUN baseline in BATCH-2946-RUN-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, run first-resolved quat-run frames 0-16, strict run 2 (indices 2, 116), family run 2 (indices 2, 116), walk first-resolved quat-walk frames 0-32, dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output file itself is byte-identical to the 2946 capture (2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0, cmp rc=0). No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/run.png (strict + family, RUN first-resolved): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving forward and rear leg kicked back behind. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (strict): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide with front leg reaching down-forward and back leg trailing bent, arms bent pumping. Run pose, not T-pose. PASS.
- previews/walk.png (WALK corroboration): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended out to the side, other arm raised and bent overhead, torso twisted, legs stepped with one knee bent. Dance pose, not T-pose. PASS.
- Eye-check totals: run family previews 2/2 = 100% PASS (strict 2/2 = 100% PASS); including walk + dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2946 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2950_run0940w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes): lane-home entries 4,582; BATCH-*.md 2,835; BATCH-*-LAND-SUMMARY.md 403.
- Immediately before this write (2026-12-05T15:41:55Z): lane-home entries 4,583; BATCH-*.md 2,835; BATCH-*-LAND-SUMMARY.md 403. BATCH-2950 absent, BATCH-2951 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2949).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Run eye-checks: 2/2 = 100% PASS (4/4 = 100% including walk + dance corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-run0940w-hidden.txt (34 B)
- lane home worker-probe-run0940w-lane.txt (34 B)
- hidden_files/worker-bulk-run0940w.txt (5,500 B)
- hidden_files/fetch_upstream_2950_run0940w.py (3,324 B)
- hidden_files/wh_batch2950_run_run0940w_upstream.json (9,200 B)
- hidden_files/check_loader_2950_run0940w.mts (2,639 B)
- lane home BATCH-2950-RUN-LAND-SUMMARY.md (this file)
- /tmp/loader2950_run0940w.txt (2,551 B, loader output capture, ephemeral)
- /tmp/pages2950_run0940w.html (9,115 B, curl capture, ephemeral)

## Next batch
2951 DANCE.
