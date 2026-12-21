# BATCH-2871-DANCE-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2870 RUN -> 2871 DANCE -> next 2872 GUARD (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 04:35 CST autonomous-continue, worker series run0397 (job mochiichao-autonomous-continue)
Date landed: 2026-12-05

## Gate probes (run0397, FULL-OK)
- a) hidden_files/worker-probe-run0397-a.txt — 46 B, md5 435eb3ff86645b58c093fb43a60b00a8, create rc=0, append rc=0, tail "probe run0397 a append"
- b) lane worker-probe-run0397-b.txt — 46 B, md5 331d5cf26bc506112d7395e3e908334f, create rc=0, append rc=0, tail "probe run0397 b append"
- c) /tmp/worker-probe-run0397-c.txt — 46 B, md5 f200ffda3340e536b99c24d6427f9942, create rc=0, append rc=0, tail "probe run0397 c append"
- d) ~/worker-probe-run0397-d.txt — 46 B, md5 20492c6752a5921c06f997abc033657f, create rc=0, append rc=0, tail "probe run0397 d append"
- bulk hidden_files/worker-bulk-run0397.txt — 5500 B exact, md5 741f54dc868edd4efb14571f024e14b9, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC).
Duplicate guard: BATCH-2871-DANCE-LAND-SUMMARY.md did not exist before this run (ls: No such file or directory) — no overwrite.
Connector proof: github_api.py me -> login mhvnsnt, rc=0.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2871_run0397_worker.py — 2731 B, md5 c3ca51b20278adf319b8bc987a773a76, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2871_run0397_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2871_run0435_parent_fresh_upstream.json: IDENTICAL (cmp rc=0, same md5 624099ffcbf609e540dd7239aad7c87d; parent baseline re-verified by md5sum this session: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566 (saved to hidden_files/wh_batch2871_run0397_worker_pages.html)
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2870-RUN-LAND-SUMMARY.md — 8621 B, md5 0deab16a91fff53708b28c5515564149, 84 lines (read in full this session; parent claim re-verified by md5sum)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2871_run0397_worker_loader_check.mts — 3596 B, md5 40165942e27ae58f1ef56ff499ed4504
- Log: hidden_files/wh_batch2871_run0397_worker_loader_check.log — 3107 B, md5 8d0c07f1c02edb1fb7f047021012ae4e, 22 lines
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- DANCE first-resolved (both slots): cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | preview previews/b2-dance-lambada-36.png | verified-direct-preview
- strict action=="dance" clips: 3
  - index 28 cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | preview previews/b2-dance-lambada-36.png | characters [human-player, human-npc]
  - index 39 quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | preview previews/b3-quat-Dance_Loop.png | characters [human-player, human-npc]
  - index 126 cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | preview previews/b1073-dance-1504-12800.png | characters [human-player, human-npc]
- DANCE family re-derived firsthand from manifest (action/id/clip_name contains dance or lambada): 3 clips across 1 action — dance 3; no additional dance-family variants beyond the 3 strict clips
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## DANCE eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/b2-dance-lambada-36.png — 337824 B, md5 8605a798974b15b0f1d8233aeb517660 — grey stick skeleton in a lambada dance pose, one arm raised overhead bent, other arm out to the side, torso twisted, one leg bent with foot off the ground. PASS (unambiguous dance pose).
- previews/b3-quat-Dance_Loop.png — 382405 B, md5 f1500b40824357b35d2ae56fbfc26bb8 — orange mannequin in a grooving dance-loop stance, knees soft and bent, fists held low at waist height, weight shifting side to side. PASS (dance loop, Quaternius Dance_Loop).
- previews/b1073-dance-1504-12800.png — 58265 B, md5 07a02d3dcc2744c334f1f20431e937db — pure-Python FK stick render, front (x-y) and side (z-y) panels at source frame 12800, limbs spread in a dance-window pose with arms raised and legs split. PASS (verified-fk-stick-render class, lowest rank, matches manifest).
Eye-check: 3/3 = 100.00% PASS (3 strict dance clips; family = 3, no extra variants to check).

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4350, BATCH-*.md 2756, *-LAND-SUMMARY.md 324, recursive files 5463 (find . -type f). Note: lane count includes worker-probe-run0397-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4351, BATCH-*.md 2757, *-LAND-SUMMARY.md 325, recursive files 5464

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 3/3 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2872 GUARD

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
