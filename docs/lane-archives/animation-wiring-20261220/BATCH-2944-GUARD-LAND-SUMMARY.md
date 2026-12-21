# BATCH 2944 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 09:17 CST scheduled run (job mochiichao-animation-wiring-continue, worker tag run0917w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2943 DANCE -> 2944 GUARD (this batch) -> next 2945 WALK.
- Pivot note: this run first verified batch 2943 DANCE end to end (gate probes, upstream fetch, loader, eye-checks, manifest — all firsthand, all matching the 2939 DANCE baseline). At the land write, BATCH-2943-DANCE-LAND-SUMMARY.md already existed (11,999 B, md5 72a4743a1d490852ed4aefc3780504fe, landed by parallel autonomous-continue worker run0915w at 2026-12-05T15:18:03Z). The write was refused (read-first guard); no overwrite made. This run read that file in full and confirmed it matches its own independent 2943 findings exactly (upstream md5 624099ff..., loader output md5 a971c610..., eye-check sizes/md5s). This run then pivoted to the next batch, 2944 GUARD, and landed it below.
- Duplicate guard for 2944 at pivot: ls BATCH-2944* absent (No such file or directory); ls BATCH-2945* absent. Confirmed again immediately before this write (2026-12-05T15:19:14Z): ls BATCH-2944* absent, ls BATCH-2945* absent. Safe to land 2944; no overwrite.
- Previous batches verified firsthand in this session: BATCH-2943-DANCE-LAND-SUMMARY.md = 11,999 B, md5 72a4743a1d490852ed4aefc3780504fe (read in full this session; corroborates this run's independent 2943 DANCE verification). BATCH-2942-RUN-LAND-SUMMARY.md = 12,251 B, md5 f8759b4acafec4a81461ecf6718a23b2 (read in full this session). BATCH-2940-GUARD-LAND-SUMMARY.md = 11,625 B, md5 dc770057b34d377f8f53d43d01a8b7b4 (GUARD baseline, read in full this session). BATCH-2939-DANCE-LAND-SUMMARY.md = 11,555 B, md5 f9c41ec91e44aa3dc3cb68f0d4fec527 (read in full this session).

## Gate probes (all rc=0, new filenames only, tag run0917w, no overwrites; run once for this scheduled run, covering both the 2943 verification and this 2944 land)
- hidden_files/worker-probe-run0917w-hidden.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run0917w hidden line1" / "worker probe run0917w hidden line2 append"), 77 B, md5 b4cf4e76eaa708252d518b0f5ec79b5b.
- lane home worker-probe-run0917w-lane.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "worker probe run0917w lane line1" / "worker probe run0917w lane line2 append"), 73 B, md5 68cab35c0a7bc3cbdb35a0d78d2c3bd7.
- hidden_files/worker-bulk-run0917w.txt: write rc=0, exactly 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796478303.

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (worker-run, firsthand)
- Fetch script: hidden_files/fetch_upstream_2944_run0917w.py, 3,328 B, md5 ae3af1772583e8e06829eb239fdc050e (copied from fetch_upstream_2943_run0917w.py, this run's own 2943 script; only header comment, User-Agent, and dest filename changed per diff: 3 lines; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler; User-Agent "Muse-GitHub-Api-2944-run0917w"). Output: hidden_files/wh_batch2944_guard_run0917w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2939_dance_run0900w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented. (This run's own 2943 fetch, wh_batch2943_dance_run0917w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, also cmp rc=0 vs the same baseline.)
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (worker-run, firsthand)
- Loader script: hidden_files/check_loader_2944_run0917w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (copied verbatim from check_loader_2940_run0905w.mts, the GUARD baseline script; byte-identical; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0. Output capture /tmp/loader2944_run0917w.txt, 2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter Punch_Enter frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 99 ual2-guard-sword action guard-sword Sword_Block frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2940 GUARD baseline in BATCH-2940-GUARD-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), strict guard 2 (indices 21, 56), family guard 3 (indices 21, 56, 99), dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output file itself is byte-identical to the 2940 capture (2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92). No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin boxing guard, fists up near chin, elbows in, staggered stance. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin defensive block, arms out to sides with clenched fists, knees bent crouched. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration, read firsthand this run during the 2943 verification): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended out to the side, other arm raised and bent overhead, torso twisted, legs staggered with one foot lifted. Dance pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS (strict 2/2 = 100% PASS); including dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2940 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages / PR status (worker-measured)
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to /tmp/pages2944_run0917w.html: HTTP 404, size_download 9,115 B, curl rc=0, file 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found page). Pages live: 0/1 = 0%.
- Open PRs 14 (see upstream section). Tracked PR #428/#429 merged: 0/2 = 0% merged. No PR opened or merged by this worker.

