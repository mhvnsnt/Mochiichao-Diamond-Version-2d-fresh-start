# BATCH-2865-WALK-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2864 GUARD -> 2865 WALK -> next 2866 RUN (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 04:05 CST autonomous-continue, worker series run0367 (job mochiichao-autonomous-continue)
Date landed: 2026-12-05

## Gate probes (run0367, FULL-OK)
- a) hidden_files/worker-probe-run0367-a.txt — 103 B, md5 4447380ccf82acfc1cbf806e8d78ba4a, create rc=0, append rc=0, tails "worker-probe-run0367-a create 2026-12-05 04:05 CST batch 2865 WALK" / "worker-probe-run0367-a append line2"
- b) lane worker-probe-run0367-b.txt — 103 B, md5 b73fe6a7f0706e07145f4fba4aa9e38f, create rc=0, append rc=0, tails "worker-probe-run0367-b create 2026-12-05 04:05 CST batch 2865 WALK" / "worker-probe-run0367-b append line2"
- c) /tmp/worker-probe-run0367-c.txt — 103 B, md5 fb897c438ce4bcae9ac46c70556996f4, create rc=0, append rc=0, tails "worker-probe-run0367-c create 2026-12-05 04:05 CST batch 2865 WALK" / "worker-probe-run0367-c append line2"
- d) ~/worker-probe-run0367-d.txt — 103 B, md5 9bc4fe23aa4f63381899fda2867150d4, create rc=0, append rc=0, tails "worker-probe-run0367-d create 2026-12-05 04:05 CST batch 2865 WALK" / "worker-probe-run0367-d append line2"
- bulk hidden_files/worker-bulk-run0367.txt — 5500 B exact, md5 0ea56a2a21525dbe2f47105ba2fd8cd0, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC).

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2865_run0367_worker.py — 2697 B, md5 97244e5f34b70288ac5bcbed1a9a646a, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2865_run0367_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2865_run0405_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2864-GUARD-LAND-SUMMARY.md — 9698 B, md5 fcd0421f7cc13eeec5df1a937fdb1866, 90 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2865_run0367_worker_loader_check.mts — 4214 B, md5 fb948359ea2111b67fc7cd47b80c3138
- Log: hidden_files/wh_batch2865_run0367_worker_loader_check.log — 5988 B, md5 a74db2589e645de28bc6ac9178f1565f, 43 lines
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- WALK first-resolved (both slots): quat-walk | Walk_Loop | frames 0-32 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/walk.png | verified-direct-preview
- strict action=="walk" clips: 3
  - index 1 quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | preview previews/walk.png | characters [human-player, human-npc]
  - index 114 cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | preview previews/b5-walk-0201-173-side.png | characters [human-player, human-npc]
  - index 115 cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | preview previews/b5-walk-0701-159-side.png | characters [human-player, human-npc]
- crouch-walk variant clips: 1
  - index 37 quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | preview previews/b3-quat-Crouch_Fwd_Loop.png | characters [human-player, human-npc]
- CROUCH-WALK first-resolved (both slots): quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/b3-quat-Crouch_Fwd_Loop.png | verified-direct-preview
- walk-formal variant clips: 1
  - index 72 quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | preview previews/b3-quat-Walk_Formal_Loop.png | characters [human-player, human-npc]
- WALK-FORMAL first-resolved (both slots): quat-walk-formal | Walk_Formal_Loop | frames 0-32 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/b3-quat-Walk_Formal_Loop.png | verified-direct-preview
- walk-carry variant clips: 1
  - index 109 ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | preview previews/b4-ual2-Walk_Carry_Loop.png | characters [human-player, human-npc]
- WALK-CARRY first-resolved (both slots): ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | staging-ual2/public/motion/ual/UAL2_Standard.glb | preview previews/b4-ual2-Walk_Carry_Loop.png | verified-direct-preview
- walk-zombie variant clips: 1
  - index 113 ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png | characters [human-player, human-npc]
- WALK-ZOMBIE first-resolved (both slots): ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | staging-ual2/public/motion/ual/UAL2_Standard.glb | preview previews/b4-ual2-Zombie_Walk_Fwd_Loop.png | verified-direct-preview
- WALK family derived firsthand from manifest (action/id/clip_name contains walk): 7 clips across 5 actions — walk 3, crouch-walk 1, walk-formal 1, walk-carry 1, walk-zombie 1
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## WALK eye-check (viewed firsthand with muse.read, 7/7 PASS)
- previews/walk.png — 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — orange mannequin mid-stride, one leg forward and planted, the other trailing, arms hanging at sides. PASS (unambiguous walk stride).
- previews/b5-walk-0201-173-side.png — 319455 B, md5 c467137825e49f00278b72c3183fd784 — grey stick skeleton in side view mid-stride, legs split front and back in a walking gait. PASS (side walk).
- previews/b5-walk-0701-159-side.png — 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — grey stick skeleton in side view mid-stride, legs split in a walking gait. PASS (side walk).
- previews/b3-quat-Crouch_Fwd_Loop.png — 384484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b — orange mannequin deeply crouched with knees bent and torso hunched forward low, stepping forward. PASS (crouch-walk pose).
- previews/b3-quat-Walk_Formal_Loop.png — 381257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8 — orange mannequin in an upright formal walk stride, arms at sides, one leg forward. PASS (walk-formal stride).
- previews/b4-ual2-Walk_Carry_Loop.png — 386824 B, md5 f0ca0b02c11f4e3743f06c76c4654768 — orange mannequin walking with both forearms raised in front as if carrying a load, legs mid-stride. PASS (walk-carry pose).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388059 B, md5 977278482c69bf3f4994bac3624c2cf7 — orange mannequin hunched with head tilted down and arms hanging low in a shambling stride. PASS (zombie-walk pose).
Eye-check: 7/7 = 100.00% PASS (3 strict walk + 4 walk variants).

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4328, BATCH-*.md 2750, *-LAND-SUMMARY.md 318, recursive files 5441 (find . -type f). Note: lane count includes worker-probe-run0367-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4329, BATCH-*.md 2751, *-LAND-SUMMARY.md 319, recursive files 5442

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 7/7 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2866 RUN

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
