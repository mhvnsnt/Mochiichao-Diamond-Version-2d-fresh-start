# BATCH-2895 DANCE LAND SUMMARY — animation-wiring land worker run0497

Date: 2026-12-05 06:15 CST autonomous-continue run (worker series run0497)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2895* did not exist before this run (verified firsthand: ls No such file at start, exit 2; rechecked immediately before write, still absent). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2894-RUN-LAND-SUMMARY.md — 6,994 B, 75 lines, md5 5e236372bd4f5d0cddf9e9f14d953ce9 (re-measured firsthand, matches parent measure). Read fully firsthand; it records chain 2893 WALK -> 2894 RUN -> next 2895 DANCE.
- Chain: 2894 RUN -> 2895 DANCE -> next 2896 GUARD.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0497-a.txt — create rc=0 + append rc=0, 60 B, md5 2ee60f2ab10c171d7800c53e356bdbd6.
- lane home worker-probe-run0497-b.txt — create rc=0 + append rc=0, 60 B, md5 97debfe3200bd8c617e33cf1d8c3fbb0.
- hidden_files/worker-bulk-run0497.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2895_run0497_worker.py — 3,000 B, 55 lines, md5 c64c5c14fbc9965650e34c1bb766c775 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0497-batch2895). Dir list: same 6 dirs as parent script fetch_upstream_2895_run0615_parent.py (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2895_run0497_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs hidden_files/wh_batch2895_run0615parent_upstream.json (rc=0, same md5) and vs hidden_files/wh_batch2894_run0492_worker_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged) vs both baselines. Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2895_run0497_worker.mts — 2,289 B, 23 lines, md5 c81a6f2176f7b6d4dc6f4a588f0ba927, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- DANCE first-resolved, both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict action dance count: 3.
  - index 28 — cmu-dance-lambada — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- DANCE family count (action/id/clip_name contains dance, case-insensitive): 3 (same 3 clips as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.

## DANCE eye-check (muse.read, firsthand)
- previews/b2-dance-lambada-36.png — PASS. Grey stick figure in lambada dance pose: one arm raised bent overhead, opposite arm extended out to the side, torso twisted, legs staggered with one foot lifted off the floor. Dance pose, not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS. Orange/gold mannequin in dance-loop groove stance: knees bent, fists held at waist height, head tilted down, weight settled mid-bounce. Dance pose, not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render (front x-y + side z-y panels, source frame 12800): arms raised and crossed, legs apart and bent in a dance-window pose. Dance pose, not T-pose, not broken. 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Eye-check: 3/3 PASS = 100% (family 3/3 = 100%; strict 3/3 = 100%).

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
- Wiring upstream: 62/62 = 100% (0 changed vs 2894 baseline and vs parent baseline; nothing new to wire).
- DANCE strict: 3/3 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0497-a.txt (60 B), worker-probe-run0497-b.txt in lane home (60 B), hidden_files/worker-bulk-run0497.txt (5,500 B).
- hidden_files/fetch_upstream_2895_run0497_worker.py (3,000 B), hidden_files/wh_batch2895_run0497_worker_upstream.json (9,200 B), hidden_files/check_loader_2895_run0497_worker.mts (2,289 B).
- BATCH-2895-DANCE-LAND-SUMMARY.md in lane home (this file).

Next: 2896 GUARD.
