# BATCH-2872-GUARD-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2871 DANCE -> 2872 GUARD -> next 2873 WALK (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 04:40 CST autonomous-continue, worker series run0402 (job mochiichao-autonomous-continue)
Date landed: 2026-12-05

## Gate probes (run0402, FULL-OK)
- a) hidden_files/worker-probe-run0402-a.txt — 39 B, md5 c3a10f7cf69578b9d8d9e16991d919b4, create rc=0, append rc=0, tail "probe run0402 a append"
- b) lane worker-probe-run0402-b.txt — 39 B, md5 65fb7fc4b4d9f6304741b9b78415db9f, create rc=0, append rc=0, tail "probe run0402 b append"
- c) /tmp/worker-probe-run0402-c.txt — 39 B, md5 c8d0ba8e26834adb59521a42b2c9367c, create rc=0, append rc=0, tail "probe run0402 c append"
- d) ~/worker-probe-run0402-d.txt — 39 B, md5 e1d228d418dde59df522bfeb6d91ef51, create rc=0, append rc=0, tail "probe run0402 d append"
- bulk hidden_files/worker-bulk-run0402.txt — 5500 B exact, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC).
Duplicate guard: BATCH-2872-GUARD-LAND-SUMMARY.md did not exist before this run (ls: No such file or directory) — no overwrite.
Connector proof: github_api.py me -> login mhvnsnt, rc=0.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2872_run0402_worker.py — 2731 B, md5 20a7ef0bdee6cb2b9356e0c13e791e77, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2872_run0402_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2872_run0440_parent_fresh_upstream.json: IDENTICAL (cmp rc=0, same md5 624099ffcbf609e540dd7239aad7c87d; parent baseline re-verified by md5sum this session: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge pull request #432 from mhvnsnt/docs/workshop-studio-system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566 (saved to hidden_files/wh_batch2872_run0402_worker_pages.html)
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2871-DANCE-LAND-SUMMARY.md — 9232 B, md5 423931cfa6992f3d85e153fc9db4a072, 86 lines (read in full this session; parent claim re-verified by md5sum)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2872_run0402_worker_loader_check.mts — 3522 B, md5 ee83a65a00b90592a03ebef0e820a922
- Log: hidden_files/wh_batch2872_run0402_worker_loader_check.log — 2627 B, md5 5451926df01e3e5881b5976813f6016b, 21 lines
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- GUARD first-resolved (both slots): cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh | preview previews/b2-guard-1317-3236.png | verified-direct-preview
- strict action=="guard" clips: 2
  - index 21 cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | preview previews/b2-guard-1317-3236.png | characters [human-player, human-npc]
  - index 56 quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | preview previews/b3-quat-Punch_Enter.png | characters [human-player, human-npc]
- GUARD family re-derived firsthand from manifest (action/id/clip_name contains guard): 3 clips across 2 actions — guard 2 + guard-sword 1
  - index 99 ual2-guard-sword | action guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | preview previews/b4-ual2-Sword_Block.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## GUARD eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/b2-guard-1317-3236.png — 343278 B, md5 572dbcce1e9e95ced921fd38a9800822 — grey stick skeleton in a boxing guard hold, both forearms raised vertically in front of the face with elbows bent, torso upright, legs in a staggered stance. PASS (unambiguous guard pose, CMU 13_17 TRIM preview 3236).
- previews/b3-quat-Punch_Enter.png — 380967 B, md5 6300c69db666290eca34df1d2aceaf60 — orange mannequin with both fists raised to chin height in front of the face, elbows tucked, knees soft, classic boxing guard entry. PASS (guard-enter, Quaternius Punch_Enter).
- previews/b4-ual2-Sword_Block.png — 390012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b — orange mannequin in a staggered ready stance, fists held out to the sides at hip height (empty hands in the preview render; no sword mesh), body angled in a block-ready posture. PASS (guard-family Sword_Block, guard-sword action).
Eye-check: 3/3 = 100.00% PASS (2 strict guard clips + 1 guard-sword family clip; family = 3).

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4355, BATCH-*.md 2757, *-LAND-SUMMARY.md 325, recursive files 5468 (find . -type f). Note: lane count includes worker-probe-run0402-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4356, BATCH-*.md 2758, *-LAND-SUMMARY.md 326, recursive files 5469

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
- Next in chain: 2873 WALK

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
