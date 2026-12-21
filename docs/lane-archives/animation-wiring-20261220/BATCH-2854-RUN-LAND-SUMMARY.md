# BATCH-2854-RUN-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2853 WALK -> 2854 RUN -> next 2855 DANCE (settled rotation WALK/RUN/DANCE/GUARD resumes at DANCE after RUN)
Run: 2026-12-05 03:17 CST autonomous-continue (worker runA, job mochiichao-animation-wiring-continue)
Date landed: 2026-12-05

## Gate probes (runA, FULL-OK)
- a) hidden_files/worker-probe-2853-runA-a.txt — 50 B, md5 5d081a1c2fcfeb31e8c834f4249ac768, create rc=0, append rc=0, tail "probe-2853-runA-a append"
- b) lane worker-probe-2853-runA-b.txt — 50 B, md5 ed149cfa30d637fbdac09b8d668ad69f, create rc=0, append rc=0, tail "probe-2853-runA-b append"
- c) /tmp/worker-probe-2853-runA-c.txt — 50 B, md5 734891717d51cdcb8664bdf35591a1c1, create rc=0, append rc=0, tail "probe-2853-runA-c append"
- d) ~/worker-probe-2853-runA-d.txt — 50 B, md5 29bb9dc88bd4ffc91968b86aa96da300, create rc=0, append rc=0, tail "probe-2853-runA-d append"
- bulk hidden_files/worker-bulk-2853-runA.txt — 5500 B exact, md5 98474de395628bff1cc9138b0e9e7266, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT). Probes were tagged for the 2853 slot this run opened on; see duplicate note below.

## Duplicate note (2853 landed by a parallel run; this run corroborated it firsthand)
This run opened on slot 2853 WALK (duplicate guard at open: BATCH-2853* absent). During the run, a parallel worker (run0285, 03:15 CST) landed BATCH-2853-WALK-LAND-SUMMARY.md (6975 B, md5 6ec2665799ef5452b1784d5fbda45724, 81 lines). This run did NOT overwrite it. Instead this run verified it firsthand: upstream json md5 624099ffcbf609e540dd7239aad7c87d identical, WALK loader numbers identical, and the same 3 WALK previews viewed firsthand with the same PASS reads and identical preview md5s/sizes (walk.png 378836 B 2cadfb9a; b5-walk-0201-173-side.png 319455 B c4671378; b5-walk-0701-159-side.png 325027 B 1f582443). 2853 WALK is corroborated by two independent runs. This run then continued the chain to 2854 RUN (duplicate guard re-checked immediately before landing: BATCH-2854* absent).

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2853_runA_worker.py — 2683 B, md5 f7d07127df933e07cbfcb8573e26fdab, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2853_runA_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2852_run0280_worker_upstream.json: IDENTICAL
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2853-WALK-LAND-SUMMARY.md — 6975 B, md5 6ec2665799ef5452b1784d5fbda45724, 81 lines (read in full this session; corroborated firsthand, see duplicate note)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2854_runA_worker_loader_check.mts — 2444 B, md5 6260e4fbd313b6631e31230e4308ac9a
- Log: hidden_files/wh_batch2854_runA_worker_loader_check.log — 2267 B, md5 83ff476cc249b95b39b90005f1447b01
- WALK companion check (same run): hidden_files/wh_batch2853_runA_worker_loader_check.mts — 2719 B, md5 820e3e1e4d091f5812d403b4d23943d6; log 3197 B, md5 c6fa84db2ca1d7c52aba6ae4ad474673
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- RUN first-resolved (both slots): quat-run | Sprint_Loop | frames 0-16 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/run.png | verified-direct-preview
- strict action=="run" clips: 2
  - index 2 quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | preview previews/run.png | characters [human-player, human-npc]
  - index 116 cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | preview previews/b5-run-0203-88-side.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## RUN eye-check (viewed firsthand with muse.read, 2/2 PASS)
- previews/run.png — 375270 B, md5 448f38ba530accb837cbf80d920beece — orange mannequin mid-sprint, forward lean, arms pumped and bent, front leg driving down, rear leg trailing bent. PASS (unambiguous sprint stride).
- previews/b5-run-0203-88-side.png — 332679 B, md5 f181f997392b69949674b4c00ca00eec — grey stick skeleton, side view, mid-run stride with legs split fore/aft wide, arms bent in running carriage. PASS (unambiguous run stride).
Eye-check: 2/2 = 100.00% PASS.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4305, BATCH-*.md 2739, *-LAND-SUMMARY.md 307, recursive files 5417 (find . -type f)
- After land file (expected): lane-home files 4306, BATCH-*.md 2740, *-LAND-SUMMARY.md 308, recursive files 5418

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 2/2 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2855 DANCE

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
