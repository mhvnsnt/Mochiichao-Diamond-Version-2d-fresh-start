# BATCH-2858-RUN-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2857 WALK -> 2858 RUN -> next 2859 DANCE (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 03:35 CST autonomous-continue, worker series run0305
Date landed: 2026-12-05

## Gate probes (run0305, FULL-OK)
- a) hidden_files/batch2858-run0305-gate-hidden.txt — 66 B, md5 4e99226d3a0c20407b8d357e3c6d2ee1, create rc=0, append rc=0, tails "gate-probe-run0305-hidden create" / "gate-probe-run0305-hidden append"
- b) lane .batch2858-run0305-gate-lane.txt — 62 B, md5 82e5f4947fc4c1bda37ddd9f0e1cee79, create rc=0, append rc=0, tails "gate-probe-run0305-lane create" / "gate-probe-run0305-lane append"
- bulk hidden_files/batch2858-run0305-bulk.txt — 5500 B exact, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0
Gate: PASS (2/2 probes + bulk, no EDQUOT/ENOSPC).

## Duplicate guard
BATCH-2858* absent at open (ls: No such file, rc=2) and re-checked absent immediately before writing this file (ls rc=2). No overwrite.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2858_run0305_worker.py — 2706 B, md5 aacce9e307585f233e87feaf7632b92f, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2858_run0305_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2858_run0335_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- cmp vs wh_batch2857_run0300_worker_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2857-WALK-LAND-SUMMARY.md — 8135 B, md5 9c22aa864dd2f0f5ca603255e81e243a, 84 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2858_run0305_worker_loader_check.mts — 3089 B, md5 db09ea42efb646892b311e8605226c50
- Log: hidden_files/wh_batch2858_run0305_worker_loader_check.log — 3292 B, md5 c009886d3a19329254beb84a076c6e68
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- RUN first-resolved (both slots): quat-run | Sprint_Loop | frames 0-16 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/run.png | verified-direct-preview
- strict action=="run" clips: 2
  - index 2 quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | preview previews/run.png | characters [human-player, human-npc]
  - index 116 cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | preview previews/b5-run-0203-88-side.png | characters [human-player, human-npc]
- supporting jog clip: 1
  - index 45 quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | preview previews/b3-quat-Jog_Fwd_Loop.png | characters [human-player, human-npc]; jog first-resolved both slots = quat-jog
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## RUN eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/run.png — 375270 B, md5 448f38ba530accb837cbf80d920beece — orange mannequin sprinting with forward lean, one leg driving down-forward and the other kicked back with knee bent, arms pumped with fists up. PASS (unambiguous sprint/run pose).
- previews/b5-run-0203-88-side.png — 332679 B, md5 f181f997392b69949674b4c00ca00eec — grey stick skeleton in side view, legs in a wide running stride split front/back, arms bent and pumping. PASS (unambiguous running stride).
- previews/b3-quat-Jog_Fwd_Loop.png — 375217 B, md5 21f7f64b657adb00ff037103f3517723 — orange mannequin jogging upright, legs in stride with trailing leg back, arms bent at sides. PASS (unambiguous jogging pose, supporting).
Eye-check: strict run 2/2 = 100.00% PASS; with supporting jog 3/3 = 100.00% PASS.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file (own measurement this session): lane-home files 4336, BATCH-*.md 2743, *-LAND-SUMMARY.md 311, recursive files 5426 (find . -type f). Note: lane count includes .batch2858-run0305-gate-lane.txt created by this run's gate probes.
- After land file (expected): lane-home files 4337, BATCH-*.md 2744, *-LAND-SUMMARY.md 312, recursive files 5427

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 3/3 = 100.00% PASS (strict run 2/2 + jog 1/1); 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2859 DANCE

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
