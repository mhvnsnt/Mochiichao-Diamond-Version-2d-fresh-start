# BATCH-2848 GUARD LAND SUMMARY — 2026-12-05 02:55 CST run (worker run0260)

Verdict: LANDED (local staging only)

Chain: 2847 DANCE -> 2848 GUARD -> next 2849 WALK (settled rotation WALK/RUN/DANCE/GUARD resumes at WALK after GUARD; the 2847 land file's next pointer was 2848 GUARD and names nothing beyond it)

Scope guardrails honoured: LOCAL STAGING ONLY in western-heart-anims lane home and hidden_files. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites of existing files. Manifest/INVENTORY/loader READ-ONLY (measured only). CMU/open or Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.

## 1. Duplicate guard
- Command: ls BATCH-2848* in lane home
- Result: No such file or directory — no pre-existing BATCH-2848 file. PASS, proceeded.

## 2. Gate probes (worker-distinct run0260)
All create + append, tails verified firsthand:
- hidden_files/worker-probe-2848-run0260-a.txt — 50 B, md5 77879e4b344bec5aab3fc51c94521cbd, rc create=0 append=0, tail "probe2848 run0260 create\nprobe2848 run0260 append\n"
- lane home worker-probe-2848-run0260-b.txt — 50 B, md5 77879e4b344bec5aab3fc51c94521cbd, rc=0/0, same tail
- /tmp/worker-probe-2848-run0260-c.txt — 50 B, md5 77879e4b344bec5aab3fc51c94521cbd, rc=0/0, same tail
- ~/worker-probe-2848-run0260-d.txt — 50 B, md5 77879e4b344bec5aab3fc51c94521cbd, rc=0/0, same tail
- hidden_files/worker-bulk-2848-run0260.txt — exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
No EDQUOT. PASS.

## 3. Fresh upstream (own script, firsthand)
- Script: hidden_files/fetch_upstream_2848_run0260_worker.py — 2,690 B, 51 lines, md5 6dd396e18839c8f0de23b049e09d35f0. Uses dynamic_credentials add_surrogate_to_request with custom.github-api on api.github.com, redirects disabled.
- Output: hidden_files/wh_batch2848_run0260_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, rc=0
- Baselines re-verified by me: hidden_files/wh_batch2847_run0255_worker_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d; hidden_files/wh_batch2847_run0250_parent_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d
- cmp worker vs both baselines: rc=0, byte-for-byte identical
- Changed: 0/62 = 0 percent drift (100 percent identical)
- Per-dir counts (my run): mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 62 across 6 dirs.

## 4. Previous batch re-verification
- BATCH-2847-DANCE-LAND-SUMMARY.md in lane home — 9,174 B, md5 6fdfe842e3dd61a29f0d702967ec3c4d (measured firsthand, matches the parent-claimed size/md5)

## 5. Manifest / INVENTORY / loader re-verification (read-only)
- wiring-manifest.json — 158,555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64,015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9
All four identical to the values recorded in the 2847 land file. None modified.

## 6. Loader check (own .mts, bun)
- Script: hidden_files/wh_batch2848_run0260_worker_loader_check.mts — 2,926 B, 42 lines, md5 e6cd47526a73af5bdd9f259b31b76442. Imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts with absolute paths, full sweep + GUARD filter.
- Log: hidden_files/wh_batch2848_run0260_worker_loader_check.log — 6,373 B, 20 lines, md5 edc16dedbcc87560e40d30ebcb1006b7, bun rc=0 (bun 1.4.4)
- Clips total: 128
- human-player: 88 actions, 88 resolved (88/88 = 100 percent)
- human-npc: 88 actions, 88 resolved (88/88 = 100 percent)
- GUARD first-resolved per slot:
  - human-player: id cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verification verified-direct-preview, preview previews/b2-guard-1317-3236.png, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh
  - human-npc: id cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verification verified-direct-preview, preview previews/b2-guard-1317-3236.png, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh
- Strict action=="guard" clips (re-derived firsthand, 2 total):
  - index 21, id cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verification verified-direct-preview, preview previews/b2-guard-1317-3236.png, characters human-player,human-npc
  - index 56, id quat-guard-enter, clip_name Punch_Enter, frames 0-20, verification verified-direct-preview, preview previews/b3-quat-Punch_Enter.png, characters human-player,human-npc
- Pending checks:
  - intro: playClip human-player null, human-npc null, pendingReason present (reason_len 1687, source assets/free-pull-1/cmu-mocap/fighting/13_17.bvh)
  - attack-kick (from 143_24): playClip null for both slots (bare "attack-kick" and full exact string), pendingReason present for exact string "attack-kick (from 143_24)" (reason_len 1227, source assets/free-pull-1/cmu-mocap/fighting/143_24.bvh). Note: pendingReason is exact-match, so bare "attack-kick" returns no reason.
  - A_TPose: playClip null for both slots, pendingReason present (reason_len 143, bind pose not a clip)
- Retarget counts: wiring-manifest retarget_status pending 128/128; retarget-manifest clips 125, all 125 pending; retarget-manifest counts field: files_pulled 56, clips_wired 124, verified_direct_preview 111, verified_joint_render 9, partial_direct_preview 4, family_verified 0, not_visually_verified 0, pending_actions 2, previews_rendered 200 (as stored in that file, re-read firsthand)
- pending_not_wired count (wiring-manifest): 3 (intro, attack-kick (from 143_24), A_TPose)

## 7. GUARD eye-check (viewed firsthand with muse.read)
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822 — Saw a grey stick figure with both fists raised in front of face/chest, feet planted in a staggered stance, torso upright. Matches the manifest note (feet planted, fists up in front of face/chest, torso upright). PASS
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5 6300c69db666290eca34df1d2aceaf60 — Saw an orange mannequin with both fists raised at face height, one foot stepped forward. Matches the manifest note (guard entry: fists raised at face, stepping forward; not a held guard). PASS
- Total: 2/2 = 100 percent PASS

## 8. Repo state (own fresh API + curl)
- western-heart main: SHA 39c142e5add6e38fc4afa3833681181f5ea13155, date 2026-12-05T03:07:36Z, message "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system"
- fresh-start main: SHA 4d43886e6b0122c8160409a41c6a2b096ec63fed, date 2026-12-05T02:59:21Z, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)" (also confirmed via the github_api.py read helper)
- fresh-start open PRs: 14, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429] (also confirmed via the github_api.py read helper)
- gh-pages branch: API 404 Not Found (no gh-pages branch returned)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — curl HTTP 404, body 9,115 B, title "Site not found · GitHub Pages". Playable/deployable NOT claimed.

