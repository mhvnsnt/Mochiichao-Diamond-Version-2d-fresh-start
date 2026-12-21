# BATCH-2894 RUN LAND SUMMARY — animation-wiring land worker run0492

Date: 2026-12-05 06:10 CST autonomous-continue run (worker series run0492)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2894* did not exist before this run (verified firsthand: ls No such file at start, exit 2; rechecked immediately before write, still absent). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2893-WALK-LAND-SUMMARY.md — 11,118 B, 89 lines, md5 22bfb56e5006bcbaa6303dc6f3fb0ee2. Read fully firsthand; it records chain 2892 GUARD -> 2893 WALK -> next 2894 RUN.
- Chain: 2893 WALK -> 2894 RUN -> next 2895 DANCE.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0492-a.txt — create rc=0 + append rc=0, 64 B, md5 3ffe684bd9dfb7b7c2a134dae45be936.
- lane home worker-probe-run0492-b.txt — create rc=0 + append rc=0, 64 B, md5 f597097da1e80c2dd4ac97fdc0b26cf0.
- hidden_files/worker-bulk-run0492.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2894_run0492_worker.py — 2,981 B, 55 lines, md5 9a41f90b44b5694787e492cdb12026bc (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0492-batch2894). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2894_run0492_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs hidden_files/wh_batch2894_run0610parent_upstream.json (rc=0, same md5) and vs hidden_files/wh_batch2893_animw0607_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged) vs both baselines. Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2894_run0492_worker.mts — 2,273 B, 23 lines, md5 7fe908a64fcf6aa643bbf31ae579dc80, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run): 2 (same 2 clips as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Orange mannequin in sprint pose: torso leaning forward, one leg driving forward/down toward the ground, opposite leg trailing bent behind, arms bent in a running pump at the sides. Run pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick figure side view in run stride: legs scissored wide with one leg forward bent and one extended back, arms bent in counter-swing. Run pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS = 100% (family 2/2 = 100%; strict 2/2 = 100%).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed vs 2893 baseline and vs parent baseline; nothing new to wire).
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0492-a.txt (64 B), worker-probe-run0492-b.txt in lane home (64 B), hidden_files/worker-bulk-run0492.txt (5,500 B).
- hidden_files/fetch_upstream_2894_run0492_worker.py (2,981 B), hidden_files/wh_batch2894_run0492_worker_upstream.json (9,200 B), hidden_files/check_loader_2894_run0492_worker.mts (2,273 B).
- BATCH-2894-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2895 DANCE.
