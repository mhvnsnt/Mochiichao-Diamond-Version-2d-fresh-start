# BATCH 3020 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 15:20 CST scheduled run (job mochiichao-autonomous-continue, run tag run1520w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1520w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section).

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 3019 DANCE -> 3020 GUARD (this batch) -> next 3021 WALK.
- Duplicate guard at start: ls BATCH-3020* absent (No such file or directory). Confirmed again immediately before this write (2026-12-05T21:22:36Z): ls BATCH-3020* absent. Safe to land 3020; no overwrite. No parallel 3020 land appeared during this run; no pivot needed. No workers in flight at start (subagent.list active []); recent completions are prior runs' Pages browser tasks only.
- Previous batches verified firsthand in this session: BATCH-3019-DANCE-LAND-SUMMARY.md = 14,752 B, md5 de1af04caa6d0cf49d2bc8cdb629f4e1 (wc+md5 verified this session, read in full). BATCH-3016-GUARD-LAND-SUMMARY.md = 14,908 B, md5 efd64b7a0ea0f633baaa18463af218b5 (GUARD baseline, wc+md5 verified, loader/eye sections read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1520w-a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1520w-a create" / "parent-probe-1520w-a append"), 56 B, md5 39cb2a99fbce5e6f764e361f9b81a401.
- lane home parent-probe-1520w-b.txt: create rc=0, append rc=0, 56 B, md5 bcd2f84104861c892a2f9681d8de1384.
- hidden_files/parent-bulk-1520w.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796500526 (unchanged since the 3004 run, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected. (custom.github-api is the working route, as in prior runs.)

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_3020_run1520w.py, 3,375 B, md5 7cbf6839c0155b2ff98c79121267603d (derived from fetch_upstream_3016_run1500w.py via sed; diff shows 3 lines changed: header comment "batch 3020 GUARD - worker run1520w - 2026-12-05 15:20 CST", User-Agent "Muse-GitHub-Api-3020-run1520w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch3020_guard_run1520w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch3019_dance_run1515w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart (fetch result this run): 0495720f68be0bd37c497e93eb649e40d970df5d, 2026-12-05T16:57:56Z, Merge pull request #1886 from mhvnsnt/feat/t7-roster-data-5-20261204. Same value the 3016/3019 fetches returned. NOTE: the parent handling log records western-heart main 39c142e5 (PR #1889) and does not adopt the fetch figure; that discrepancy is flagged here, not resolved in this run.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 3019 (verified firsthand via commits/main read this run). No PR merged since the last check.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.
- Goal files checked this run (wc+md5 firsthand): verified-100pct-audit.md 15,285 B md5 039e919a2f8fea73055a07de29ad26bc; implementation-values-canon-fill-plan.md 38,128 B md5 0aaea2505084ceb826e51bbf669eb7fd; five-region-progression-wiring-master.md 25,549 B md5 3bfa986b879480606879f8153dcd9373; unpulled-improvements-pull-list.md 10,075 B md5 417067a2e52ebd41980689378797d8f6.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_3020_run1520w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (copied verbatim from check_loader_3016_run1500w.mts, the GUARD baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader3020_run1520w.txt, 2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter, clip Punch_Enter, frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 21 cmu-guard-13-17 (action guard); index 56 quat-guard-enter (action guard); index 99 ual2-guard-sword, action guard-sword, clip Sword_Block, frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-3016 GUARD baseline in BATCH-3016-GUARD-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), strict guard 2 (indices 21, 56), family guard 3 (indices 21, 56, 99), dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92) are byte-identical to the 3016 capture recorded in BATCH-3016. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png (strict + family, GUARD first-resolved): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard hold, both arms raised with fists up near head, torso turned, legs staggered in guard stance. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png (strict): 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin in boxing guard, fists raised to chin height, elbows tucked, knees bent, feet staggered. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png (family): 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in sword-block stance, arms out to sides at guard height, knees bent, legs staggered. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended out to the side, other arm raised and bent overhead, torso twisted, legs staggered with one knee bent. Dance pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS (strict 2/2 = 100% PASS); including dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-3016 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check (firsthand + delegated browser)
- Delegated read-only browser task (browser-task:f098c756-7b26-5640-953e-137a139657c7, ran 3:21-3:21 PM CST): final URL https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/, title "Site not found · GitHub Pages", heading "404" / "There isn't a GitHub Pages site here.", no game shown, no JS bundle filename visible. Pages live 0/1 = 0%.
- gh-pages branch + Pages API both 404 (fetch above). pages-build/main-clone absent (verified firsthand: ls No such file or directory). No playable/deployable claim. No Pages rebuild attempted this run (no main change since 3019; rebuild only from clean clone per standing rules, not in this batch's scope).

## Held / owed (unchanged this run)
- PR #428 + PR #429 still pending Mars (0/2 = 0% merged). No held confirmation items decided this run (Pebblefist HP, type mapping, Dorowani/Gabu stats, Arena options, Garden breeding, Release, Megalochrome, Punchkid v2, Mom option, Merkaba, private duplicate, GB Operator, Trailblazers, Netlify credits, Kaggle dataset, Gmail permission, Yogiferno v2, Title Music v2, Gabu forest-fill, Kittember night, NO SOURCE numbers — all held as before).
- Re-land queue still owed: 2524 AP, 2531 AP, 2532 DANCE.
- Next in chain: 3021 WALK.

## What did NOT happen this run
- No push, no PR opened/merged, no repo writes, no work-clone changes, no src/assets changes, no manifest edits, no deletions, no overwrites, no Netlify touch (endearing-scone-b3d816 untouched), no payments, no new art invented.
