# BATCH 2715 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2715 GUARD
- Run time: 2026-11-28 01:07 CST scheduled run; worker verification 2026-11-28 01:07 CST (07:07 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Goal hidden_files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating
- Chain: 2711 GUARD -> 2712 WALK -> 2713 RUN -> 2714 DANCE -> 2715 GUARD (this batch) -> 2716 WALK (next)

## Duplicate guard

Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2715* before any write, and re-checked immediately before writing this land file. No BATCH-2715 land file existed in any of the four locations at either check. Guard clear; this file is the first 2715 land file.

## Previous batch verification (firsthand stat/md5sum, this session)

- BATCH-2714-DANCE-LAND-SUMMARY.md: 7,739 B, md5 f56fe750302989c2deec58ce812ea269, mtime 2026-11-28 07:07:25 UTC. NOT re-landed.
- BATCH-2713-RUN-LAND-SUMMARY.md: 9,689 B, md5 cf0ecfa06fe7c8f26a8c7d7cffc6300f, mtime 2026-11-28 07:02:36 UTC. NOT re-landed.
- BATCH-2711-GUARD-LAND-SUMMARY.md (previous GUARD): 9,207 B, md5 7500ca32948ff5350774a4ab986eea13, mtime 2026-11-28 06:53:55 UTC. NOT re-landed.

## Gate probes (series parent-probe-2715-run2715)

- hidden_files parent-probe-2715-run2715a.txt: create + append + second-append, all rc=0. 33 B, md5 50cf944122d42b510085868eb5a4474b. Tail verified: gate2715a create / append1 / append2.
- /tmp parent-probe-2715-run2715b.txt: create + append + second-append, all rc=0. 33 B, md5 0c1409d86fe168d2dfb149c3699e9783. Tail verified: gate2715b create / append1 / append2.
- hidden_files parent-bulk-2715.txt: 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- Gate result: FULL-OK (both paths).

## Upstream re-verification (fresh fetch, this session)

- New script: fetch_upstream_2715_land.py, 2,543 B, md5 9448ba6acb6eb59f6e78e680fa0bda15, adapted from fetch_upstream_2714_land.py (same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects, docstring 2715 GUARD, dest wh_batch2715_worker_fresh_upstream.json). Run fresh, rc=0.
- New JSON: wh_batch2715_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, mtime 2026-11-28 07:07:43 UTC. 6 dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2714 baseline (wh_batch2714_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0, diff empty. Changed: 0.
- Main heads observed by this fetch: western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (PR #1868, 2026-11-27T22:08:24Z); fresh-start main 2f544714362d992a42947d9c76692859148ce281 (PR #431, 2026-11-27T16:06:59Z). Pages HTTP 404 (curl, this session).

## Manifest + loader verification (read-only, this session)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC — unchanged.
- Clips wired: 128. Distinct actions: 88. Vocabulary: 84 entries. Pending not wired: 3 (intro; attack-kick from 143_24; A_TPose). Retarget: 0/128. Verification mix: verified-direct-preview 111, partial-direct-preview 5, verified-joint-render 10, verified-fk-stick-render 2. Staged files missing: none. Previews missing: none.
- New loader check: wh_batch2715_land_loader_check.mts, 1,118 B, md5 ca4c7fb701e6ff457e532c2bd32c3d78, run with Node against wiring-loader.ts, rc=0. Log: wh_batch2715_land_loader_check.log, 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Full sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Spot-checks (human-player): guard => cmu-guard-13-17 frames 3176-3296 TRIM; guard-sword => ual2-guard-sword 0-29; run => quat-run Sprint_Loop frames 0-16; jog => quat-jog Jog_Fwd_Loop 0-22; walk => quat-walk Walk_Loop 0-32; walk-formal => quat-walk-formal 0-32; walk-carry => ual2-walk-carry 0-48; walk-zombie => ual2-walk-zombie 0-32; dance => cmu-dance-lambada frames 1-72; idle => quat-idle 0-60; sit => quat-sit 0-40; attack-punch => quat-attack-punch 0-20; sit-enter => quat-sit-enter 0-31; sit-exit => quat-sit-exit 0-24; talk => quat-talk 0-70; attack-pistol-shoot => quat-attack-pistol-shoot 0-15. Pending (null with reason): intro, attack-kick (from 143_24), A_TPose — unchanged.

## Eye-check — GUARD family (firsthand view, this session)

No new preview rendered (no new clip wired). No new likeness; no Pokemon/Sonic art or code.

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640 RGBA. I see a gray stick figure with both fists raised high in front of the face/head, feet planted in a wide staggered stance, torso upright. Matches manifest record for cmu-guard-13-17 (fists up in front of face/chest, feet planted, torso upright, preview frame 3236). PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640 RGBA. I see a gold mannequin with both gloved fists up at face height, elbows tucked, legs in a stepping-in stance. Matches manifest record for quat-guard-enter (entry into fighting guard, fists raised at face, stepping forward). PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 RGBA. I see a gold mannequin in a low stance, knees bent, right arm forward-down, left arm back, no sword prop visible. Matches manifest record for ual2-guard-sword (knees bent, one arm forward-down, other arm back; sword prop absent). PASS.

Eye-check: 3/3 PASS.

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png. TRIM, NOT WHOLE FILE: low-motion window 3176-3296 (mean joint speed 0.10, hands ~2 units below head = face height); whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png. Entry into a fighting guard (fists raised at face, stepping forward); guard ENTRY, not held guard, NOT a prefight intro.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Sword block stance; sword prop absent, guard arm pose only.

## System state

- Boot btime (/proc/stat): 1795842768.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 57M used, 456M available (12 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Lane-home BATCH totals

- Before this land file: BATCH-*.md 2,584; BATCH-*-SUMMARY.md 2,579; BATCH-*-LAND-SUMMARY.md 168.
- After this land file: BATCH-*.md 2,585; BATCH-*-SUMMARY.md 2,580; BATCH-*-LAND-SUMMARY.md 169. Verified after write below.

## Next batch

- 2716 WALK (rotation WALK -> RUN -> DANCE -> GUARD repeating; chain 2715 GUARD -> 2716 WALK).

## Unfinished work (with counts)

- Retarget to WH-Canonical-22: 0/128 = 0 percent done (128 pending, all recorded in manifest; no retarget run in this batch).
- pending_not_wired actions: 0/3 = 0 percent wired (intro, attack-kick (from 143_24), A_TPose — all stay unwired by recorded reason, no segment invented).
- Upstream candidates needing wire-up: 0/62 entries changed this run = nothing new owed from upstream.

## Disposition

Verification batch with NO manifest change: fresh upstream fetch shows 0 changed vs the 2714 baseline, manifest re-measured identical, loader sweep 88/88 on both slots, GUARD eye-check 3/3 PASS. Nothing new wired; nothing beyond CMU/open or Quaternius CC0 motion is in play. Local staging only — no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo touches, no deletions, no overwrites. New 2715-specific files only.

## Self-verification

- First-write measurement (after initial write, before this block was appended): BATCH-2715-GUARD-LAND-SUMMARY.md 8,342 B, md5 367fff6710bc9685c238eaa788eb0bfb, mtime 2026-11-28 07:08:07 UTC.
- Lane-home counts after first write: BATCH-*.md 2,585; BATCH-*-SUMMARY.md 2,580; BATCH-*-LAND-SUMMARY.md 169 — verified by count in this session.
- Final size/md5/mtime after this append are re-measured by the worker and reported in the run report (this block does not state final values, to avoid self-reference).
