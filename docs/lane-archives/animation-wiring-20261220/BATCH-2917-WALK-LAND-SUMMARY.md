# BATCH-2917 WALK LAND SUMMARY — animation-wiring run run0745w

Date: 2026-12-05 07:45 CST autonomous-continue run (job mochiichao-autonomous-continue, tag run0745w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2917-WALK-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked before write, rc=2; final recheck immediately before write, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2916-GUARD-LAND-SUMMARY.md — 8,658 B, 85 lines, md5 724396d2072a0836d96ebd41a084de5b.
- Parent baseline re-verified firsthand: wh_batch2917_walk0745parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Chain: 2916 GUARD -> 2917 WALK -> next 2918 RUN.

## Gate probes (all rc=0)
- hidden_files/probe_run0745w_hf_2917.txt — create rc=0 + append rc=0, 60 B, md5 c233bdf38a5a8c2a320349c949770f32. Contents verified with cat: two lines.
- lane home probe_run0745w_lane_2917.txt — create rc=0 + append rc=0, 64 B, md5 0360d21216dc7fc6d79385401225bb0a. Contents verified with cat: two lines.
- hidden_files/bulk_run0745w_2917.txt — exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796478303.
- Connector check firsthand: github_api.py me returned mhvnsnt id 197314870.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2917_run0745w.py — 3,266 B, 67 lines, md5 b78ecccd8654581f35397f59ea4e0667 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler, User-Agent Muse-GitHub-Api-2917-run0745w). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2917_walk_run0745w_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2917_walk0745parent_upstream.json (cmp_identical, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand). Pages API /pages: HTTP 404 Not Found (firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, firsthand)
- Script: hidden_files/check_loader_2917_run0745w.mts — 2,390 B, 25 lines, md5 4bd3a08bac087ad01add4d5d20826415 (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun 1.4.4, run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- WALK first-resolved both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk count: 3 — index 1 quat-walk (above), index 114 cj-walk-02-01 clip_name 02_01 (cape-jones motion) frames 1-344 preview previews/b5-walk-0201-173-side.png verified-direct-preview, index 115 cj-walk-07-01 clip_name 07_01 (cape-jones motion) frames 1-317 preview previews/b5-walk-0701-159-side.png verified-direct-preview.
- Family walk count: 7 — index 1 quat-walk action=walk (above), index 37 quat-crouch-walk action=crouch-walk clip_name Crouch_Fwd_Loop frames 0-48 preview previews/b3-quat-Crouch_Fwd_Loop.png, index 72 quat-walk-formal action=walk-formal clip_name Walk_Formal_Loop frames 0-32 preview previews/b3-quat-Walk_Formal_Loop.png, index 109 ual2-walk-carry action=walk-carry clip_name Walk_Carry_Loop frames 0-48 preview previews/b4-ual2-Walk_Carry_Loop.png, index 113 ual2-walk-zombie action=walk-zombie clip_name Zombie_Walk_Fwd_Loop frames 0-32 preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png, index 114 cj-walk-02-01 (above), index 115 cj-walk-07-01 (above). All verified-direct-preview.
- pending_not_wired: 3 — intro (reason_len 1687, pendingReason_len 1687), attack-kick (from 143_24) (reason_len 1227, pendingReason_len 1227), A_TPose (reason_len 143, pendingReason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- GUARD corroboration of 2916: GUARD first-resolved both slots = cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride walk: one leg forward with foot planted, trailing leg bent behind, arms hanging naturally at sides with slight swing, torso upright. Not T-pose. PASS walk (strict).
- previews/b5-walk-0201-173-side.png — 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure in side view mid-stride: legs split wide, front leg reaching forward, back leg trailing with bent knee, arms swung opposite to legs. Not T-pose. PASS walk (strict).
- previews/b5-walk-0701-159-side.png — 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure in side view mid-stride: legs split with one knee bent forward and other leg extended back, arms angled along the body in swing. Not T-pose. PASS walk (strict).
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard stance: both arms raised with fists up near face level, knees bent, legs apart in staggered stance. Not T-pose. PASS guard (corroborates 2916).
- previews/b3-quat-Crouch_Fwd_Loop.png — 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin in deep crouch moving forward: torso pitched down, knees deeply bent, arms hanging low toward the ground, legs in crouched stride. Not T-pose. PASS crouch-walk (family).
- previews/b3-quat-Walk_Formal_Loop.png — 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin in upright formal walk: mid-stride with one leg forward, arms straight at sides, posture tall and composed. Not T-pose. PASS walk-formal (family).
- previews/b4-ual2-Walk_Carry_Loop.png — 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking while carrying: both arms bent forward in front of the body as if holding a load, legs mid-stride with one foot lifted. Not T-pose. PASS walk-carry (family).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin in hunched zombie lurch: head drooped, torso bent forward, arms dangling, legs in uneven dragging stride. Not T-pose. PASS walk-zombie (family).
- Eye-check: strict 3/3 = 100% PASS; family 7/7 = 100% PASS; guard corroboration 1/1 = 100% PASS.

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
- Lane-home entries: 4,492 (4,491 at run start, matching parent baseline; +1 for this run's lane probe file).
- BATCH-*.md: 2,802.
- BATCH-*-LAND-SUMMARY.md: 370 (before this write; 371 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- WALK eye-checks: strict 3/3 = 100% PASS; family 7/7 = 100% PASS; guard corroboration 1/1 = 100% PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe_run0745w_hf_2917.txt (60 B), lane home probe_run0745w_lane_2917.txt (64 B), hidden_files/bulk_run0745w_2917.txt (5,500 B).
- hidden_files/fetch_upstream_2917_run0745w.py (3,266 B), hidden_files/wh_batch2917_walk_run0745w_upstream.json (9,200 B).
- hidden_files/check_loader_2917_run0745w.mts (2,390 B).
- BATCH-2917-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2918 RUN.
