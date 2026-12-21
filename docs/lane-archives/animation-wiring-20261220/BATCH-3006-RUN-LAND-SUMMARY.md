# BATCH 3006 RUN - LAND SUMMARY (local staging verification)
Date: 2026-12-05 14:05 CST scheduled run (job mochiichao-autonomous-continue, run tag run1405w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1405w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section).

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 3005 WALK -> 3006 RUN (this batch) -> next 3007 DANCE.
- Duplicate guard at start: ls BATCH-3006* absent (No such file or directory); ls BATCH-3007* absent. Confirmed again immediately before this write (2026-12-05T20:11:20Z): ls BATCH-3006* absent, ls BATCH-3007* absent. Safe to land 3006; no overwrite. No parallel 3006 land appeared during this run; no pivot needed. No workers in flight at start (subagent.list active []); the only recent completion before this run's own Pages browser task is the 3005 run's Pages browser task.
- Previous batches verified firsthand in this session: BATCH-3005-WALK-LAND-SUMMARY.md = 16,199 B, md5 667a9ba2a711ad1e3dfd0ffc80953df5 (wc+md5 verified this session; read in full this session). BATCH-3002-RUN-LAND-SUMMARY.md = 14,612 B, md5 7c57d568a53c21af1dc5f3c621015127 (RUN baseline, wc+md5 verified, read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1405w-a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "probe run1405w a" / "parent-probe-1405w-a append"), 45 B, md5 1c83c42bbdf66f51b53f894bdfdd0e0e.
- lane home parent-probe-1405w-b.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1405w lane-b create" / "parent-probe-1405w lane-b append"), 66 B, md5 61dc9f616ac3b1509d604806499acfcc. (A same-named probe also exists in hidden_files/parent-probe-1405w-b.txt, 45 B, md5 867e70f3fc70adb0352dfdb5cfaf6634, create+append rc=0.)
- hidden_files/parent-bulk-1405w.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796500526 (unchanged since the 3004 run, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected. (custom.github-api is the working route, as in prior runs.)

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_3006_run1405w.py, 3,371 B, md5 be9cef08e11009dd7dde7556ef652a04 (derived from fetch_upstream_3005_run1400w.py via sed; diff shows 3 lines changed: header comment "batch 3006 RUN - worker run1405w - 2026-12-05 14:05 CST", User-Agent "Muse-GitHub-Api-3006-run1405w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch3006_run_run1405w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch3005_walk_run1400w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Also cmp vs wh_batch3002_run_run1345w_upstream.json: rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart (fetch result this run): 0495720f68be0bd37c497e93eb649e40d970df5d, 2026-12-05T16:57:56Z, Merge pull request #1886 from mhvnsnt/feat/t7-roster-data-5-20261204. Same value the 3002/3005 fetches returned. NOTE: the parent handling log ([4186], run-log-20261116-1536-flap-parent-handling.md) records western-heart main 39c142e5 (PR #1889) per [4010] and does not adopt the fetch figure; that discrepancy is flagged here, not resolved in this run.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 3005 (verified firsthand via commits/main read this run). No PR merged since the last check.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.
- Goal files checked this run (wc+md5 firsthand): verified-100pct-audit.md 15,285 B md5 039e919a2f8fea73055a07de29ad26bc; implementation-values-canon-fill-plan.md 38,128 B md5 0aaea2505084ceb826e51bbf669eb7fd; five-region-progression-wiring-master.md 25,549 B md5 3bfa986b879480606879f8153dcd9373; unpulled-improvements-pull-list.md 10,075 B md5 417067a2e52ebd41980689378797d8f6.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_3006_run1405w.mts, 2,639 B, md5 95ced3e020452771f0dc8b19cf46c560 (copied verbatim from check_loader_3002_run1345w.mts, the RUN baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader3006_run1405w.txt, 2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- RUN first-resolved both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run (action == run): 2 clips. Index 2 quat-run Sprint_Loop frames 0-16 (preview previews/run.png, verified-direct-preview); index 116 cj-run-02-03 02_03 (cape-jones motion) frames 1-174 (preview previews/b5-run-0203-88-side.png, verified-direct-preview).
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116 (same two clips; no additional run-family variants). All verified-direct-preview.
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- WALK corroboration both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-3002 RUN baseline in BATCH-3002-RUN-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, run first-resolved quat-run frames 0-16, strict run 2 (indices 2, 116), family run 2 (indices 2, 116), dance/walk corroborations held, pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0) are byte-identical to the 3002 capture recorded in BATCH-3002. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/run.png (strict + family, RUN first-resolved): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprint pose, torso leaning forward, arms bent pumping, front leg driving down, rear leg trailing bent behind. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (strict): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view running, legs split in run stride, arms bent pumping at sides. Run pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure dance pose, one arm raised overhead bent, other extended out, legs in dance step. Dance pose, not T-pose. PASS.
- previews/walk.png (WALK corroboration): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- Eye-check totals: strict run previews 2/2 = 100% PASS; family run previews 2/2 = 100% PASS; including DANCE + WALK corroborations 4/4 = 100% PASS. Sizes/md5s match BATCH-3002 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match. No manifest edits made. (After-write re-check recorded in the run log.)
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check
- browser.open fetch of https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404 (upstream_status 404, Page not found).
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages "Site not found" page, title "Site not found - GitHub Pages").
- Delegated read-only browser task (browser-task:fccbd401-16fc-53cd-b6a0-acbdbc9b207b, ran 2:11-2:11 PM CST 2026-12-05, 20:11-20:11 UTC, single load, no clicks/sign-in/downloads): final URL unchanged; page title "Site not found - GitHub Pages"; main heading "404" ("There isn't a GitHub Pages site here."); error page, not a game/app; no JS bundle filename present. Confirms the 404. Pages live 0/1 = 0%. No playable/deployable claim. No JS bundle to compare vs last published build (none published; gh-pages branch absent).
- Pages rebuild path check: ~/workspace/mochiichao-work/pages-build/main-clone does NOT exist (ls: No such file or directory, verified firsthand this run). A Pages publish therefore still needs a fresh clean clone + build + dist-only orphan gh-pages publish preserving boot-sounds/ per standing rules; not attempted in this verification run (one step per run).

## Other-lane activity noted (not this lane, no duplicate)
- Animation-wiring lane: BATCH-ANIMW-0033-SHIELD-SUMMARY.md (9,658 B, md5 229cbd06815505618e31fa47132f10a1, mtime 2026-12-05 20:09 UTC) is the latest ANIMW summary, CHECK PASS, SHIELD family, no land slot claimed; it notes BATCH-3006* absent at its write time and leaves the land chain to this lane. Header read firsthand this run.
- Sprite Art lane 14:06 CST check (run-log-20261205-1406-sprite-art.md) and UI-art show-and-tell 14:08 CST (ui-art-show-and-tell-2026-12-05-1408.md, 7,316 B) present.
- Human Characters lane chat (0dbbe749-cc70-4ef5-9a8b-0d18f2abbeba): no live work in progress at check time (running_work false); latest deliveries are this job's prior run statuses (3005 WALK latest). No new Human batch this run; held items unchanged.

## Counts before this land write
- Immediately before this write (2026-12-05T20:11:20Z): lane-home entries 4,728; BATCH-*.md 2,905; BATCH-*-LAND-SUMMARY.md 459. BATCH-3006 absent, BATCH-3007 absent.

## Owed / blocked (with percentages, per Mars percentage rule)
- Retargeted: 0/128 = 0% (requires target-rig render, outside local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in 13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404; pages-build/main-clone absent).
- Open PRs total: 14 (incl. #428/#429 + teardown/stage PRs #47-#58, #312).
- Re-land queue still owed (per parent handling log [4186]): 2524 AP, 2531 AP, 2532 DANCE.
- Sprite-art lane owed (carried from BATCH-3005, unchanged this run, not re-measured here): distinct-walk-complete 33/51 = 65%; retarget 70/125 = 56%; walk frames 15/50 = 30%; EEVEE textured proof 0/2 = 0%. Phase A PR gated on gate-definition decision staged for Mars.
- Title lane owed (carried from BATCH-3005): second action shot 0/10 = 0%; live animated show playtest blocked by Pages 404; held Gabu forest-fill + Kittember night decisions for Mars.
- Creature Mode owed (carried from BATCH-3005): live playtest blocked by Pages 404 (no Pages build containing PR #87 published).
- Body step-3 items (a)-(j) remain blocked the same way: playtests (a, j) need a published Pages build (0/1 = 0% live); held Mars decisions gate the rest. No PR merged since last check to unblock them.
- Next batch in chain: 3007 DANCE.

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1405w-a.txt (45 B)
- hidden_files/parent-probe-1405w-b.txt (45 B)
- lane home parent-probe-1405w-b.txt (66 B)
- hidden_files/parent-bulk-1405w.txt (5,500 B)
- hidden_files/fetch_upstream_3006_run1405w.py (3,371 B)
- hidden_files/wh_batch3006_run_run1405w_upstream.json (9,200 B)
- hidden_files/check_loader_3006_run1405w.mts (2,639 B)
- lane home BATCH-3006-RUN-LAND-SUMMARY.md (this file)
- /tmp/loader3006_run1405w.txt (2,551 B, loader output capture, ephemeral)
- /tmp/pages-1405w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch3006_run1405w.txt (fetch stdout capture, ephemeral)

## Next batch
3007 DANCE.
