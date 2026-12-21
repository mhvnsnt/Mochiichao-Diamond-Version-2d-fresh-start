# BATCH 3013 WALK - LAND SUMMARY (local staging verification)
Date: 2026-12-05 14:45 CST scheduled run (job mochiichao-autonomous-continue, run tag run1445w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED as local-staging verification batch only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites, no manifest edits, no src/assets changes. No playable/deployable claim. No manifest change (expected for this batch; none made). Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No baked cape-jones GLBs pulled; Tekken-derived baked files stay RESTRICTED local-only per INVENTORY.md and manifest guardrails, never staged for a public-repo push. This run was executed firsthand by the parent (no delegated land worker); fetch/loader artifacts carry the run1445w tag, gate probes are the parent probes below. The Pages live check was delegated to a read-only browser task and confirmed 404 (see Pages section).

## Duplicate guard + chain
- Chain (4-cycle GUARD -> WALK -> RUN -> DANCE): 3012 GUARD -> 3013 WALK (this batch) -> next 3014 RUN.
- Duplicate guard at start: ls BATCH-3013* absent (No such file or directory); ls BATCH-3014* absent. Confirmed again immediately before this write (2026-12-05T20:49:41Z): ls BATCH-3013* absent, ls BATCH-3014* absent. Safe to land 3013; no overwrite. No parallel 3013 land appeared during this run; no pivot needed. No workers in flight at start (subagent.list active []); recent completions are prior runs' Pages browser tasks only. During this run the animation-wiring lane landed BATCH-ANIMW-0037-DANCE-SUMMARY.md (8,875 B, 20:49 UTC), which claims no land slot and does not collide with 3013.
- Previous batches verified firsthand in this session: BATCH-3012-GUARD-LAND-SUMMARY.md = 14,960 B, md5 f7c3a09e889968b562587daef68a7252 (wc+md5 verified this session, read in full). BATCH-3009-WALK-LAND-SUMMARY.md = 15,896 B, md5 935231a42b743707f6a946d48b989555 (WALK baseline, wc+md5 verified, read in full this session).

## Gate probes (all rc=0, new filenames only, no overwrites)
- hidden_files/parent-probe-1445w-a.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1445w-a create" / "parent-probe-1445w-a append"), 56 B, md5 49238fb438973055855f9b125fdd29b3.
- lane home parent-probe-1445w-b.txt: create rc=0, append rc=0, contents verified by cat (2 lines: "parent-probe-1445w-b create" / "parent-probe-1445w-b append"), 56 B, md5 11018e337b583070b50958d36f9c274a.
- hidden_files/parent-bulk-1445w.txt: write rc=0, exactly 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate result: 3/3 = 100% probes passed. No EDQUOT or other write error. Land write allowed. Disk /home/hatch 76% used (37G avail); btime 1796500526 (unchanged since the 3004 run, no reboot since last run).

## Connector check
- python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me: rc=0, login mhvnsnt, id 197314870. Matches expected. (custom.github-api is the working route, as in prior runs.)

## Fresh upstream fetch (firsthand)
- Fetch script: hidden_files/fetch_upstream_3013_run1445w.py, 3,373 B, md5 be6c1ce8ef9a4d23fc3a1273acf0c17e (derived from fetch_upstream_3012_run1440w.py via sed; diff shows 3 lines changed: header comment "batch 3013 WALK - worker run1445w - 2026-12-05 14:45 CST", User-Agent "Muse-GitHub-Api-3013-run1445w", dest filename; same 6 DIRS; GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Output: hidden_files/wh_batch3013_walk_run1445w_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Fetch rc=0. Dirs 6, entries 62 (5+15+2+13+16+11): mhvnsnt/AshLane-prototype public/motion/ual 5; mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones 3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart anims/show/cape-jones 13; mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart game/assets/anim/oss/community 11.
- cmp vs hidden_files/wh_batch3012_guard_run1440w_upstream.json (baseline 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, verified firsthand): cmp rc=0, byte-identical. Also cmp vs wh_batch3009_walk_run1420w_upstream.json: rc=0, byte-identical. Changed: 0/62 = 0% changed. Upstream unchanged 62/62 = 100% unchanged. No changed entries to list. No new animation GLBs/indexes to pull; no new wiring invented.
- /user: login mhvnsnt, id 197314870.
- Main mhvnsnt/western-heart (fetch result this run): 0495720f68be0bd37c497e93eb649e40d970df5d, 2026-12-05T16:57:56Z, Merge pull request #1886 from mhvnsnt/feat/t7-roster-data-5-20261204. Same value the 3009/3012 fetches returned. NOTE: the parent handling log records western-heart main 39c142e5 (PR #1889) and does not adopt the fetch figure; that discrepancy is flagged here, not resolved in this run.
- Main mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system. Unchanged since 3012 (verified firsthand via commits/main read this run). No PR merged since the last check.
- Open PRs (fresh-start): 14 open, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 = Docs: sourcing rule (Mars, 2026-11-19); PR #429 = Docs: pre-made parts first rule (Mars, 2026-11-20). Merged among tracked #428/#429: 0/2 = 0% merged.
- gh-pages branch: HTTP Error 404 Not Found. Pages API: HTTP Error 404 Not Found.
- Title files on main: src/lib/titleCardEffects.ts size 13,998, sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md size 13,164, sha 436868255a28e4fc26e5801f82d2cc774d4969a6. Both unchanged.
- Goal files checked this run (wc+md5 firsthand): verified-100pct-audit.md 15,285 B md5 039e919a2f8fea73055a07de29ad26bc; implementation-values-canon-fill-plan.md 38,128 B md5 0aaea2505084ceb826e51bbf669eb7fd; five-region-progression-wiring-master.md 25,549 B md5 3bfa986b879480606879f8153dcd9373; unpulled-improvements-pull-list.md 10,075 B md5 417067a2e52ebd41980689378797d8f6.

## Loader check (firsthand)
- Loader script: hidden_files/check_loader_3013_run1445w.mts, 2,390 B, md5 4bd3a08bac087ad01add4d5d20826415 (copied verbatim from check_loader_3009_run1420w.mts, the WALK baseline script; diff rc=0; imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts). Run with bun, rc=0. Output capture /tmp/loader3013_run1445w.txt, 3,162 B, md5 225948677ecf41106ded0085f6f9ef68.
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100% resolved). human-npc: actions 88, resolved 88 (88/88 = 100% resolved).
- WALK first-resolved both slots: quat-walk, clip Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk Walk_Loop frames 0-32 (preview previews/walk.png, verified-direct-preview); index 114 cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 (preview previews/b5-walk-0201-173-side.png, verified-direct-preview); index 115 cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 (preview previews/b5-walk-0701-159-side.png, verified-direct-preview).
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1, 37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk action crouch-walk Crouch_Fwd_Loop frames 0-48 (preview previews/b3-quat-Crouch_Fwd_Loop.png); index 72 quat-walk-formal action walk-formal Walk_Formal_Loop frames 0-32 (preview previews/b3-quat-Walk_Formal_Loop.png); index 109 ual2-walk-carry action walk-carry Walk_Carry_Loop frames 0-48 (preview previews/b4-ual2-Walk_Carry_Loop.png); index 113 ual2-walk-zombie action walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 (preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png). All verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- pending_not_wired: 3 entries. intro reason_len 1687 (pendingReason_len 1687); attack-kick (from 143_24) reason_len 1227 (pendingReason_len 1227); A_TPose reason_len 143 (pendingReason_len 143).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-3009 WALK baseline in BATCH-3009-WALK-LAND-SUMMARY.md: MATCH. Total clips 128, resolved 88/88 both slots, walk first-resolved quat-walk frames 0-32, strict walk 3 (indices 1, 114, 115), family walk 7 (indices 1, 37, 72, 109, 113, 114, 115), guard first-resolved cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236), pending 3 (reason_lens 1687/1227/143), retarget pending 128/128 - all identical. Loader output capture size + md5 (3,162 B, md5 225948677ecf41106ded0085f6f9ef68) are byte-identical to the 3009 capture recorded in BATCH-3009. No mismatch.

