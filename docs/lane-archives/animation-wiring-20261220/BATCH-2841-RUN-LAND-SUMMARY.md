# BATCH 2841 RUN — LAND SUMMARY (local staging only)

- Batch: 2841 RUN
- Worker series: run0225
- Run: autonomous-continue, 2026-12-05 02:25 CST (scheduled_for_local Sat 2026-12-05 02:25:40 CST America/Chicago)
- Worker session verification time: Sat Dec 5 08:26 UTC 2026 (from `date -u` in this session)
- Method: LOCAL-STAGING-ONLY verification record. No push, no PR, no repo writes, no commits, no deletions, no overwrites.

## Duplicate guard (firsthand)
- `ls ~/workspace/mochiichao-work/western-heart-anims/BATCH-2841*` → No such file or directory (clear).
- Directory entry count at check time: 4274 entries total.

## Write probes (firsthand, under hidden_files/)
All under ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/:
- batch2841-run0225-probe-a.txt — create rc=0, append rc=0, 94 bytes, md5 b47e2e44ad63e61d597c1afbaac55f1b. Contents verified by read-back: line 1 "batch2841-run0225 probe A create 2026-12-05 02:25 CST autonomous-continue", line 2 "probe A append line".
- batch2841-run0225-probe-b.txt — create rc=0, append rc=0, 53 bytes, md5 c1f99cb0dc23a0523bc45073493289ab. Contents verified by read-back: line 1 "batch2841-run0225 probe B create", line 2 "probe B append line".
- batch2841-run0225-bulk.txt — 5500 bytes, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0.
- No EDQUOT or write failure observed in this session.

## Loader / RUN verification (firsthand)
Source files read in ~/workspace/mochiichao-work/western-heart-anims/:
- wiring-loader.ts — 10850 bytes. Draft staging loader: loadManifest() + playClip(character, action) with verification ranking (verified-direct-preview rank 0 first), listActions(), pendingReason(). Header states STAGING DRAFT — NOT game integration; retarget_status pending for all clips.
- wiring-manifest.json — 158555 bytes. batch field: "Stage 2 Batch 1 + Batch 2 + Batch 3 + Batch 4 + Batch 5 + Batch 6 + Batch 7 + Batch 8". Total clips: 128. Distinct actions: 88.
- INVENTORY.md — 64015 bytes (present, untouched).

RUN action entry (action == "run"): 2 clips total.
1. id=quat-run, clip_name=Sprint_Loop, frames=0-16, verification=verified-direct-preview, characters=[human-player, human-npc], staged_path=staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, manifest bytes=2459987, exists on disk=true, disk bytes=2459987 (match).
2. id=cj-run-02-03, clip_name=02_03 (cape-jones motion), frames=1-174, verification=verified-direct-preview, characters=[human-player, human-npc], staged_path=staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh, manifest bytes=135012, exists on disk=true, disk bytes=135012 (match).

Loader check script: hidden_files/check_run_2841.mjs (replicates wiring-loader playClip ranking against wiring-manifest.json), log hidden_files/check_run_2841.log, node rc=0:
- human-player run => quat-run Sprint_Loop frames=0-16, matches=2, exists=true, disk_bytes=2459987 == manifest_bytes=2459987, verification=verified-direct-preview.
- human-npc run => same quat-run resolution.
- RUN clips total=2, both staged files exist with manifest-matching sizes.
Scope note: loader resolution + file existence + sizes only, per task. No frame-content/eyes claim is made by this run.

## Upstream state via GitHub API (firsthand, this session)
Fetched via custom.github-api connector helper (github_api.py read) for repo mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start; raw JSON saved under hidden_files/ (upstream_2841_main.json, upstream_2841_pulls.json, upstream_2841_branches.json, upstream_2841_ghpages.json, upstream_2841_mainbranch.json). Authenticated user check: login mhvnsnt.
- Main head SHA: 4d43886e6b0122c8160409a41c6a2b096ec63fed
- Main head commit: "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)", committer date 2026-12-05T02:59:21Z. Branch "main" read confirms same commit SHA.
- Open PRs: 14 total — #429, #428, #312, #58, #57, #56, #55, #54, #53, #52, #51, #49, #48, #47 (titles in upstream_2841_pulls.json).
- gh-pages branch: NOT FOUND — GET /branches/gh-pages returned 404 "Branch not found" (upstream_2841_ghpages.json). Branches list first page (100 entries) also contains no gh-pages and no main (alphabetical page); main confirmed via direct branch read above.
- No rate-limit error observed; all reads rc=0 except the expected gh-pages 404.

## Disk counts (derived firsthand in this session)
- ~/workspace/mochiichao-work/western-heart-anims/ total entries: 4274
- *LAND* files present before this write: 294
- *.md files: 2737
- BATCH-28* files: 52
- staging/ size: 67M; staging-cape-jones/ size: 37M (du -sh)

## Explicit scope statements
- LOCAL STAGING ONLY: this land record is a verification summary on local disk. No repo writes were made — no push, no PR opened/merged, no commits, no deletions, no overwrites of existing files.
- Manifest / INVENTORY / loader untouched: wiring-manifest.json, INVENTORY.md, and wiring-loader.ts were read only, never modified by this run.
- Playable/deployable NOT claimed: this run proves loader resolution + staged file existence/sizes for the RUN action only. No build, deploy, or playtest was run or claimed.
- No held items decided: no held confirmation item was decided, changed, or guessed in this run.
