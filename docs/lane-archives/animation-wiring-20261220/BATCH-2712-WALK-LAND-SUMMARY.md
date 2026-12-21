# BATCH 2712 WALK — LAND SUMMARY

- Verdict: LANDED (verification batch, NO manifest change — fresh upstream fetch showed 0 changed entries).
- Batch: 2712 WALK.
- Chain: 2707 GUARD -> 2708 WALK -> 2709 RUN -> 2710 DANCE -> 2711 GUARD -> 2712 WALK (this batch) -> 2713 RUN (next).
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating.
- Run: autonomous-continue, 2026-11-28 00:55 CST (America/Chicago). Worker session measured run start 2026-11-28T06:56:44Z; land file written 2026-11-28 00:57 CST.
- Worker: animation-wiring LAND worker for batch 2712 WALK, firsthand in own session only. No earlier-run claim adopted without re-measurement.
- Local staging only: NO GitHub push, NO PR, NO work-clone git changes, NO src/assets changes, NO repo touches, NO deletions, NO overwrites. New 2712-specific files only. Wired material stays CMU/open or Quaternius CC0 motion only. No new likeness. No Pokemon/Sonic art or code.

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png. Walk stride, one leg forward / one back.
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png. MOTION ONLY from cape-jones; baked walk.glb never pulled (RESTRICTED). Mid-stride walk at Blender frame 173 (side).
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png. MOTION ONLY from cape-jones; baked walk.glb never pulled (RESTRICTED). Mid-stride walk at Blender frame 159 (side).
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png. Formal walk: upright, stiff, arms at sides, one leg forward — a formal/stiff gait, distinct from the relaxed Walk_Loop.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png. Carry walk: mid-stride, both hands forward cupped as if carrying. Carried object absent; hand pose + stride only.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png. Zombie walk: hunched shambling stride, arms forward-down.

## Duplicate guard

- Checked before any write, and re-checked immediately before writing this land file: lane home ~/workspace/mochiichao-work/western-heart-anims/, goal hidden_files ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/, /tmp, and home root ~/ for BATCH-2712*.
- Result: NO BATCH-2712* file existed in any of the four locations at either check (ls: No such file or directory in all four, both times). Duplicate guard did NOT fire. This file is the first BATCH-2712 land file.

## Previous batch verification (firsthand, stat/md5sum)

- BATCH-2711-GUARD-LAND-SUMMARY.md: 9,207 B, md5 7500ca32948ff5350774a4ab986eea13, mtime 2026-11-28 06:53:55 UTC. Matches parent dispatch values. NOT re-landed.
- BATCH-2710-DANCE-LAND-SUMMARY.md: 11,026 B, md5 cd5612cd01d9e467beb45e7fdc1b03ac, mtime 2026-11-28 06:48:56 UTC. Matches parent dispatch values. NOT re-landed.
- BATCH-2708-WALK-LAND-SUMMARY.md (previous WALK): 11,258 B, md5 50e7942f78fae1d97625866b4d553c27, mtime 2026-11-28 06:39:42 UTC. Matches parent dispatch values. NOT re-landed.
- Chain confirmed: 2707 GUARD -> 2708 WALK -> 2709 RUN -> 2710 DANCE -> 2711 GUARD -> 2712 WALK.

## Gate probes (series parent-probe-2712-run2712, 2026-11-28T06:56:54Z)

- Goal hidden_files parent-probe-2712-run2712.txt: create rc=0, append rc=0, second-append rc=0; 100 B, md5 f76ada3551c90dabc7d304033d26b77c. Tail verified: CREATE / APPEND / APPEND2 lines all present.
- /tmp parent-probe-2712-run2712.txt: create rc=0, append rc=0, second-append rc=0; 100 B, md5 f76ada3551c90dabc7d304033d26b77c. Tail verified: CREATE / APPEND / APPEND2 lines all present.
- Bulk: goal hidden_files parent-bulk-2712-run2712.txt: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- Gate result: FULL-OK both paths + 5,500 B bulk. No EDQUOT or other failure.

## Upstream re-verification (fresh fetch only)

