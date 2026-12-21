# BATCH-2915 DANCE LAND SUMMARY — animation-wiring run animw0737

Date: 2026-12-05 07:37 CST scheduled run (job mochiichao-animation-wiring-continue, tag animw0737)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2915-DANCE-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2914-RUN-LAND-SUMMARY.md — 7,064 B, 85 lines, md5 867bb2a096dca46da402789618d84292. Note: 2914 RUN was landed by the parallel worker run0735w during this run (file appeared between this run's start check and its gate step); this run verified it firsthand and advanced to 2915 DANCE rather than duplicating 2914.
- Parent baseline re-verified firsthand: wh_batch2914_run_run0735w_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Chain: 2914 RUN -> 2915 DANCE -> next 2916 GUARD.

## Gate probes (all rc=0)
- hidden_files/probe-2915-animw0737-hidden.txt — create rc=0 + append rc=0, 87 B, md5 42c48b48fe67d23ae1ad37d33dd85e98.
- lane home probe-2915-animw0737-lane.txt — create rc=0 + append rc=0, 83 B, md5 75bbae42b093d95f3830ba1bb83f74de.
- hidden_files/bulk-2915-animw0737.txt — 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796471031 unchanged (no reboot since 07:35 run).
- Connector check firsthand: github_api.py me returned mhvnsnt id 197314870.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2915_animw0737.py — 3,265 B, 67 lines, md5 f4b18d1a43fc6824328dd29b36a3d899 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2915_animw0737_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2914_run_run0735w_upstream.json (cmp_rc=0, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand). Pages API /pages: HTTP 404 Not Found (firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.
- All upstream / repo-state values match parent expectations exactly. No mismatch.

## Loader check (bun, firsthand)
- Script: hidden_files/wh_batch2915_animw0737_loader_check.mts — 2,394 B, 25 lines, md5 e6d452b94002b53524e9ec30dfd976d9 (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun 1.4.4, run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- DANCE first-resolved both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict dance count: 3. Family dance count: 3 — index 28 cmu-dance-lambada (above), index 39 quat-dance clip_name Dance_Loop frames 0-24 preview previews/b3-quat-Dance_Loop.png verified-direct-preview, index 126 cj-dance-15-04 clip_name 15_04 dance loop frames 12625-13100 (preview 12800) preview previews/b1073-dance-1504-12800.png verified-fk-stick-render.
- pending_not_wired: 3 — intro (reason_len 1687), attack-kick (from 143_24) (reason_len 1227), A_TPose (reason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- RUN corroboration of 2914: RUN first-resolved both slots = quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/b2-dance-lambada-36.png — 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance: arms raised and bent asymmetrically, legs apart with bent knees, torso twisted. Not T-pose. PASS dance.
- previews/b3-quat-Dance_Loop.png — 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Gold mannequin in dance-ready bounce: knees bent, fists held at waist height, head down. Not T-pose. PASS dance.
- previews/b1073-dance-1504-12800.png — 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. FK stick render (front x-y / side z-y plots, labelled "15_04 dance window, source frame 12800"): skeleton joints with arms up/out asymmetrically, legs spread. Not T-pose. PASS dance (stick-render format).
- previews/run.png — 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting: torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving and rear leg kicked back. Not T-pose. PASS run (corroborates 2914).
- Eye-check: strict 3/3 = 100% PASS; family 3/3 = 100% PASS; run corroboration 1/1 = 100% PASS.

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
- Lane-home entries: 4,486.
- BATCH-*.md: 2,800.
- BATCH-*-LAND-SUMMARY.md: 368 (before this write; 369 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- DANCE: strict 3/3 = 100% eye-checked PASS (2 verified-direct-preview + 1 verified-fk-stick-render); family 3/3 = 100% eye-checked PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe-2915-animw0737-hidden.txt (87 B), lane home probe-2915-animw0737-lane.txt (83 B), hidden_files/bulk-2915-animw0737.txt (5,500 B).
- hidden_files/fetch_upstream_2915_animw0737.py (3,265 B), hidden_files/wh_batch2915_animw0737_upstream.json (9,200 B).
- hidden_files/wh_batch2915_animw0737_loader_check.mts (2,394 B).
- BATCH-2915-DANCE-LAND-SUMMARY.md in lane home (this file).

Next: 2916 GUARD.