## Eye-checks (firsthand, muse.read on each preview)
- previews/walk.png (strict + family, WALK first-resolved): 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-walk stride, one leg forward planted, other trailing lifted, arms hanging naturally at sides, torso upright. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png (strict): 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view mid-walk, legs split in stride with one foot forward planted and one back lifted, arms swinging at sides. Walk pose, not T-pose. PASS.
- previews/b5-walk-0701-159-side.png (strict): 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view mid-walk stride, legs split wide, arms at sides swinging. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (family crouch-walk): 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch-walk, torso bent forward low, knees deeply bent, hands near knees, one leg stepping forward. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (family walk-formal): 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk stride, legs in step, arms straight at sides. Walk pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (family walk-carry): 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking with both arms raised forward at chest height as if carrying a box, legs in stride. Walk-carry pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (family walk-zombie): 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched zombie walk, head drooped, torso leaning, arms hanging limp, legs dragging in stride. Walk pose, not T-pose. PASS.
- previews/b2-guard-1317-3236.png (GUARD corroboration): 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard, both arms raised bent in front of face, legs wide staggered. Guard pose, not T-pose. PASS.
- Eye-check totals: strict walk previews 3/3 = 100% PASS; family walk previews 7/7 = 100% PASS; including GUARD corroboration 8/8 = 100% PASS. Sizes/md5s match BATCH-3009 measurements exactly.

