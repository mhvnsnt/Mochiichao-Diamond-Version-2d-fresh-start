# BATCH 2974 RUN - LAND SUMMARY (local staging verification)
Date: 2026-12-05 11:28 CST scheduled run (job mochiichao-animation-wiring-continue, run tag run1128w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1128w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section). Note on chain: this run first verified 2973 WALK firsthand (run1127w fetch/loader/eye-checks, all matching), but BATCH-2973-WALK-LAND-SUMMARY.md was landed by the parallel autonomous-continue run1125w at 2026-12-05T17:28:21Z before this run wrote; no overwrite was attempted, and this run pivoted to the next batch in chain, 2974 RUN.

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2973 WALK -> 2974 RUN (this batch) -> next 2975 DANCE.
- Duplicate guard at start: ls BATCH-2974* absent (No such file or directory); ls BATCH-2975* absent. Confirmed again immediately before this write (2026-12-05T17:29:47Z): ls BATCH-2974* absent, ls BATCH-2975* absent. Safe to land 2974; no overwrite. No parallel 2974 land appeared during this run; no further pivot needed. No workers in flight at start (subagent.list active []).
- Previous batches verified firsthand in this session: BATCH-2973-WALK-LAND-SUMMARY.md = 14,199 B, md5 be613a973c61072552f21bc6377937dc (wc+md5 verified, head+tail read this session; landed by run1125w). BATCH-2970-RUN-LAND-SUMMARY.md = 12,806 B, md5 5300209ecc280eb40fbc7219c3353d51 (RUN baseline, wc+md5 verified, loader + eye-check sections read this session). BATCH-2966-RUN-LAND-SUMMARY.md = 12,783 B, md5 9d64a98d000a437a7bb4e9898e0bc47d (wc+md5 verified).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1128a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1128a create" / "parent-probe-1128a append"), 52 B, md5 86172a27134a8225e3bf384f5cf38297.
- lane home parent-probe-1128b.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1128b create" / "parent-probe-1128b append"), 52 B, md5 a366f03f7e4ee794ce78e0726346c770.
- hidden_files/parent-bulk-1128.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796485433 (unchanged, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_2974_run1128w.py, 3,377 B, md5 abae7e291041e49b4edb9c060b84dce0 (derived from fetch_upstream_2973_run1127w.py via sed; diff shows 3 lines changed: header comment, User-Agent "Muse-GitHub-Api-2974-run1128w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2974_run_run1128w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2973_walk_run1125w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 0495720f68be0bd37c497e93eb649e40d970df5d, 2026-12-05T16:57:56Z, Merge pull request #1886 from mhvnsnt/feat/t7-roster-data-5-20261204. Unchanged since 2973.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 2973.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_2974_run1128w.mts, 2,639 B, md5 95ced3e020452771f0dc8b19cf46c560 (copied verbatim from check_loader_2970_run1110w.mts, the RUN baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader2974_run1128w.txt, 2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- RUN first-resolved both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run (action == run): 2 clips. Index 2 quat-run Sprint_Loop frames 0-16 (preview previews/run.png, verified-direct-preview); index 116 cj-run-02-03 02_03 (cape-jones motion) frames 1-174 (preview previews/b5-run-0203-88-side.png, verified-direct-preview).
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116. Same set as strict. Both verified-direct-preview.
- WALK corroboration both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- DANCE corroboration both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2970 RUN baseline in BATCH-2970-RUN-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, run first-resolved quat-run frames 0-16, strict run 2 (indices 2, 116), family run 2 (indices 2, 116), walk first-resolved quat-walk frames 0-32, dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (2,551 B, md5 2bc434d6a85a2f152048dae575b89ff0) are byte-identical to the 2970 capture recorded in BATCH-2970. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/run.png (strict + family, RUN first-resolved): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving forward and rear leg kicked back. Run pose, not T-pose. PASS.
- previews/b5-run-0203-88-side.png (strict): 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view mid-run stride, legs split wide with front leg reaching forward-down and back leg trailing, arms bent pumping. Run pose, not T-pose. PASS.
- previews/walk.png (WALK corroboration): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b2-dance-lambada-36.png (DANCE corroboration): 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended out to the side, other arm raised and bent overhead, torso twisted, legs stepped with one knee bent. Dance pose, not T-pose. PASS.
- Eye-check totals: run family previews 2/2 = 100% PASS (strict 2/2 = 100% PASS); including walk + dance corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2970 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages "Site not found" page, title "Site not found - GitHub Pages").
- Delegated read-only browser task (browser-task:5c184da8-f2a1-5713-a543-06eb10ec7236, ran 11:29-11:29 AM CST 2026-12-05, single load, no clicks/sign-in/downloads): final URL unchanged; page title "Site not found - GitHub Pages"; main heading "404"; error page, not a game/app ("There isn't a GitHub Pages site here."); no JS bundle filename present. Confirms curl. Pages live 0/1 = 0%. No playable/deployable claim. No JS bundle to compare vs last published build (none published; gh-pages branch absent).

## Counts before this land write
- At run start (before probes): lane-home entries 4,632; BATCH-*.md 2,858; BATCH-*-LAND-SUMMARY.md 426.
- Immediately before this write (2026-12-05T17:29:47Z): lane-home entries 4,635 (parent-probe-1127b + parent-probe-1128b + BATCH-2973 added); BATCH-*.md 2,859; BATCH-*-LAND-SUMMARY.md 427. BATCH-2974 absent, BATCH-2975 absent.

## Owed / blocked (with percentages, per Mars percentage rule)
- Retargeted: 0/128 = 0% (requires target-rig render, outside local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in 13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404).
- Open PRs total: 14 (incl. #428/#429 + teardown/stage PRs #47-#58, #312).
- Sprite-art lane owed (carried, unchanged this run): distinct-walk-complete 33/51 = 65%; retarget 70/125 = 56%; walk frames 15/50 = 30%; EEVEE textured proof 0/2 = 0%. Phase A PR gated on gate-definition decision staged for Mars.
- Title lane owed (carried): second action shot 0/10 = 0%; live animated show playtest blocked by Pages 404; held Gabu forest-fill + Kittember night decisions for Mars.
- Creature Mode owed (carried): live playtest blocked by Pages 404 (no Pages build containing PR #87 published).
- Next batch in chain: 2975 DANCE.

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1127a.txt (52 B, 2973 corroboration gate)
- lane home parent-probe-1127b.txt (52 B, 2973 corroboration gate)
- hidden_files/parent-bulk-1127.txt (5,500 B, 2973 corroboration gate)
- hidden_files/fetch_upstream_2973_run1127w.py (3,379 B, 2973 corroboration)
- hidden_files/wh_batch2973_walk_run1127w_upstream.json (9,200 B, 2973 corroboration)
- hidden_files/check_loader_2973_run1127w.mts (2,390 B, 2973 corroboration)
- hidden_files/parent-probe-1128a.txt (52 B)
- lane home parent-probe-1128b.txt (52 B)
- hidden_files/parent-bulk-1128.txt (5,500 B)
- hidden_files/fetch_upstream_2974_run1128w.py (3,377 B)
- hidden_files/wh_batch2974_run_run1128w_upstream.json (9,200 B)
- hidden_files/check_loader_2974_run1128w.mts (2,639 B)
- lane home BATCH-2974-RUN-LAND-SUMMARY.md (this file)
- /tmp/loader2973_run1127w.txt (3,162 B, loader output capture, ephemeral)
- /tmp/loader2974_run1128w.txt (2,551 B, loader output capture, ephemeral)
- /tmp/pages2973_run1127w.html (9,115 B, curl capture, ephemeral)
- /tmp/pages2974_run1128w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch2973_run1127w.txt (fetch stdout capture, ephemeral)
- /tmp/fetch2974_run1128w.txt (fetch stdout capture, ephemeral)

## Next batch
2975 DANCE.