## Counts before this land write
- At run start (before probes, 2026-12-05T15:17:46Z): lane-home entries 4,595; BATCH-*.md 2,828; BATCH-*-LAND-SUMMARY.md 396.
- At pivot (2026-12-05T15:18:52Z): lane-home entries 4,597; BATCH-*.md 2,829; BATCH-*-LAND-SUMMARY.md 397 (includes the parallel run0915w 2943 land).
- Immediately before this write (2026-12-05T15:19:14Z): lane-home entries 4,597; BATCH-*.md 2,829; BATCH-*-LAND-SUMMARY.md 397. BATCH-2944 absent, BATCH-2945 absent.

## Owed counts with percentages
- Retargeted: 0/128 = 0% retargeted (128/128 = 100% pending; retarget requires a render on the target rig, outside this local-staging verification scope).
- pending_not_wired: 3 entries (intro, attack-kick (from 143_24), A_TPose). Wired actions resolved 88/88 = 100% per slot; pending entries are closed by prior analysis (intro: no bow/walk-in/taunt segment in 13_17; 143_24: no clean kick apex; A_TPose: bind pose, not a clip).
- Upstream changed: 0/62 = 0% changed (62/62 = 100% unchanged vs BATCH-2939).
- Pages live: 0/1 = 0% (HTTP 404, 9,115 B).
- PR #428/#429 merged: 0/2 = 0% merged.
- Guard eye-checks: 3/3 = 100% PASS (4/4 = 100% including dance corroboration).
- Gate probes: 3/3 = 100% passed.
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Manifest integrity: 4/4 = 100% match.
- Inventory wiring: 128 clips wired; no unwired upstream files remain in the 6 candidate dirs (62/62 entries accounted for). Inventory fully wired for local staging; remaining work is retarget (0/128) and Mars decisions (PR #428/#429).

## New files created by this worker (new filenames only)
- hidden_files/worker-probe-run0917w-hidden.txt (77 B)
- lane home worker-probe-run0917w-lane.txt (73 B)
- hidden_files/worker-bulk-run0917w.txt (5,500 B)
- hidden_files/fetch_upstream_2943_run0917w.py (3,328 B, 2943 verification fetch script)
- hidden_files/wh_batch2943_dance_run0917w_upstream.json (9,200 B, 2943 verification fetch output)
- hidden_files/check_loader_2943_run0917w.mts (2,394 B, 2943 verification loader script)
- hidden_files/fetch_upstream_2944_run0917w.py (3,328 B)
- hidden_files/wh_batch2944_guard_run0917w_upstream.json (9,200 B)
- hidden_files/check_loader_2944_run0917w.mts (2,398 B)
- lane home BATCH-2944-GUARD-LAND-SUMMARY.md (this file)
- /tmp/pages2944_run0917w.html (9,115 B, curl capture, ephemeral)
- /tmp/loader2944_run0917w.txt (2,403 B, loader output capture, ephemeral)
- /tmp/pages2943_run0917w.html (9,115 B, 2943 verification curl capture, ephemeral)
- /tmp/loader2943_run0917w.txt (2,723 B, 2943 verification loader output capture, ephemeral)

## Next batch
2945 WALK.
