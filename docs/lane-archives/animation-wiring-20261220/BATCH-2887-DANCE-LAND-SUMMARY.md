# BATCH-2887 DANCE LAND SUMMARY — autonomous-continue run run0467

Date: 2026-12-05 05:45 CST autonomous-continue run (job mochiichao-autonomous-continue, worker series run0467)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2887-DANCE-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at start and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2886-RUN-LAND-SUMMARY.md — 7,079 B, 78 lines, md5 ac73cbfc3a0e4af0e62a9a3fa9acda38. Read fully firsthand; it records chain 2885 WALK -> 2886 RUN -> next 2887 DANCE.
- Chain: 2886 RUN -> 2887 DANCE -> next 2888 GUARD.

## Gate probes (all rc=0)
- hidden_files/animw2887w0467a.txt — create rc=0 + append rc=0, 46 B, md5 731d3cb6f100ec59059e4b8f8626bd51.
- lane home animw2887w0467b.txt — create rc=0 + append rc=0, 46 B, md5 98e554389357341bc71911c1a135ed85.
- hidden_files/animw2887w0467bulk.txt — 5,500 B bulk, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2887_run0467_worker.py — 2,941 B, 54 lines, md5 d7879e768e35e9776252b43f1ceaf4ed (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0467-batch2887). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as parent script fetch_upstream_2887_run0545_parent.py, read firsthand.
- Worker output: hidden_files/wh_batch2887_run0467_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2887_run0545_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2887_run0467_worker.mts — 2,288 B, 23 lines, md5 97c91873b90bea83505e9bcbc5fd5dec, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- DANCE first-resolved, both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict action dance count: 3.
  - index 28 — cmu-dance-lambada — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- DANCE family count (action/id/clip_name contains dance, re-derived firsthand): 3.
  - index 28 — cmu-dance-lambada — action dance — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — action dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — action dance — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## DANCE eye-check (muse.read, firsthand)
- previews/b2-dance-lambada-36.png — PASS. Grey stick figure mid-dance: one arm raised diagonally overhead, other arm out bent at elbow, hips shifted, legs staggered with one foot lifted and knee bent. Dance pose, not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS. Orange mannequin in rhythmic dance stance: knees soft-bent, weight shifted to one side, arms bent with fists held at waist/hip height, head tilted down. Groove pose, not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render front (x-y) + side (z-y) plots titled 15_04 dance window source frame 12800: asymmetric arms with one arm high, legs split wide. Dance pose in stick form, not T-pose, not broken. 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Eye-check: 3/3 PASS = 100% (3/3 strict-dance previews = 100%; family 3/3 = 100%).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via worker API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed vs parent baseline; nothing new to wire).
- DANCE strict: 3/3 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2887w0467a.txt (46 B).
- animw2887w0467b.txt in lane home (46 B).
- hidden_files/animw2887w0467bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2887_run0467_worker.py (2,941 B).
- hidden_files/wh_batch2887_run0467_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2887_run0467_worker.mts (2,288 B).
- BATCH-2887-DANCE-LAND-SUMMARY.md in lane home (this file).

Next: 2888 GUARD.
