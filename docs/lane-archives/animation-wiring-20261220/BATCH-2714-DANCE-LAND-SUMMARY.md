# BATCH 2714 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2714 DANCE
- Run time: 2026-11-28 01:05 CST dispatch; worker verification 2026-11-28 01:06 CST (07:06 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Goal hidden_files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating
- Chain: 2710 DANCE -> 2711 GUARD -> 2712 WALK -> 2713 RUN -> 2714 DANCE (this batch) -> 2715 GUARD (next)

## Duplicate guard

Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2714* before any write, and re-checked immediately before writing this land file. No BATCH-2714 land file existed in any of the four locations at either check. Guard clear; this file is the first 2714 land file.

## Previous batch verification (firsthand stat/md5sum, this session)

- BATCH-2713-RUN-LAND-SUMMARY.md: 9,689 B, md5 cf0ecfa06fe7c8f26a8c7d7cffc6300f, mtime 2026-11-28 07:02:36 UTC — matches dispatch. NOT re-landed.
- BATCH-2712-WALK-LAND-SUMMARY.md: 10,252 B, md5 fb3521a894adfc16373598cb1ad2184a, mtime 2026-11-28 06:57:38 UTC — matches dispatch. NOT re-landed.
- BATCH-2710-DANCE-LAND-SUMMARY.md (previous DANCE): 11,026 B, md5 cd5612cd01d9e467beb45e7fdc1b03ac, mtime 2026-11-28 06:48:56 UTC — matches dispatch. NOT re-landed.

## Gate probes (series parent-probe-2714-run2714)

- hidden_files parent-probe-2714-run2714a.txt: create + append + second-append, all rc=0. 33 B, md5 73e8803a8b767ed71f9fbe5012d0a550. Tail verified: gate2714a create / append1 / append2.
- /tmp parent-probe-2714-run2714b.txt: create + append + second-append, all rc=0. 33 B, md5 8d69a9a015f28571fc6553bf4b5fdd65. Tail verified: gate2714b create / append1 / append2.
- hidden_files parent-bulk-2714.txt: 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- Gate result: FULL-OK (both paths).

## Upstream re-verification (fresh fetch, this session)

- New script: fetch_upstream_2714_land.py, 2,543 B, md5 2d25cdac857428efdaaa88063a81bfc0, adapted from fetch_upstream_2713_land.py (same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects, docstring 2714 DANCE, dest wh_batch2714_worker_fresh_upstream.json). Run fresh, rc=0.
- New JSON: wh_batch2714_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, mtime 2026-11-28 07:06:30 UTC. 6 dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2713 baseline (wh_batch2713_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0, diff empty. Changed: 0.
- Main heads observed by this fetch: western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (PR #1868, 2026-11-27T22:08:24Z); fresh-start main 2f544714362d992a42947d9c76692859148ce281 (PR #431, 2026-11-27T16:06:59Z). Pages HTTP 404 (curl, this session). All match dispatch.

## Manifest + loader verification (read-only, this session)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC — unchanged.
- Clips wired: 128. Distinct actions: 88. Pending not wired: 3 (intro; attack-kick from 143_24; A_TPose). Retarget: 0/128. Verification mix: verified-direct-preview 111, partial-direct-preview 5, verified-joint-render 10, verified-fk-stick-render 2. Staged files missing: none. Previews missing: none.
- New loader check: wh_batch2714_land_loader_check.mts, 1,116 B, md5 d7e709cf1eb154db34c4371de709ec40, run with Node against wiring-loader.ts, rc=0. Log: wh_batch2714_land_loader_check.log, 5,172 B, md5 ca18c1a4d4cfd2fa1d55f95eda56f80e.
- Full sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Spot-checks (human-player): run => quat-run Sprint_Loop frames 0-16; jog => quat-jog Jog_Fwd_Loop 0-22; walk => quat-walk Walk_Loop 0-32; walk-formal => quat-walk-formal 0-32; walk-carry => ual2-walk-carry 0-48; walk-zombie => ual2-walk-zombie 0-32; guard => cmu-guard-13-17 frames 3176-3296 TRIM; guard-sword => ual2-guard-sword 0-29; dance => cmu-dance-lambada cmu_55_02_lambada_loop frames 1-72 (preview 36) verified-direct-preview previews/b2-dance-lambada-36.png; idle => quat-idle 0-60; sit => quat-sit 0-40; attack-punch => quat-attack-punch 0-20; sit-enter => quat-sit-enter 0-31; sit-exit => quat-sit-exit 0-24; talk => quat-talk 0-70; attack-pistol-shoot => quat-attack-pistol-shoot 0-15. Pending (null with reason): intro, attack-kick (from 143_24), A_TPose — unchanged.

## Eye-check — DANCE family (firsthand view, this session)

No new preview rendered (no new clip wired). No new likeness; no Pokemon/Sonic art or code.

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640 RGBA. I see a gray stick figure on a gray floor: arms wide with one arm raised, stepping legs, hips in a dance step. Matches manifest record for cmu-dance-lambada (arms wide one raised, stepping legs, dance step, frame 36 of 72). PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640 RGBA. I see a gold mannequin in a standing step, arms slightly out. Matches manifest (mid-frame step, arms slightly out). PASS.
- previews/b3-quat2-Dance_Loop-0_25.png: 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640 RGBA. I see the gold mannequin stepping with arms swinging out. Matches manifest 0.25 record. PASS.
- previews/b3-quat2-Dance_Loop-0_75.png: 389,479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640 RGBA. I see the gold mannequin in the opposite step. Matches manifest 0.75 record. PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640 RGBA. I see an FK stick render (front x-y and side z-y panels, blue skeleton with orange joints) titled 15_04 dance window source frame 12800. Matches manifest cj-dance-15-04 verified-fk-stick-render record. PASS.

Eye-check: 5/5 PASS.

## DANCE mapping (from wiring-manifest.json, verified firsthand)

Three clips carry action dance; the loader resolves dance to the first:

- cmu-dance-lambada: clip_name cmu_55_02_lambada_loop, source mhvnsnt/western-heart tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (CMU motion), frames 1-72 (preview 36), verification verified-direct-preview, preview previews/b2-dance-lambada-36.png, characters human-player + human-npc. Loader: dance => cmu-dance-lambada.
- quat-dance: clip_name Dance_Loop, Quaternius CC0 glTF, frames 0-24, verification verified-direct-preview, preview previews/b3-quat-Dance_Loop.png.
- cj-dance-15-04: clip_name 15_04 dance loop (multi-activity trial, dance window), CMU 15_04.bvh, source frames 12625-13100 @120fps (96 @24fps), verification verified-fk-stick-render, preview previews/b1073-dance-1504-12800.png.

## Disposition

Verification batch with NO manifest change: fresh upstream fetch shows 0 changed vs the 2713 baseline, manifest re-measured identical, loader sweep 88/88 on both slots, DANCE eye-check 5/5 PASS. Nothing new wired; nothing beyond CMU/open or Quaternius CC0 motion is in play. Local staging only — no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo touches, no deletions, no overwrites. New 2714-specific files only.

## Self-verification

(appended below after first write)
First-write: 7606 B, md5 1d277860b0e61d78f699bf52c5d2a485.
Re-stat after this append records the final size/md5 (see worker report).