## Manifest integrity (firsthand md5 + wc -c, lane home, before and after identical)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. Matches expected 5fea771b... / 158,555 B.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. Matches expected a34f1491... / 64,015 B.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Matches expected e0f9940c... / 10,850 B.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35. Matches expected 1ed2f6bc... / 318,263 B.
- Manifest result: 4/4 = 100% match, unchanged before/after. No manifest edits made.
- Staging totals recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B (staging 41 files / 69,784,272 B; staging-ual2 2 files / 7,914,424 B; staging-cape-jones 15 files / 37,930,757 B), exact match with the manifest counts block (files_pulled 58, total_bytes 115629453). Previews: 209 PNG files in previews/, matching previews_rendered 209.

## Pages live check
- browser.open fetch of https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : failed, Page not found (HTTP 404, consistent with no Pages site).
- Delegated read-only browser task (browser-task:a83ce70e-27de-56ad-812a-5f073cc15ddc, ran 2:49-2:49 PM CST 2026-12-05, 20:49-20:49 UTC, single load, no clicks/sign-in/downloads): final URL unchanged; page title "Site not found - GitHub Pages"; main heading "404" ("There isn't a GitHub Pages site here."); error page, not a game/app; no JS bundle filename present. Confirms the 404. Pages live 0/1 = 0%. No playable/deployable claim. No JS bundle to compare vs last published build (none published; gh-pages branch absent).
- Pages rebuild path check: ~/workspace/mochiichao-work/pages-build/main-clone does NOT exist (ls: No such file or directory, verified firsthand this run). A Pages publish therefore still needs a fresh clean clone + build + dist-only orphan gh-pages publish preserving boot-sounds/ per standing rules; not attempted in this verification run (one step per run).

## Other-lane activity noted (not this lane, no duplicate)
- Animation-wiring lane: BATCH-ANIMW-0037-DANCE-SUMMARY.md is the latest ANIMW summary (landed during this run), no land slot claimed.
- Sprite Art lane 14:46 CST check (run-log-20261205-1446-sprite-art.md) and UI-art show-and-tell 14:38 CST (ui-art-show-and-tell-2026-12-05-1438.md) present; no newer sprite-art/UI-art run files since.
- Human lane: no new batch this run, held items unchanged.

## Counts before this land write
- At run start (before probes): lane-home entries 4,748; BATCH-*.md 2,915; BATCH-*-LAND-SUMMARY.md 466.
- Immediately before this write (2026-12-05T20:49:41Z): lane-home entries 4,750 (parent-probe-1445w-b.txt added by this run, plus BATCH-ANIMW-0037-DANCE-SUMMARY.md landed by the animation-wiring lane during this run); BATCH-*.md 2,916; BATCH-*-LAND-SUMMARY.md 466. BATCH-3013 absent, BATCH-3014 absent.

## Owed / blocked (with percentages, per Mars percentage rule)
- Retargeted: 0/128 = 0% (requires target-rig render, outside local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in 13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404; pages-build/main-clone absent).
- Open PRs total: 14 (incl. #428/#429 + teardown/stage PRs #47-#58, #312).
- Re-land queue still owed (per parent handling log): 2524 AP, 2531 AP, 2532 DANCE.
- Sprite-art lane owed (carried from BATCH-3012, unchanged this run, not re-measured here): distinct-walk-complete 33/51 = 65%; retarget 70/125 = 56%; walk frames 15/50 = 30%; EEVEE textured proof 0/2 = 0%. Phase A PR gated on gate-definition decision staged for Mars.
- Title lane owed (carried from BATCH-3012): second action shot 0/10 = 0%; live animated show playtest blocked by Pages 404; held Gabu forest-fill + Kittember night decisions for Mars.
- Creature Mode owed (carried from BATCH-3012): live playtest blocked by Pages 404 (no Pages build containing PR #87 published).
- Body step-3 items (a)-(j) remain blocked the same way: playtests (a, j) need a published Pages build (0/1 = 0% live); held Mars decisions gate the rest. No PR merged since last check to unblock them.
- Next batch in chain: 3014 RUN.

## New files created by this run (new filenames only)
- hidden_files/parent-probe-1445w-a.txt (56 B)
- lane home parent-probe-1445w-b.txt (56 B)
- hidden_files/parent-bulk-1445w.txt (5,500 B)
- hidden_files/fetch_upstream_3013_run1445w.py (3,373 B)
- hidden_files/wh_batch3013_walk_run1445w_upstream.json (9,200 B)
- hidden_files/check_loader_3013_run1445w.mts (2,390 B)
- hidden_files/interim-3013-run1445w.md (checkpoint)
- lane home BATCH-3013-WALK-LAND-SUMMARY.md (this file)
- /tmp/loader3013_run1445w.txt (3,162 B, loader output capture, ephemeral)
- /tmp/fetch3013_run1445w.txt (fetch stdout capture, ephemeral)

## Next batch
3014 RUN.
