# CHECKONLY-2869-WALK-animw0427

Verdict: CHECK-ONLY corroboration (no duplicate land file written)
Run: 2026-12-05 04:27 CST animation-wiring-continue (job mochiichao-animation-wiring-continue), series animw-0427
Chain position: 2868 GUARD -> 2869 WALK (landed by run0387 during this run) -> next 2870 RUN

## Why check-only
At run start no BATCH-2869 file existed, but the autonomous-continue parent (04:25 CST dispatch) had already started ONE land worker (run0387) for 2869 WALK, and its gate probes landed at 04:27 CST concurrent with this run. Per the lane duplicate guard / no-clobber rule, this run did full firsthand verification and did NOT race-write a second land file. BATCH-2869-WALK-LAND-SUMMARY.md appeared during this run's checks; it was then read in full and verified against this run's independent measurements (all match, see below).

## Gate probes (animw-0427, FULL-OK)
- a) hidden_files/animw-0427a.txt — 50 B, md5 1fa56840951c8a0f32ef9b4230c19be7, create rc=0, append rc=0, tails verified
- b) lane animw-0427b.txt — 50 B, md5 33e659b58f1ec7283b2b3c6a7d73c931, create rc=0, append rc=0, tails verified
- c) /tmp/animw-0427c.txt — 50 B, md5 3014d51a5a18f316b8ab1ecbcfc6f9e3, create rc=0, append rc=0, tails verified
- d) ~/animw-0427d.txt — 50 B, md5 6e2e1dfdf637b9272bbda0e0a28d653f, create rc=0, append rc=0, tails verified
- bulk hidden_files/animw-bulk-0427.txt — 5500 B exact, md5 905a5430ee3b6301613010a35960a245, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC). Boot 894299f6-2bbc-4287-9e00-f1d273ef3e30, uptime -s 2026-12-05 09:46:13 UTC. Disk /home/hatch 150G 112G used 37G avail (76 pct); /tmp 512M 13M used 500M avail (3 pct).

## Fresh upstream (own script)
- Connector proof: ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me -> login mhvnsnt, rc=0
- Script: hidden_files/fetch_upstream_animwiring_20261205_0427.py — 2717 B, md5 db8cd3ff1062e07908e5df2f21b9dcf8, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled)
- Output: hidden_files/wh_animwiring_20261205_0427_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2869_run0425_parent_fresh_upstream.json: IDENTICAL (cmp rc=0); cmp vs wh_batch2869_run0387_worker_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566 (saved to hidden_files/wh_animwiring_20261205_0427_pages.html; cmp vs run0387 pages html IDENTICAL, rc=0)
Playable/deployable: NOT claimed (Pages does not serve the game).

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_animwiring_20261205_0427_loader_check.mts — 3524 B, md5 cb6bf5d241e4e82b10ab15a8cc5958b5
- Log: hidden_files/wh_animwiring_20261205_0427_loader_check.log — 3642 B, md5 2a2e46996cc78332f6ab4d612467af41, 26 lines (byte-identical to run0387's loader log, cmp rc=0)
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- WALK first-resolved (both slots): quat-walk | Walk_Loop | frames 0-32 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/walk.png | verified-direct-preview
- strict action=="walk" clips: 3 (index 1 quat-walk Walk_Loop frames 0-32; index 114 cj-walk-02-01 02_01 frames 1-344; index 115 cj-walk-07-01 07_01 frames 1-317)
- WALK family (action/id/clip_name contains walk): 7 clips across 5 actions — walk 3, crouch-walk 1 (index 37), walk-formal 1 (index 72), walk-carry 1 (index 109), walk-zombie 1 (index 113)
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## WALK eye-check (viewed firsthand with muse.read, 7/7 PASS)
- previews/walk.png — 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — orange/gold mannequin mid-stride, one foot planted forward and the other trailing lifted behind, arms hanging at the sides, torso upright. PASS (walk cycle frame).
- previews/b5-walk-0201-173-side.png — 319455 B, md5 c467137825e49f00278b72c3183fd784 — grey stick skeleton in side view, one leg straight and planted, the other bent trailing behind, torso upright. PASS (side-view walk stride, CMU 02_01).
- previews/b5-walk-0701-159-side.png — 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — grey stick skeleton in side view mid-stride, front leg bent forward, rear leg extended back, arms at the sides. PASS (side-view walk stride, CMU 07_01).
- previews/b3-quat-Crouch_Fwd_Loop.png — 384484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b — orange/gold mannequin in a deep crouch leaning forward, knees heavily bent, hands low near the knees. PASS (crouch-forward walk stance).
- previews/b3-quat-Walk_Formal_Loop.png — 381257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8 — orange/gold mannequin upright mid-stride, one leg forward, arms straight at the sides, head level. PASS (formal upright walk).
- previews/b4-ual2-Walk_Carry_Loop.png — 386824 B, md5 f0ca0b02c11f4e3743f06c76c4654768 — orange/gold mannequin mid-stride with both forearms raised forward, hands cupped as if carrying a load in front of the body. PASS (walk-carry pose; no prop rendered).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388059 B, md5 977278482c69bf3f4994bac3624c2cf7 — orange/gold mannequin hunched forward with head down, arms hanging limp, legs in a shuffling staggered stride. PASS (zombie shuffle walk).
Eye-check: 7/7 = 100.00% PASS (3 strict walk clips + 4 walk variants).

## Landed-file verification (firsthand)
- BATCH-2869-WALK-LAND-SUMMARY.md — 10779 B, 94 lines, md5 f397b77d413a0188fa9b810a5e2902d7 (read in full this run; landed by run0387 during this run)
- Every checkable claim in it matches this run's independent measurements: upstream md5 624099ffcbf609e540dd7239aad7c87d + 0/62 drift; manifest/retarget/INVENTORY/loader sizes+md5s; loader counts (128 clips, 88/88 both slots, WALK first-resolved, 3 strict walk, 7 family, pending checks, 0 missing; loader log byte-identical); preview sizes+md5s; repo heads; 14 open PRs; gh-pages 404; Pages 404/9115 B/md5 1eb970ce; after-land counts 4344/2755/323/5457. No discrepancy found.
- Previous batch re-verified: BATCH-2868-GUARD-LAND-SUMMARY.md — 9269 B, 86 lines, md5 412be2e134ef4c8110fb1e9034561213.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips); all RESTRICTED material stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before this check-only file: lane-home files 4344, BATCH-*.md 2755, *-LAND-SUMMARY.md 323, recursive files 5457 (find . -type f). Note: lane count includes animw-0427b.txt from this run's gate probes and BATCH-2869 landed by run0387.
- After this check-only file (expected): lane-home files 4345, BATCH-*.md 2755, *-LAND-SUMMARY.md 323, recursive files 5458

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
- Next in chain: 2870 RUN

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
