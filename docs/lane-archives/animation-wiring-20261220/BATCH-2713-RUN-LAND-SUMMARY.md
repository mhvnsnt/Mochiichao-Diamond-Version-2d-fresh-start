# BATCH 2713 RUN — LAND SUMMARY

- Verdict: LANDED (verification batch, NO manifest change — fresh upstream fetch showed 0 changed entries).
- Batch: 2713 RUN.
- Chain: 2709 RUN -> 2710 DANCE -> 2711 GUARD -> 2712 WALK -> 2713 RUN (this batch) -> 2714 DANCE (next).
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating.
- Run: autonomous-continue, 2026-11-28 01:00 CST (America/Chicago). Worker session measured run start 2026-11-28T07:01:36Z; land file written 2026-11-28 01:02 CST.
- Worker: animation-wiring LAND worker for batch 2713 RUN, firsthand in own session only. No earlier-run claim adopted without re-measurement.
- Local staging only: NO GitHub push, NO PR, NO work-clone git changes, NO src/assets changes, NO repo touches, NO deletions, NO overwrites. New 2713-specific files only. Wired material stays CMU/open or Quaternius CC0 motion only. No new likeness. No Pokemon/Sonic art or code.

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png. Forward-leaning sprint stride. Loader resolves run to quat-run (first matching clip).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png. MOTION ONLY from cape-jones; baked run.glb never pulled (RESTRICTED). Run stride at Blender frame 88 (side): longer stride + faster cadence than the walk takes (FK mean speed 0.44 vs ~0.2 for walks).
- jog (adjacent) => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. Jogging stride: forward lean, one leg back, arms pumping. Distinct from walk (Walk_Loop) and sprint (Sprint_Loop).

## Duplicate guard

- Checked before any write, and re-checked immediately before writing this land file: lane home ~/workspace/mochiichao-work/western-heart-anims/, goal hidden_files ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/, /tmp, and home root ~/ for BATCH-2713*.
- Result: NO BATCH-2713* file existed in any of the four locations at either check (ls: No such file or directory in all four, both times). Duplicate guard did NOT fire. This file is the first BATCH-2713 land file.

## Previous batch verification (firsthand, stat/md5sum)

- BATCH-2712-WALK-LAND-SUMMARY.md: 10,252 B, md5 fb3521a894adfc16373598cb1ad2184a, mtime 2026-11-28 06:57:38 UTC. Matches parent dispatch values. NOT re-landed.
- BATCH-2711-GUARD-LAND-SUMMARY.md: 9,207 B, md5 7500ca32948ff5350774a4ab986eea13, mtime 2026-11-28 06:53:55 UTC. Matches parent dispatch values. NOT re-landed.
- BATCH-2709-RUN-LAND-SUMMARY.md (previous RUN): 11,321 B, md5 6c18ce81538c263d795a9a8cfd03971a, mtime 2026-11-28 06:45:56 UTC. Matches parent dispatch values. NOT re-landed.
- Chain confirmed: 2709 RUN -> 2710 DANCE -> 2711 GUARD -> 2712 WALK -> 2713 RUN.

## Gate probes (series parent-probe-2713-run2713, 2026-11-28T07:01:42Z)

- Goal hidden_files parent-probe-2713-run2713.txt: create rc=0, append rc=0, second-append rc=0; 145 B, md5 2183840a0cee02b539b65e6f80098590. Tail verified: create / append / second-append lines all present.
- /tmp parent-probe-2713-run2713.txt: create rc=0, append rc=0, second-append rc=0; 118 B, md5 b3a21b2f1deda55acc44a59150833d2c. Tail verified: create / append / second-append lines all present.
- Bulk: goal hidden_files parent-bulk-2713-run2713.txt: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- Gate result: FULL-OK both paths + 5,500 B bulk. No EDQUOT or other failure.

## Upstream re-verification (fresh fetch only)

- New script: fetch_upstream_2713_land.py in lane home (2,541 B), adapted from fetch_upstream_2712_land.py: same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects, docstring says 2713 RUN, dest = ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2713_worker_fresh_upstream.json.
- Fresh JSON: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2713_worker_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Result: 6 dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Diff vs baseline wh_batch2712_worker_fresh_upstream.json (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): byte-identical (diff empty, cmp clean), 0 changed entries. No new candidate appeared; nothing pulled, nothing wired.
- Main heads observed by this worker's fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (PR #1868, 2026-11-27T22:08:24Z); Mochiichao-Diamond-Version-2d-fresh-start 2f544714362d992a42947d9c76692859148ce281 (PR #431, 2026-11-27T16:06:59Z). Both match parent dispatch values.
- Disposition: 0 changed, so 2713 RUN lands as a verification batch with NO manifest change.

