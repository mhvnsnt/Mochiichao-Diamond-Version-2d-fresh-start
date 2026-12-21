# CHECKONLY-2909 WALK — animation-wiring worker animw0717 (corroboration, not a duplicate land)

Date: 2026-12-05 07:17 CST scheduled run (job mochiichao-animation-wiring-continue, worker tag animw0717)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
CORROBORATED — BATCH-2909 WALK was already landed by the parallel parent lane (walk0715parent) at 13:17 UTC while this run was verifying. This run did NOT overwrite it and did NOT create a duplicate land summary. All figures below were re-derived firsthand by this worker and match the landed file exactly. Local staging only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2909* absent at this run's start (ls rc=2). On recheck immediately before this run's planned land write, BATCH-2909-WALK-LAND-SUMMARY.md existed (9,757 B, 89 lines, md5 26e73eec8a5359a04e7281a913105fa9, mtime Dec 5 13:17 UTC). Duplicate land therefore suppressed; this check-only file is the record instead.
- Previous batch verified firsthand: BATCH-2908-GUARD-LAND-SUMMARY.md — 8,584 B, 85 lines, md5 c6cc0f4244dd3462ac7e3357bd024879.
- Landed 2909 verified firsthand (read fully): chain 2908 GUARD -> 2909 WALK -> next 2910 RUN.
- BATCH-2910* absent at end of this run (ls rc=2). Next batch remains 2910 RUN for the next run.

## Gate probes (all rc=0)
- hidden_files/probe-2909-animw0717-hidden.txt — create rc=0 + append rc=0, 70 B, md5 1b566f604e2d5b929e2633a79b089998.
- lane home probe-2909-animw0717-lane.txt — create rc=0 + append rc=0, 66 B, md5 d7a4d1908f3528b7f1acb38e18bb0f7e.
- hidden_files/bulk-2909-animw0717.txt — 5,500 B, md5 03b5d894df176586768f4c8e4986f1a3, rc=0.
- GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch (this worker, firsthand)
- Script: hidden_files/fetch_upstream_2909_animw0717_worker.py — 3,034 B, 61 lines, md5 6a7a04db4a89da90e621c1f3c00a2f50 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler).
- Output: hidden_files/wh_batch2909_animw0717_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent wh_batch2909_walk0715parent_upstream.json (cmp_rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889.
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files: src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, firsthand)
- Script: hidden_files/check_loader_2909_animw0717_worker.mts — 2,390 B, 25 lines, md5 6e54bf362cb9d2479621843428ebd66e, bun run rc=0.
- Total clips: 128. human-player 88/88 resolved, human-npc 88/88 resolved.
- WALK first-resolved both slots: quat-walk, Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk count: 3 (index 1 quat-walk, index 114 cj-walk-02-01 frames 1-344, index 115 cj-walk-07-01 frames 1-317).
- Family walk count: 7 (adds index 37 quat-crouch-walk, 72 quat-walk-formal, 109 ual2-walk-carry, 113 ual2-walk-zombie). All verified-direct-preview.
- pending_not_wired: 3 — intro reason_len 1687, attack-kick (from 143_24) 1227, A_TPose 143; pendingReason lengths match exactly.
- Retarget pending: 128/128 = 100% pending (0/128 retargeted).
- GUARD corroboration of 2908: cmu-guard-13-17 both slots, frames 3176-3296 TRIM (preview 3236), previews/b2-guard-1317-3236.png.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride, one leg forward planted, other trailing, arms at sides. Not T-pose. PASS walk.
- previews/b5-walk-0201-173-side.png — 319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side view, legs split in stride. Not T-pose. PASS walk.
- previews/b5-walk-0701-159-side.png — 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view, stepping pose. Not T-pose. PASS walk.
- previews/b3-quat-Crouch_Fwd_Loop.png — 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin crouched forward, knees bent, hands low. Not T-pose. PASS crouch-walk.
- previews/b3-quat-Walk_Formal_Loop.png — 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal stride, arms stiff at sides. Not T-pose. PASS walk-formal.
- previews/b4-ual2-Walk_Carry_Loop.png — 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin mid-stride carrying, hands forward at waist. Not T-pose. PASS walk-carry.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Gold mannequin hunched shambling stride, head down. Not T-pose. PASS walk-zombie.
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure boxing guard hold. Not T-pose. PASS guard (corroborates 2908).
- Eye-check: strict 3/3 = 100% PASS; family 7/7 = 100% PASS; guard 1/1 = 100% PASS.

## Manifest integrity (unchanged, firsthand md5sum at start and end)
- wiring-manifest.json — 5fea771be977af36996052af5091355d (158,555 B).
- INVENTORY.md — a34f1491b0711723af27593d4d720659 (64,015 B).
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B).
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35 (318,263 B).

## Pages / PR status (no playable or deployable claim)
- Pages curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404, 9,115 B, title Site not found - GitHub Pages.
- gh-pages branch: HTTP 404. Fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed. Western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155.
- Open PRs: 14, PR #428 / #429 pending Mars (0/2 merged).

## Counts (this worker, measured)
- At start: lane-home entries 4,470; BATCH-*.md 2,794; BATCH-*-LAND-SUMMARY.md 362.
- After parent 2909 land + this worker probe: lane-home entries 4,472; BATCH-*.md 2,795; LAND-SUMMARY 363.

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 — intro, attack-kick (from 143_24), A_TPose.
- Upstream wiring: 62/62 = 100% unchanged, 0% changed, nothing new to wire.
- Pages: 0/1 = 0% published (404).
- WALK: strict 3/3 = 100% PASS, family 7/7 = 100% PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe-2909-animw0717-hidden.txt (70 B), lane home probe-2909-animw0717-lane.txt (66 B), hidden_files/bulk-2909-animw0717.txt (5,500 B).
- hidden_files/fetch_upstream_2909_animw0717_worker.py (3,034 B), hidden_files/wh_batch2909_animw0717_upstream.json (9,200 B), hidden_files/check_loader_2909_animw0717_worker.mts (2,390 B).
- CHECKONLY-2909-WALK-animw0717.md in lane home (this file).

Next: 2910 RUN.