## 9. Counts before/after (lane home)
Before this land file (measured after probes, before land write):
- BATCH-*.md: 2,733
- *-LAND-SUMMARY.md: 301
- Total files (ls -1): 4,292
After this land file: see run log / final report for re-measured after counts (expected +1 each for BATCH, LAND-SUMMARY, total).

## 10. Owed (with counts and percentages)
- Retarget: 0/128 wiring clips retargeted = 0 percent done; 128/128 = 100 percent still pending. Retarget-manifest 0/125 done, 125/125 pending.
- pending_not_wired: 3 entries owed (intro, attack-kick (from 143_24), A_TPose) — 3/3 = 100 percent of the pending list still unwired, by design (no segment invented, bind pose not a clip).
- Upstream drift: 0/62 changed = 0 percent drift; 62/62 = 100 percent identical to the 2847 baselines.
- Loader resolution: human-player 88/88 = 100 percent, human-npc 88/88 = 100 percent.
- GUARD eye-check: 2/2 = 100 percent PASS.
- Pages: HTTP 404, 0 percent deployed via Pages (not claimed playable/deployable). gh-pages branch absent per API 404.
- Open PRs on fresh-start: 14 still open (listed above), 0 merged by this worker (local staging only, no PR action taken).

## 11. Guardrails
Local staging only; no GitHub push/PR/repo writes/git commits/deletions/overwrites; manifest/INVENTORY/loader read-only; CMU/open or Quaternius CC0 only; no Pokemon/Sonic proprietary files; no held confirmation items decided; playable/deployable NOT claimed. Next in chain: 2849 WALK.
