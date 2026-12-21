# BATCH-2910 RUN LAND SUMMARY — autonomous-continue parent run0720parent

Date: 2026-12-05 07:20 CST autonomous-continue run (job mochiichao-autonomous-continue, parent tag run0720parent)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2910-RUN-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2909-WALK-LAND-SUMMARY.md — 9,757 B, 89 lines, md5 26e73eec8a5359a04e7281a913105fa9.
- Parent baseline re-verified firsthand: wh_batch2909_walk0715parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Chain: 2909 WALK -> 2910 RUN -> next 2911 DANCE.

## Gate probes (all rc=0)
- hidden_files/probe-2910-run0720parent-hidden.txt — create rc=0 + append rc=0, 102 B, md5 9abf1e9c2e20fa59cde606328793ffa9.
- lane home probe-2910-run0720parent-lane.txt — create rc=0 + append rc=0, 98 B, md5 00f36da42a2c14cfbf0e0c6c23a86121.
- hidden_files/bulk-2910-run0720parent.txt — 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796471031 unchanged (no reboot since 07:15 run).

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2910_run0720parent.py — 3,030 B, 61 lines, md5 3f70355144e401dc91d63de31d586d1a (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2910_run0720parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2909_walk0715parent_upstream.json (cmp_rc=0, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.
- All upstream / repo-state values match parent expectations exactly. No mismatch.

## Loader check (bun, firsthand)
- Script: hidden_files/wh_batch2910_run0720parent_loader_check.mts — 2,549 B, 25 lines, md5 b30b1c85993d58724ee7ce1692a84dd3 (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- RUN first-resolved both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run count: 2 — index 2 quat-run (above), index 116 cj-run-02-03 clip_name 02_03 (cape-jones motion) frames 1-174 preview previews/b5-run-0203-88-side.png verified-direct-preview.
- Family run count: 3 — index 2 quat-run action run, index 45 quat-jog action jog Jog_Fwd_Loop frames 0-22 preview previews/b3-quat-Jog_Fwd_Loop.png, index 116 cj-run-02-03 action run. All verified-direct-preview.
- pending_not_wired: 3 — intro (reason_len 1687), attack-kick (from 143_24) (reason_len 1227), A_TPose (reason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- WALK corroboration of 2909: WALK first-resolved both slots = quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/run.png — 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting: torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving and rear leg kicked back. Not T-pose. PASS run.
- previews/b5-run-0203-88-side.png — 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray stick figure side view running: legs in wide split stride, arms bent in running pump. Not T-pose. PASS run.
- previews/b3-quat-Jog_Fwd_Loop.png — 375,217 B, md5 21f7f64b657adb00ff037103f3517723. Gold mannequin jogging forward: legs mid-stride, arms pumped bent at sides. Not T-pose. PASS run-family (jog).
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride walk: one leg forward planted, the other trailing lifted, arms down at sides swinging. Not T-pose. PASS walk (corroborates 2909).
- Eye-check: strict 2/2 = 100% PASS; family 3/3 = 100% PASS; walk corroboration 1/1 = 100% PASS.

## Manifest integrity (unchanged, firsthand md5sum)
- wiring-manifest.json — 5fea771be977af36996052af5091355d (158,555 B).
- INVENTORY.md — a34f1491b0711723af27593d4d720659 (64,015 B).
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B).
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35 (318,263 B).
- All four match expected values exactly. No mismatch.

## Pages / PR status (no playable or deployable claim)
- Pages curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Pages API /pages: HTTP 404 Not Found (firsthand). gh-pages branch: HTTP 404 Not Found (via API).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed.
- Western-heart main head: 39c142e5add6e38fc4afa3833681181f5ea13155.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.

## Counts (my measured, before this land write)
- Lane-home entries: 4,474.
- BATCH-*.md: 2,795.
- BATCH-*-LAND-SUMMARY.md: 363 (before this write; 364 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- RUN: strict 2/2 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe-2910-run0720parent-hidden.txt (102 B), lane home probe-2910-run0720parent-lane.txt (98 B), hidden_files/bulk-2910-run0720parent.txt (5,500 B).
- hidden_files/fetch_upstream_2910_run0720parent.py (3,030 B), hidden_files/wh_batch2910_run0720parent_upstream.json (9,200 B).
- hidden_files/wh_batch2910_run0720parent_loader_check.mts (2,549 B).
- BATCH-2910-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2911 DANCE.
