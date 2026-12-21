# BATCH-2857-WALK-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2856 GUARD -> 2857 WALK -> next 2858 RUN (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 03:30 CST autonomous-continue, worker series run0300
Date landed: 2026-12-05

## Gate probes (run0300, FULL-OK)
- a) hidden_files/worker-probe-run0300-a.txt — 56 B, md5 07421ae1d17738ae6cee16cef5f2cc5a, create rc=0, append rc=0, tails "probe A create run0300 2857 WALK" / "probe A append run0300"
- b) lane worker-probe-run0300-b.txt — 56 B, md5 92bba7a7f4c8617159ef2e2bf2a6d3e5, create rc=0, append rc=0, tails "probe B create run0300 2857 WALK" / "probe B append run0300"
- bulk hidden_files/worker-bulk-run0300.txt — 5500 B exact, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0
Gate: PASS (2/2 probes + bulk, no EDQUOT/ENOSPC).

## Duplicate guard
BATCH-2857* absent at open (ls: No such file, rc=2) and re-checked absent immediately before writing this file. No overwrite.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2857_run0300_worker.py — 2708 B, md5 e10ee3cc479827e82144e3343defb0fc, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2857_run0300_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2857_run0330_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- cmp vs wh_batch2856_guard0327_worker_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2856-GUARD-LAND-SUMMARY.md — 7777 B, md5 4a972b54b059ec6ec5db34ee0bbeec77, 81 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2857_run0300_worker_loader_check.mts — 2454 B, md5 35ef262afdcb639099d7102353efb254
- Log: hidden_files/wh_batch2857_run0300_worker_loader_check.log — 2639 B, md5 f945bbd3d639203d163e9a115a506f24
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- WALK first-resolved (both slots): quat-walk | Walk_Loop | frames 0-32 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/walk.png | verified-direct-preview
- strict action=="walk" clips: 3
  - index 1 quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | preview previews/walk.png | characters [human-player, human-npc]
  - index 114 cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | preview previews/b5-walk-0201-173-side.png | characters [human-player, human-npc]
  - index 115 cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | preview previews/b5-walk-0701-159-side.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## WALK eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/walk.png — 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — orange mannequin mid-stride, one leg planted forward and the other trailing back with knee bent, arms swinging at sides. PASS (unambiguous walking pose).
- previews/b5-walk-0201-173-side.png — 319455 B, md5 c467137825e49f00278b72c3183fd784 — grey stick skeleton in side view, legs split in a stride with one foot planted and the other raised mid-step, arm swung back. PASS (unambiguous walking stride).
- previews/b5-walk-0701-159-side.png — 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — grey stick skeleton in side view mid-stride, leading leg extended forward with bent knee, trailing leg back, arms counter-swung. PASS (unambiguous walking stride).
Eye-check: 3/3 = 100.00% PASS.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4312, BATCH-*.md 2742, *-LAND-SUMMARY.md 310, recursive files 5424 (find . -type f). Note: lane count includes worker-probe-run0300-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4313, BATCH-*.md 2743, *-LAND-SUMMARY.md 311, recursive files 5425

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
- Next in chain: 2858 RUN

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
