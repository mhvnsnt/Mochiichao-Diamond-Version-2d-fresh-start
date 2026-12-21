# BATCH 2732 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2732 WALK
- Run: 2026-11-28 02:15 CST animation-wiring scheduled run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous batch 2731 GUARD landed (verified firsthand by this run, not re-landed); previous WALK was 2728 WALK (verified firsthand by this run, not re-landed); this batch is 2732 WALK; next is 2733 RUN.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2732/run0215-distinct name.

## Duplicate guard

- Checked lane home (~/workspace/mochiichao-work/western-heart-anims/), goal hidden_files (~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/), /tmp, and home root ~/ for BATCH-2732* land files before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2732* land file existed in any of the four locations (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2601; *-SUMMARY.md 2597; *-LAND-SUMMARY.md 185. After: see self-verification block.

## Gate probes (this run's own series run2732)

- hidden_files run2732-probe-A.txt: create rc=0, append1 rc=0, append2 rc=0; 102 B, 3 lines, md5 dae753ece0a8a0f4ff20ac64b577845e; tail verified (create/append1/append2 tail-OK-A lines).
- hidden_files run2732-probe-B.txt: create rc=0, append1 rc=0, append2 rc=0; 102 B, 3 lines, md5 54e8bffd1419af05ce4f9a61bc3604e8; tail verified (create/append1/append2 tail-OK-B lines).
- /tmp run2732-probe-tmpA.txt: create rc=0, append1 rc=0, append2 rc=0; 114 B, 3 lines, md5 6efd68cc387675993df3a15e4ad70910; tail verified.
- /tmp run2732-probe-tmpB.txt: create rc=0, append1 rc=0, append2 rc=0; 114 B, 3 lines, md5 1612d16553b9065552e6b60223e50c9e; tail verified.
- hidden_files run2732-bulk.txt: 5,500 B bulk rc=0, 189 lines, md5 3a8060f0196b13712c48c870915e8137.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never percent in format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2731-GUARD-LAND-SUMMARY.md: 10,786 B, 92 lines, md5 243ceb2c4ceb838eca65df723f63c786, mtime 2026-11-28 08:13:17 UTC. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks.
- BATCH-2728-WALK-LAND-SUMMARY.md (previous WALK): 10,658 B, 96 lines, md5 0f6d2d395153243f176494d299b56c53, mtime 2026-11-28 08:02:24 UTC. Read in full by this run; its WALK mapping (7 clips, 5 actions) and eye-check claims match this run's firsthand re-verification below (this run eye-checked all 7 WALK previews).

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (login mhvnsnt, rc=0).
- Created fetch_upstream_2732_run0215_land.py (2,548 B, md5 dcb6b27e9b235f789eedacab1533d99a, lane home) adapted from fetch_upstream_2731_run0210_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2732 WALK, dest wh_batch2732_run0215_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2732_run0215_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2731 baseline (wh_batch2731_run0210_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2732.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128. Previews missing: 0/128 (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2732_run0215_loader_check.mts (1,624 B, md5 3c3bd9268adccafb8194b5d152627d53) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2732_run0215_loader_check.log: 6,265 B, 28 lines, md5 28f81c1adf392261836c56a243d9344c (in goal hidden_files). Executed filter is /walk/i; log output is correct.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- WALK-family resolutions: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). Walk-family actions in clips: crouch-walk, walk, walk-carry, walk-formal, walk-zombie (5 actions, 7 clips total including cj-walk-02-01 and cj-walk-07-01 as second/third walk clips).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. Shows the gold articulated mannequin mid-stride with one leg forward planted and the other trailing, arms swinging opposite the legs. Clear walking pose, distinct from idle/run. Matches quat-walk Walk_Loop record (frames 0-32). PASS.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. Shows a grey stick skeleton in side view mid-stride, one leg forward and planted, the other trailing bent behind. Clear walking pose. Matches cj-walk-02-01 record (frames 1-344, preview 173). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. Shows a grey stick skeleton in side view mid-stride, legs split front/back with a slight forward lean. Clear walking pose. Matches cj-walk-07-01 record (frames 1-317, preview 159). PASS.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640. Shows the gold mannequin upright and stiff mid-stride, arms held close at the sides, one leg forward. Formal/stiff gait distinct from the relaxed Walk_Loop. Matches quat-walk-formal Walk_Formal_Loop record (frames 0-32). PASS.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640. Shows the gold mannequin mid-stride with both hands forward cupped as if carrying. No carried prop is visible; hand pose + stride only. Matches ual2-walk-carry Walk_Carry_Loop record (frames 0-48). PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640. Shows the gold mannequin hunched forward with head down, arms hanging forward-down, in a shambling stride. Clear zombie-walk pose. Matches ual2-walk-zombie Zombie_Walk_Fwd_Loop record (frames 0-32). PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640. Shows the gold mannequin in a deep crouch, knees bent, torso leaning forward, mid-stride. Distinct from static crouch idle. Matches quat-crouch-walk Crouch_Fwd_Loop record (frames 0-48). PASS.
- Eye-check: 7/7 = 100 percent PASS.

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk).
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png (second walk clip).
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png (third walk clip).
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- TRIM warnings: none for the WALK family (all 7 clips are whole-loop or whole-take frames as listed; no TRIM window applies, unlike guard 3176-3296).
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 26M used, 487M available (6 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/run2732-probe-A.txt, hidden_files/run2732-probe-B.txt, /tmp/run2732-probe-tmpA.txt, /tmp/run2732-probe-tmpB.txt, hidden_files/run2732-bulk.txt, fetch_upstream_2732_run0215_land.py, hidden_files/wh_batch2732_run0215_fresh_upstream.json, wh_batch2732_run0215_loader_check.mts, hidden_files/wh_batch2732_run0215_loader_check.log, /tmp/wh_pages2732.html, and this land file.

## Next

- Next batch: 2733 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 12215 B
- First-write md5: 452ae969b36dbf725761591386fd32fc
- First-write lines: 94
- Lane-home BATCH count before: BATCH-*.md 2601; *-SUMMARY.md 2597; *-LAND-SUMMARY.md 185
- Lane-home BATCH count after (with this file): BATCH-*.md 2602; *-SUMMARY.md 2598; *-LAND-SUMMARY.md 186
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