## Manifest + loader verification (fresh, read-only except new files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Unchanged by this batch (0 changed upstream).
- Clips wired: 128. Distinct actions: 88. Vocabulary: 84 entries (action_vocabulary).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null in the loader with recorded reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never wired).
- Integrity: staged files present 128/128 clips (43 distinct staged_path values, all 43 present, 0 missing). Previews referenced: 128 distinct, all 128 present; previews/*.png on disk: 209. Manifest counts.total_bytes (distinct pulled files): 115,629,453 B; files_pulled 58.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (total 128). Retarget: 0/128 done = 0 percent (128/128 pending, all to WH-Canonical-22).
- Loader check: NEW wh_batch2713_land_loader_check.mts in lane home, run with Node against wiring-loader.ts, log at ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2713_land_loader_check.log (5,172 B, md5 ca18c1a4d4cfd2fa1d55f95eda56f80e). Full sweep: human-player 88/88 resolve, human-npc 88/88 resolve. Spot-checks: run => quat-run (Sprint_Loop, frames 0-16, previews/run.png); jog => quat-jog (frames 0-22); walk/walk-formal/walk-carry/walk-zombie/guard/guard-sword/dance/idle/sit/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; intro, attack-kick (from 143_24), A_TPose all null with pending reasons.

## Eye-check — RUN family (firsthand, this session)

- previews/run.png (375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640): golden mannequin in a forward-leaning sprint stride — front leg extended down-forward toward the ground, rear leg bent back with foot raised behind, arms pumping bent at the elbows, torso pitched forward. Matches the manifest record (Forward-leaning sprint stride). PASS as recorded verified-direct-preview.
- previews/b5-run-0203-88-side.png (332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640): grey stick-figure skeleton, side view, long run stride — one leg reaching forward-down, other leg trailing back with foot raised, arms bent in a running pump. Matches the manifest record (run stride at Blender frame 88, side; longer stride than the walk takes). PASS as recorded verified-direct-preview.
- previews/b3-quat-Jog_Fwd_Loop.png (375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640): golden mannequin jogging stride — forward lean, one leg back, arms pumping bent. Matches the manifest record (Jogging stride: forward lean, one leg back, arms pumping; distinct from walk and sprint). PASS as recorded verified-direct-preview.
- No new preview rendered (no new clip wired). No new likeness; no Pokemon/Sonic art or code.

## System state

- Boot btime (/proc/stat): 1795842768 — matches parent dispatch value.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 44M used, 469M available (9 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Lane-home BATCH totals

- Before this land file: BATCH-*.md 2,582; BATCH-*-SUMMARY.md 2,577; BATCH-*-LAND-SUMMARY.md 166.
- After this land file: BATCH-*.md 2,583; BATCH-*-SUMMARY.md 2,578; BATCH-*-LAND-SUMMARY.md 167. Verified after write below.

## Next batch

- 2714 DANCE (rotation WALK -> RUN -> DANCE -> GUARD repeating; chain 2713 RUN -> 2714 DANCE).

## Unfinished work (with counts)

- Retarget to WH-Canonical-22: 0/128 = 0 percent done (128 pending, all recorded in manifest; no retarget run in this batch).
- pending_not_wired actions: 0/3 = 0 percent wired (intro, attack-kick (from 143_24), A_TPose — all stay unwired by recorded reason, no segment invented).
- Upstream candidates needing wire-up: 0/62 entries changed this run = nothing new owed from upstream.

## Self-verification

- First-write measurement (after initial write, before this block was appended): BATCH-2713-RUN-LAND-SUMMARY.md 9,158 B, md5 34079afbcc02ebd4997b77100bec2f74, mtime 2026-11-28 07:02:31 UTC.
- Lane-home counts after first write: BATCH-*.md 2,583; BATCH-*-SUMMARY.md 2,578; BATCH-*-LAND-SUMMARY.md 167 — verified by count in this session.
- Final size/md5/mtime after this append are re-measured by the worker and reported in the run report (this block does not state final values, to avoid self-reference).
