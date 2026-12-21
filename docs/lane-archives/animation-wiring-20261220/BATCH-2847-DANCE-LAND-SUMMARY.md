# BATCH-2847 DANCE LAND SUMMARY — 2026-12-05 02:50 CST run (worker run0255)

Verdict: LANDED (local staging only)

Chain: 2846 RUN -> 2847 DANCE -> next 2848 GUARD

Scope guardrails honoured: LOCAL STAGING ONLY in western-heart-anims lane home and hidden_files. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites of existing files. Manifest/INVENTORY/loader READ-ONLY (measured only). CMU/open or Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.

## 1. Duplicate guard
- Command: ls BATCH-2847* in lane home
- Result: No such file or directory, rc=2 — no pre-existing BATCH-2847 file. PASS, proceeded.

## 2. Gate probes (worker-distinct run0255)
All create + append, tails verified firsthand:
- hidden_files/worker-probe-2847-run0255-a.txt — 50 B, md5 69f8eeb6ec938fa068a16f92ad28c089, rc create=0 append=0, tail "probe2847 run0255 create\nprobe2847 run0255 append\n"
- lane home worker-probe-2847-run0255-b.txt — 50 B, md5 69f8eeb6ec938fa068a16f92ad28c089, rc=0/0, same tail
- /tmp/worker-probe-2847-run0255-c.txt — 50 B, md5 69f8eeb6ec938fa068a16f92ad28c089, rc=0/0, same tail
- ~/worker-probe-2847-run0255-d.txt — 50 B, md5 69f8eeb6ec938fa068a16f92ad28c089, rc=0/0, same tail
- hidden_files/worker-bulk-2847-run0255.txt — exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
No EDQUOT. PASS.

## 3. Fresh upstream (own script, firsthand)
- Script: hidden_files/fetch_upstream_2847_run0255_worker.py — 2,714 B, 52 lines, md5 16f487f1ed529ecc7d4fa4aed94c494e. Uses dynamic_credentials add_surrogate_to_request with custom.github-api on api.github.com, redirects disabled.
- Output: hidden_files/wh_batch2847_run0255_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, rc=0
- Baseline re-verified by me: hidden_files/wh_batch2847_run0250_parent_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d (matches parent-claimed md5, re-measured firsthand)
- cmp worker vs baseline: rc=0, byte-for-byte identical
- Changed: 0/62 = 0 percent drift (100 percent identical)
- Per-dir counts (my run): mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 62 across 6 dirs.

## 4. Previous batch re-verification
- BATCH-2846-RUN-LAND-SUMMARY.md in lane home — 7,264 B, 95 lines, md5 fac40b9d06d1dbdddf09016e06d01988 (measured firsthand)

## 5. Manifest / INVENTORY / loader re-verification (read-only)
- wiring-manifest.json — 158,555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64,015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9
None modified.

## 6. Loader check (own .mts, bun)
- Script: hidden_files/wh_batch2847_run0255_worker_loader_check.mts — 3,204 B, 51 lines, md5 6d6347c7f343f984f66fda2aff9d0f31. Imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts with absolute paths, full sweep + DANCE filter.
- Log: hidden_files/wh_batch2847_run0255_worker_loader_check.log — 6,858 B, 22 lines, md5 ebb47ce9c8806c5108c5dcd0b034966f, bun rc=0 (bun 1.4.4)
- Clips total: 128
- human-player: 88 actions, 88 resolved (88/88 = 100 percent)
- human-npc: 88 actions, 88 resolved (88/88 = 100 percent)
- DANCE first-resolved per slot:
  - human-player: id cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh
  - human-npc: id cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh
- Strict action=="dance" clips (re-derived firsthand, 3 total):
  - index 28, id cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, characters human-player,human-npc
  - index 39, id quat-dance, clip_name Dance_Loop, frames 0-24, verification verified-direct-preview, preview previews/b3-quat-Dance_Loop.png, characters human-player,human-npc
  - index 126, id cj-dance-15-04, clip_name 15_04 dance loop (multi-activity trial, dance window), frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800), verification verified-fk-stick-render, preview previews/b1073-dance-1504-12800.png, characters human-player,human-npc
  - This matches the parent-derived family, independently re-derived.
