# BATCH-2903 DANCE LAND SUMMARY — animation-wiring run animw0647

Date: 2026-12-05 06:47 CST scheduled run (job mochiichao-animation-wiring-continue, run animw0647)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented, no manifest edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2903* did not exist before this run's write (verified firsthand: ls No such file at start; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2902-RUN-LAND-SUMMARY.md — 7,602 B, 78 lines, md5 d96496245ffea6f50ab797395996b43e (read fully firsthand, wc/md5 verified in this run). It records chain 2901 WALK -> 2902 RUN -> next 2903 DANCE. This run did not claim the 2902 slot; it independently corroborated 2901 WALK firsthand via the loader check below (WALK first-resolved quat-walk both slots).
- Chain: 2902 RUN -> 2903 DANCE -> next 2904 GUARD.

## Gate probes (all rc=0)
- hidden_files/worker-probe-animw0647-a.txt — create rc=0 + append rc=0, 54 B, md5 c424acafc797e8b8bfae71fd47f7a496.
- lane home worker-probe-animw0647-b.txt — create rc=0 + append rc=0, 54 B, md5 e894e1c666b5df5ff9b8cb045f00dcf5.
- hidden_files/worker-bulk-animw0647.txt — 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0, and fetch /user returned the same, rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2903_animw0647.py — 3,049 B, 57 lines, md5 bb542f058bba2b5fb3cda7698d36ba64 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-animw0647-batch2903). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2903_animw0647_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs wh_batch2902_run0522_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented, no manifest edits.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2903_animw0647.mts — 2,575 B, 26 lines, md5 605455c68d0fd8c415804e4434b56644, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- DANCE first-resolved, both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- WALK first-resolved (corroborates 2901), both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action dance count: 3.
  - index 28 — cmu-dance-lambada — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- DANCE family count (action/id/clip_name contains dance): 3.
  - index 28 — cmu-dance-lambada — action dance (same as strict).
  - index 39 — quat-dance — action dance (same as strict).
  - index 126 — cj-dance-15-04 — action dance (same as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.

## DANCE eye-check (muse.read, firsthand)
- previews/b2-dance-lambada-36.png — PASS. Grey stick figure in a dance step: arms wide (one raised overhead, one extended sideways), legs in a stepping pose with one foot lifted, torso upright. Dance pose, not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS with the manifest's own caveat: mid-frame alone reads as a standing step (arms slightly out, mid-stride), so verified across the arc — 0.25 (previews/b3-quat2-Dance_Loop-0_25.png, 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) and 0.75 (previews/b3-quat2-Dance_Loop-0_75.png, 389,479 B, md5 1019c8997737a573ecf24fa0a8632601) show the opposite stepping beats of the loop. Gold mannequin, dance loop, not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render (front x-y + side z-y panels, no Blender) of the 15_04 dance window at source frame 12800: arms raised above head height, legs in a stepping split. Dance-window pose, not T-pose, not broken. 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Eye-check: strict 3/3 PASS = 100%; family 3/3 PASS = 100%.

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
- Wiring upstream: 62/62 = 100% (0 changed vs 2902 baseline; nothing new to wire).
- DANCE strict: 3/3 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-animw0647-a.txt (54 B), worker-probe-animw0647-b.txt in lane home (54 B), hidden_files/worker-bulk-animw0647.txt (5,500 B).
- hidden_files/fetch_upstream_2903_animw0647.py (3,049 B), hidden_files/wh_batch2903_animw0647_upstream.json (9,200 B), hidden_files/check_loader_2903_animw0647.mts (2,575 B).
- BATCH-2903-DANCE-LAND-SUMMARY.md in lane home (this file).

Next: 2904 GUARD.
