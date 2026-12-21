# BATCH 2996 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-05 13:10 CST scheduled run (job mochiichao-autonomous-continue, run tag run1310w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1310w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section).

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2995 DANCE -> 2996 GUARD (this batch) -> next 2997 WALK.
- Duplicate guard at start: ls BATCH-2996* absent (No such file or directory); ls BATCH-2997* absent. Confirmed again immediately before this write (2026-12-05T19:16:31Z): ls BATCH-2996* absent, ls BATCH-2997* absent. Safe to land 2996; no overwrite. No parallel 2996 land appeared during this run; no pivot needed. No workers in flight at start and before this write (subagent.list active [] both times; the only recent completion is this run's own Pages browser task).
- Previous batches verified firsthand in this session: BATCH-2995-DANCE-LAND-SUMMARY.md = 13,295 B, md5 b602bb12dbfed2708e5cf81c52569712 (wc+md5 verified this session; head read in full this session; md5 matches the 13:05 run log record). BATCH-2992-GUARD-LAND-SUMMARY.md = 13,588 B, md5 76bdd73641559455ba3fe376ecbd9507 (GUARD baseline, wc+md5 verified, read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1310w-a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1310w-a create" / "parent-probe-1310w-a append"), 56 B, md5 9061215f42bf07f5fb6d29a6b977155f.
- lane home parent-probe-1310w-b.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1310w-b create" / "parent-probe-1310w-b append"), 56 B, md5 9beb56640c3dbd3e57908e6bbbbf31ef.
- hidden_files/parent-bulk-1310w.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796494084 (unchanged since 2995, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected. (Official GitHub MCP connector reports not_connected; custom.github-api is the working route, as in prior runs.)

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_2996_run1310w.py, 3,375 B, md5 7fb460d0b74473918efe13bae6adf0de (derived from fetch_upstream_2995_run1305w.py via sed; diff shows 3 lines changed: header comment "batch 2996 GUARD - worker run1310w - 2026-12-05 13:10 CST", User-Agent "Muse-GitHub-Api-2996-run1310w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2996_guard_run1310w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2995_dance_run1305w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Also cmp vs wh_batch2992_guard_run1250w_upstream.json: rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 0495720f68be0bd37c497e93eb649e40d970df5d, 2026-12-05T16:57:56Z, Merge pull request #1886 from mhvnsnt/feat/t7-roster-data-5-20261204. Unchanged since 2995.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 2995. No PR merged since the last check.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_2996_run1310w.mts, 2,398 B, md5 01ca4c5176a5814ed9733101881c8133 (copied verbatim from check_loader_2992_run1250w.mts, the GUARD baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader2996_run1310w.txt, 2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- GUARD first-resolved both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard (action == guard): 2 clips. Index 21 cmu-guard-13-17 (frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview); index 56 quat-guard-enter, clip Punch_Enter, frames 0-20 (preview previews/b3-quat-Punch_Enter.png, verified-direct-preview).
- Family guard (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99. Index 21 cmu-guard-13-17 (action guard); index 56 quat-guard-enter (action guard); index 99 ual2-guard-sword, action guard-sword, clip Sword_Block, frames 0-29 (preview previews/b4-ual2-Sword_Block.png, verified-direct-preview).
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2992 GUARD baseline in BATCH-2992-GUARD-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), strict guard 2 (indices 21, 56), family guard 3 (indices 21, 56, 99), dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (2,403 B, md5 4f7c740787204da01f92b3aef5e9ad92) are byte-identical to the 2992 capture recorded in BATCH-2992. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-guard-1317-3236.png (strict + family, GUARD first-resolved): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard, both arms raised and bent in front of the head/torso, legs staggered in a fighting stance. Guard pose, not T-pose. PASS.
- previews/b3-quat-Punch_Enter.png (strict): 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin in boxing guard, both fists raised in front of the face, elbows tucked, knees bent, staggered feet. Guard pose, not T-pose. PASS.
- previews/b4-ual2-Sword_Block.png (family guard-sword): 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in braced block stance, knees bent, torso twisted, arms extended outward in guard position. Block pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm raised and bent overhead, other arm extended out to the side, torso twisted, legs staggered. Dance pose, not T-pose. PASS.
- Eye-check totals: guard family previews 3/3 = 100% PASS (strict 2/2 = 100% PASS); including dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2992 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check
- browser.open fetch of https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404 (upstream_status 404, Page not found).
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages "Site not found" page, title "Site not found - GitHub Pages").
- Delegated read-only browser task (browser-task:d60dec1f-dfc1-5ba9-a405-da4b8ed6c6f5, ran 1:16-1:16 PM CST 2026-12-05, 19:16-19:16 UTC, single load, no clicks/sign-in/downloads): final URL unchanged; page title "Site not found - GitHub Pages"; main heading "404"; error page, not a game/app ("There isn't a GitHub Pages site here."); no JS bundle filename present. Confirms the 404. Pages live 0/1 = 0%. No playable/deployable claim. No JS bundle to compare vs last published build (none published; gh-pages branch absent).

## Counts before this land write
- At run start (before probes): lane-home entries 4,695; BATCH-*.md 2,889; BATCH-*-LAND-SUMMARY.md 449.
- Immediately before this write (2026-12-05T19:16:31Z): lane-home entries 4,696 (parent-probe-1310w-b.txt added by this run); BATCH-*.md 2,889; BATCH-*-LAND-SUMMARY.md 449. BATCH-2996 absent, BATCH-2997 absent.

## Owed / blocked (with percentages, per Mars percentage rule)
- Retargeted: 0/128 = 0% (requires target-rig render, outside local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in 13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404).
- Open PRs total: 14 (incl. #428/#429 + teardown/stage PRs #47-#58, #312).
- Sprite-art lane owed (carried from BATCH-2995, unchanged this run, not re-measured here): distinct-walk-complete 33/51 = 65%; retarget 70/125 = 56%; walk frames 15/50 = 30%; EEVEE textured proof 0/2 = 0%. Phase A PR gated on gate-definition decision staged for Mars.
- Title lane owed (carried from BATCH-2995): second action shot 0/10 = 0%; live animated show playtest blocked by Pages 404; held Gabu forest-fill + Kittember night decisions for Mars.
- Creature Mode owed (carried from BATCH-2995): live playtest blocked by Pages 404 (no Pages build containing PR #87 published).
- Body step-3 items (a)-(j) remain blocked the same way: playtests (a, j) need a published Pages build (0/1 = 0% live); held Mars decisions gate the rest. No PR merged since last check to unblock them.
- Next batch in chain: 2997 WALK.

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1310w-a.txt (56 B)
- lane home parent-probe-1310w-b.txt (56 B)
- hidden_files/parent-bulk-1310w.txt (5,500 B)
- hidden_files/fetch_upstream_2996_run1310w.py (3,375 B)
- hidden_files/wh_batch2996_guard_run1310w_upstream.json (9,200 B)
- hidden_files/check_loader_2996_run1310w.mts (2,398 B)
- lane home BATCH-2996-GUARD-LAND-SUMMARY.md (this file)
- /tmp/loader2996_run1310w.txt (2,403 B, loader output capture, ephemeral)
- /tmp/pages2996_run1310w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch2996_run1310w.txt (fetch stdout capture, ephemeral)

## Next batch
2997 WALK.