- Pending checks:
  - intro: playClip human-player null, human-npc null, pendingReason present (reason_len 1687, source assets/free-pull-1/cmu-mocap/fighting/13_17.bvh)
  - attack-kick (from 143_24): playClip null for both slots (bare "attack-kick" and full exact string), pendingReason present for exact string "attack-kick (from 143_24)" (reason_len 1227, source assets/free-pull-1/cmu-mocap/fighting/143_24.bvh). Note: pendingReason is exact-match, so bare "attack-kick" returns no reason.
  - A_TPose: playClip null for both slots, pendingReason present (reason_len 143, bind pose not a clip)
- Retarget counts: wiring-manifest retarget_status pending 128/128; retarget-manifest clips 125, all 125 pending; retarget-manifest counts field: files_pulled 56, clips_wired 124, verified_direct_preview 111, verified_joint_render 9, partial_direct_preview 4, family_verified 0, not_visually_verified 0, pending_actions 2, previews_rendered 200 (as stored in that file, re-read firsthand)
- pending_not_wired count (wiring-manifest): 3 (intro, attack-kick (from 143_24), A_TPose)

## 7. DANCE eye-check (viewed firsthand with muse.read)
- previews/b2-dance-lambada-36.png — 337,824 B, md5 8605a798974b15b0f1d8233aeb517660 — Saw a grey stick figure mid-dance with one arm raised bent overhead, the other out to the side, legs staggered. PASS
- previews/b3-quat-Dance_Loop.png — 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8 — Saw an orange/yellow mannequin in a dance-loop stance with hands/fists at waist height, head lowered, feet apart (not T-pose). PASS
- previews/b1073-dance-1504-12800.png — 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db — Saw a two-panel FK stick render (front x-y and side z-y, frame 12800) showing a stick figure with splayed arms/legs in the dance window. PASS (verified-fk-stick-render, lowest class)
- Total: 3/3 = 100 percent PASS

## 8. Repo state (own fresh API + curl)
- western-heart main: SHA 39c142e5add6e38fc4afa3833681181f5ea13155, date 2026-12-05T03:07:36Z, message "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system — Workshop/studio system: WORKSHOP, BOARD, WORK_QUEUE, "
- fresh-start main: SHA 4d43886e6b0122c8160409a41c6a2b096ec63fed, date 2026-12-05T02:59:21Z, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)"
- fresh-start open PRs: 14, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]
- gh-pages branch: API 404 Not Found (no gh-pages branch returned)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — curl HTTP 404, body 9,115 B, title "Site not found · GitHub Pages". Playable/deployable NOT claimed.

## 9. Counts before/after (lane home)
Before this land file (measured after probes, before land write):
- BATCH-*.md: 2,732
- *-LAND-SUMMARY.md: 300
- Total files (ls -1): 4,290
After this land file: see run log / final report for re-measured after counts (expected +1 each for BATCH, LAND-SUMMARY, total).

## 10. Owed (with counts and percentages)
- Retarget: 0/128 wiring clips retargeted = 0 percent done; 128/128 = 100 percent still pending. Retarget-manifest 0/125 done, 125/125 pending.
- pending_not_wired: 3 entries owed (intro, attack-kick (from 143_24), A_TPose) — 3/3 = 100 percent of the pending list still unwired, by design (no segment invented, bind pose not a clip).
- Upstream drift: 0/62 changed = 0 percent drift; 62/62 = 100 percent identical to parent baseline.
- Loader resolution: human-player 88/88 = 100 percent, human-npc 88/88 = 100 percent.
- DANCE eye-check: 3/3 = 100 percent PASS.
- Pages: HTTP 404, 0 percent deployed via Pages (not claimed playable/deployable). gh-pages branch absent per API 404.
- Open PRs on fresh-start: 14 still open (listed above), 0 merged by this worker (local staging only, no PR action taken).

## 11. Guardrails
Local staging only; no GitHub push/PR/repo writes/git commits/deletions/overwrites; manifest/INVENTORY/loader read-only; CMU/open or Quaternius CC0 only; no Pokemon/Sonic proprietary files; no held confirmation items decided; playable/deployable NOT claimed. Next in chain: 2848 GUARD.