- New script: fetch_upstream_2712_land.py in lane home (2,542 B), adapted from fetch_upstream_2711_land.py: same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects, docstring says 2712 WALK, dest = ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2712_worker_fresh_upstream.json.
- Fresh JSON: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2712_worker_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Result: 6 dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Diff vs baseline wh_batch2711_worker_fresh_upstream.json (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): byte-identical (diff empty, cmp clean), 0 changed entries. No new candidate appeared; nothing pulled, nothing wired.
- Main heads observed by this worker's fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (PR #1868, 2026-11-27T22:08:24Z); Mochiichao-Diamond-Version-2d-fresh-start 2f544714362d992a42947d9c76692859148ce281 (PR #431, 2026-11-27T16:06:59Z). Both match parent dispatch values.
- Disposition: 0 changed, so 2712 WALK lands as a verification batch with NO manifest change.

## Manifest + loader verification (fresh, read-only except new files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Unchanged by this batch (0 changed upstream).
- Clips wired: 128. Distinct actions: 88. Vocabulary: 84 entries (action_vocabulary).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null in the loader with recorded reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never wired).
- Integrity: staged files present 128/128 (0 missing). Previews referenced: 128 distinct, all 128 present; previews/*.png on disk: 209. Manifest counts.total_bytes (distinct pulled files): 115,629,453 B; files_pulled 58.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (total 128). Retarget: 0/128 done = 0 percent (128/128 pending, all to WH-Canonical-22).
- Loader check: NEW wh_batch2712_land_loader_check.mts in lane home, run with Node against wiring-loader.ts, log at ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2712_land_loader_check.log (5,155 B, md5 657ff1ead5477a096c9aae654bfa2e68). Full sweep: human-player 88/88 resolve, human-npc 88/88 resolve. Spot-checks: walk => quat-walk (Walk_Loop, frames 0-32, previews/walk.png); walk-formal => quat-walk-formal (frames 0-32); walk-carry => ual2-walk-carry (frames 0-48); walk-zombie => ual2-walk-zombie (frames 0-32); guard/guard-sword/run/dance/idle/sit/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; intro, attack-kick (from 143_24), A_TPose all null with pending reasons.

## Eye-check — WALK family (firsthand, this session)

- previews/walk.png (378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640): golden mannequin mid-stride, one leg forward planted with foot flat, other leg trailing back with heel raised, arms swinging low at the sides, torso upright. Matches the manifest record (Walk stride, one leg forward / one back). PASS as recorded verified-direct-preview.
- previews/b5-walk-0201-173-side.png (319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640): grey stick-figure skeleton, side view, mid-stride — one leg forward-down toward the ground, other leg bent back with foot raised, arms low in a walking swing. Matches the manifest record (mid-stride walk at Blender frame 173, side). PASS as recorded verified-direct-preview.
- previews/b5-walk-0701-159-side.png (325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640): grey stick-figure skeleton, side view, mid-stride — one leg forward with knee bent, other leg trailing, arms low swinging. Matches the manifest record (mid-stride walk at Blender frame 159, side). PASS as recorded verified-direct-preview.
- No new preview rendered (no new clip wired). No new likeness; no Pokemon/Sonic art or code.

## System state

- Boot btime (/proc/stat): 1795842768 — matches parent dispatch value.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 32M used, 481M available (7 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Lane-home BATCH totals

- Before this land file: BATCH-*.md 2,581; BATCH-*-SUMMARY.md 2,576; BATCH-*-LAND-SUMMARY.md 165.
- After this land file: BATCH-*.md 2,582; BATCH-*-SUMMARY.md 2,577; BATCH-*-LAND-SUMMARY.md 166. Verified after write below.

## Next batch

- 2713 RUN (rotation WALK -> RUN -> DANCE -> GUARD repeating; chain 2712 WALK -> 2713 RUN).

## Unfinished work (with counts)

- Retarget to WH-Canonical-22: 0/128 = 0 percent done (128 pending, all recorded in manifest; no retarget run in this batch).
- pending_not_wired actions: 0/3 = 0 percent wired (intro, attack-kick (from 143_24), A_TPose — all stay unwired by recorded reason, no segment invented).
- Upstream candidates needing wire-up: 0/62 entries changed this run = nothing new owed from upstream.

## Self-verification

- First-write measurement (after initial write, before this block was appended): BATCH-2712-WALK-LAND-SUMMARY.md 9,720 B, md5 f4166b58424a5f072fa59f0dce548c5f, mtime 2026-11-28 06:57:31 UTC.
- Lane-home counts after first write: BATCH-*.md 2,582; BATCH-*-SUMMARY.md 2,577; BATCH-*-LAND-SUMMARY.md 166 — verified by count in this session.
- Final size/md5/mtime after this append are re-measured by the worker and reported in the run report (this block does not state final values, to avoid self-reference).
