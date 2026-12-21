# BATCH 2963 DANCE - LAND SUMMARY (local staging verification)
Date: 2026-12-05 10:35 CST autonomous-continue run (job mochiichao-autonomous-continue, run tag run1035w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1035w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section).

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 2962 RUN -> 2963 DANCE (this batch) -> next 2964 GUARD.
- Duplicate guard at start: ls BATCH-2963* absent (No such file or directory); ls BATCH-2964* absent. Confirmed again immediately before this write (2026-12-05T16:37:27Z): ls BATCH-2963* absent, ls BATCH-2964* absent. Safe to land 2963; no overwrite. No parallel 2963 land appeared during this run; no pivot needed.
- Previous batches verified firsthand in this session: BATCH-2962-RUN-LAND-SUMMARY.md = 11,671 B, md5 11f5a12e5a054e1a0d38cbb330a940ac (wc+md5 verified, read in full this session). BATCH-2959-DANCE-LAND-SUMMARY.md = 12,060 B, md5 4ca30e71be2fff65f36efcd2661dea42 (DANCE baseline, read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1035a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1035a create" / "parent-probe-1035a append"), 52 B, md5 b380dd451dfa4e9f4cffdda2fbdcf8f0.
- home ~/parent-probe-1035b.txt (home probe chosen this run, not lane-home probe): create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1035b create" / "parent-probe-1035b append"), 52 B, md5 97c1b0d74131cc882c9086364fccdee0.
- hidden_files/parent-bulk-1035.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796485433 (unchanged, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected.

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_2963_run1035w.py, 3,338 B, md5 8b103ff940a4b28bcfae95820978de18 (derived from fetch_upstream_2962_run1030w.py via sed; diff shows 3 lines changed: header comment, User-Agent "Muse-GitHub-Api-2963-run1035w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch2963_dance_run1035w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch2962_walk_run1030w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart: 0d995180993bf2052d01aff11f52e1a925a52c7a, 2026-12-05T16:23:34Z, Merge pull request #1888 from mhvnsnt/ci/t7-parity-on-pr-20261204. Unchanged since 2962.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 2962.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_2963_run1035w.mts, 2,394 B, md5 e6d452b94002b53524e9ec30dfd976d9 (copied verbatim from check_loader_2959_run1015w.mts, the DANCE baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun 1.4.4, rc=0. Output capture /tmp/loader2963_run1035w.txt, 2,723 B, md5 a971c61059cb8ebecc3f46ed19b8f10d.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- DANCE first-resolved both slots: cmu-dance-lambada, clip cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict dance (action == dance): 3 clips. Index 28 cmu-dance-lambada (frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verified-direct-preview); index 39 quat-dance Dance_Loop frames 0-24 (preview previews/b3-quat-Dance_Loop.png, verified-direct-preview); index 126 cj-dance-15-04 frames 12625-13100 (preview previews/b1073-dance-1504-12800.png, verified-fk-stick-render).
- Family dance (action/id/clip_name contains dance): 3 clips, indices 28, 39, 126. Same set as strict.
- RUN corroboration both slots: quat-run, clip Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf. WALK first-resolved is not emitted by this verbatim DANCE script (script covers dance + run only); no walk number invented here.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-2959 DANCE baseline in BATCH-2959-DANCE-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, dance first-resolved cmu-dance-lambada frames 1-72 (preview 36), strict dance 3 (indices 28, 39, 126), family dance 3 (indices 28, 39, 126), run first-resolved quat-run frames 0-16, pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 — all identical. Loader output capture size + md5 (2,723 B, md5 a971c61059cb8ebecc3f46ed19b8f10d) are identical to the 2959 capture recorded in BATCH-2959. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance, one arm extended out to the side, other arm raised and bent overhead, torso twisted, legs staggered with one knee bent. Dance pose, not T-pose. PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Gold mannequin elbows bent, fists near waist, knees slightly bent, feet apart, head lowered. Dance stance, not T-pose. PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. FK stick render chart (front x-y + side z-y), titled 15_04 dance window source frame 12800. Dynamic non-T pose. PASS (stick render).
- previews/run.png (RUN corroboration): 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting, torso leaning forward, arms pumped, legs in sprint stride. Run pose, not T-pose. PASS.
- Eye-check totals: dance family previews 3/3 = 100% PASS (strict 3/3 = 100% PASS); including run corroboration 4/4 = 100% PASS. Sizes/md5s match BATCH-2959 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages "Site not found" page, title "Site not found · GitHub Pages").
- Delegated read-only browser task (browser-task:81644ddf-f534-504c-85d5-a38b639d6fb9, ran 10:37-10:37 AM CST 2026-12-05, single load, no clicks/sign-in/downloads): final URL unchanged; page title "Site not found · GitHub Pages"; main heading "404"; error page, not a game/app ("There isn't a GitHub Pages site here."); no JS bundle filename present. Confirms curl. Pages live 0/1 = 0%. No playable/deployable claim. No JS bundle to compare vs last published build (none published; gh-pages branch absent).

## Counts before this land write
- At run start (before probes): lane-home entries 4,609; BATCH-*.md 2,848; BATCH-*-LAND-SUMMARY.md 416.
- Immediately before this write (2026-12-05T16:37:27Z): lane-home entries 4,609; BATCH-*.md 2,848; BATCH-*-LAND-SUMMARY.md 416. BATCH-2963 absent, BATCH-2964 absent.

## Owed / blocked (with percentages, per Mars percentage rule)
- Retargeted: 0/128 = 0% (requires target-rig render, outside local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in 13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404).
- Open PRs total: 14 (incl. #428/#429 + teardown/stage PRs #47-#58, #312).
- Sprite-art lane owed (carried, unchanged this run): distinct-walk-complete 33/51 = 65%; retarget 70/125 = 56%; walk frames 15/50 = 30%; EEVEE textured proof 0/2 = 0%. Phase A PR gated on gate-definition decision staged for Mars.
- Next batch in chain: 2964 GUARD.

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1035a.txt (52 B)
- home ~/parent-probe-1035b.txt (52 B)
- hidden_files/parent-bulk-1035.txt (5,500 B)
- hidden_files/fetch_upstream_2963_run1035w.py (3,338 B)
- hidden_files/wh_batch2963_dance_run1035w_upstream.json (9,200 B)
- hidden_files/check_loader_2963_run1035w.mts (2,394 B)
- lane home BATCH-2963-DANCE-LAND-SUMMARY.md (this file)
- /tmp/loader2963_run1035w.txt (2,723 B, loader output capture, ephemeral)
- /tmp/pages2963_run1035w.html (9,115 B, curl capture, ephemeral)
- /tmp/fetch2963_run1035w.txt (fetch stdout capture, ephemeral)
