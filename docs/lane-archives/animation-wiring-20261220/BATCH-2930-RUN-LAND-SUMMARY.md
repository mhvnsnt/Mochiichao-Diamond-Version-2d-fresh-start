# BATCH 2930 RUN - LAND SUMMARY (local staging verification)
Date: 2026-12-05 08:27 CST animation-wiring-continue run (job mochiichao-animation-wiring-continue, worker tag animw0827)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2929 WALK -> 2930 RUN (this batch) -> next 2931 DANCE.
- This run started targeting 2929 WALK. Duplicate guard at start (2026-12-05T14:27:56Z): ls BATCH-2929* absent; ls BATCH-2930* absent. Lane entries 4,528; BATCH-*-LAND-SUMMARY.md 382; BATCH-*.md 2,814. Parallel worker run0825w (autonomous-continue, 08:25 CST) was already mid-land on 2929 (its probes, fetch script, upstream JSON, and loader script were present in hidden_files at start).
- During this run's upstream fetch, BATCH-2929-WALK-LAND-SUMMARY.md appeared (landed by run0825w). This worker corroborated 2929 firsthand (own upstream fetch byte-identical, own WALK loader run matching, see below) and pivoted to 2930 RUN without overwrite. Clean duplicate-guard pivot; no BLOCKED-duplicate.
- Recheck immediately before this write (2026-12-05T14:29:19Z): ls BATCH-2930* absent, ls BATCH-2931* absent. Safe to land 2930; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2929-WALK-LAND-SUMMARY.md = 12,092 B, 95 lines, md5 7b95bdd9bfeda1f0ad723eefbc1e9e36. BATCH-2926-RUN-LAND-SUMMARY.md = 9,890 B, 90 lines, md5 26a6236f04593e77e5ccfd5d41fb6ca2 (RUN pattern reference). BATCH-2928-GUARD-LAND-SUMMARY.md = 10,344 B, md5 7577e988d14b621282b8a64e76a97e05.

## Gate probes (all rc=0, new filenames only, tag animw0827, no overwrites)
- hidden_files/worker-probe-animw0827-hidden.txt: create rc=0, append rc=0, contents verified (2 lines: "probe animw0827 hidden create" / "append line 2 animw0827", cat rc=0), 54 B, md5 8e4ab4d3ac8ac2bb8f94b3bd3108abb5.
- lane home worker-probe-animw0827-lane.txt: create rc=0, append rc=0, contents verified (2 lines: "probe animw0827 lane create" / "append line 2 animw0827", cat rc=0), 52 B, md5 69a056f35ce45658c9505eb5f1befcea.
- hidden_files/worker-bulk5500-animw0827.txt: write rc=0, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9. (An earlier bulk attempt, hidden_files/worker-bulk-animw0827.txt, 5,505 B, md5 ffff675b7467442d89f463a727483511, write rc=0, is kept as created; the 5,500 B file above is the gate bulk.)
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- 2929 corroboration fetch: hidden_files/fetch_upstream_2929_animw0827.py, 3,329 B, md5 0fa0e5922ec78223b05ea4dbf946beba (copied from fetch_upstream_2929_run0825w.py; only header comment, User-Agent, and dest filename changed per diff: 3 lines). Output: hidden_files/wh_batch2929_walk_animw0827_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d. Fetch rc=0. cmp vs wh_batch2928_guard_run0820w_upstream.json identical (rc=0); cmp vs wh_batch2929_walk_run0825w_upstream.json identical (rc=0). Changed: 0/62 = 0% changed.
- 2930 fetch: hidden_files/fetch_upstream_2930_animw0827.py, 3,327 B, md5 f0e5db9858fda70228c8802595b058a2 (copied from fetch_upstream_2929_animw0827.py; only header comment, User-Agent, and dest filename changed per diff: 3 lines; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2930_run_animw0827_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2929_walk_run0825w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs / 62 entries): cmp_rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- 2929 corroboration: hidden_files/check_loader_2929_animw0827.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (copied verbatim from check_loader_2929_run0825w.mts; diff rc=0). Run with bun 1.4.4, rc=0. Total clips 128; human-player actions 88 resolved 88; human-npc actions 88 resolved 88; WALK first-resolved both slots quat-walk Walk_Loop frames 0-32 preview previews/walk.png verified-direct-preview; strict walk 3 (indices 1, 114, 115); family walk 7 (indices 1, 37, 72, 109, 113, 114, 115); GUARD corroboration cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236); pending 3 (reason_lens 1687/1227/143); retarget pending 128/128. Matches BATCH-2929 WALK measurements exactly. No mismatch.
- 2930 RUN: hidden_files/check_loader_2930_animw0827.mts, 2,380 B, md5 c4c392ace8e5e4270c6b3adddd7e7ade (copied verbatim from check_loader_2926_run0815w.mts, the RUN pattern; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- RUN first-resolved both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run (action == run): 2 clips. Index 2 quat-run Sprint_Loop frames 0-16 (preview previews/run.png, verified-direct-preview); index 116 cj-run-02-03 02_03 (cape-jones motion) frames 1-174 (preview previews/b5-run-0203-88-side.png, verified-direct-preview).
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116. Same set as strict. Both verified-direct-preview.
- WALK corroboration both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2926 RUN measurements in BATCH-2926-RUN-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, run first-resolved quat-run frames 0-16, strict run 2 (indices 2, 116), family run 2 (indices 2, 116), walk first-resolved quat-walk frames 0-32, pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/run.png (strict + family, RUN first-resolved): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving forward and rear leg kicked back behind. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (strict): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide with front leg reaching down-forward and back leg trailing bent, arms bent pumping. Run pose, not T-pose. PASS.
- previews/walk.png (WALK corroboration of 2929): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- Eye-check totals: run family previews 2/2 = 100% PASS (strict 2/2 = 100% PASS); including walk corroboration 3/3 = 100% PASS. Sizes/md5s match BATCH-2926 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match. No manifest edits made.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2930_animw0827.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes, 2026-12-05T14:27:56Z): lane-home entries 4,528; BATCH-*.md 2,814; BATCH-*-LAND-SUMMARY.md 382.
- Immediately before this write (2026-12-05T14:29:19Z): lane-home entries 4,530 (4,528 + 1 lane probe animw0827 + 1 BATCH-2929 land file by run0825w); BATCH-*.md 2,815; BATCH-*-LAND-SUMMARY.md 383. BATCH-2930 absent, BATCH-2931 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2929).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Run eye-checks: 2/2 = 100% PASS (3/3 = 100% including walk corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-animw0827-hidden.txt (54 B)
- lane home worker-probe-animw0827-lane.txt (52 B)
- hidden_files/worker-bulk-animw0827.txt (5,505 B)
- hidden_files/worker-bulk5500-animw0827.txt (5,500 B)
- hidden_files/fetch_upstream_2929_animw0827.py (3,329 B)
- hidden_files/wh_batch2929_walk_animw0827_upstream.json (9,200 B)
- hidden_files/fetch_upstream_2930_animw0827.py (3,327 B)
- hidden_files/wh_batch2930_run_animw0827_upstream.json (9,200 B)
- hidden_files/check_loader_2929_animw0827.mts (2,390 B)
- hidden_files/check_loader_2930_animw0827.mts (2,380 B)
- lane home BATCH-2930-RUN-LAND-SUMMARY.md (this file)
- /tmp/pages2930_animw0827.html (9,115 B, curl capture, ephemeral)

## Next batch
2931 DANCE.
