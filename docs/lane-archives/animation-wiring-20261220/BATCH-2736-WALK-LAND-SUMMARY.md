# BATCH 2736 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2736 WALK
- Run: 2026-11-28 02:27 CST animation-wiring scheduled run (worker session run0227, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2733 RUN -> 2734 DANCE -> 2735 GUARD -> 2736 WALK -> next 2737 RUN. Batch 2735 GUARD was landed by the parallel 02:25 animation-wiring run (run0225) moments before this run started; verified firsthand by this run, not re-landed. This run lands 2736 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2736/run0227-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2736* land files before any 2736 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2736* land file existed in lane home, /tmp, or home root (No such file or directory each time); hidden_files held only parent-probe-2736b.txt (2026-11-22 probe, not a land file, left untouched). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2605; *-SUMMARY.md 2601; *-LAND-SUMMARY.md 189. After: see self-verification block.

## Gate probes (this run's own series run0227)

- hidden_files probe-run0227-2736a.txt: create rc=0, append rc=0; 60 B, md5 e976fd59d2a9fb3c60e664c9f83fe1d8; tail verified (create/append lines).
- /tmp probe-run0227-2736b.txt: create rc=0, append rc=0; 60 B, md5 e976fd59d2a9fb3c60e664c9f83fe1d8; tail verified.
- hidden_files bulk-run0227-2736.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2735-GUARD-LAND-SUMMARY.md: 10,829 B, 94 lines, md5 c22b7c5b253d94d9f94027d7964b5935, mtime 2026-11-28 08:27:53 UTC. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed, cmp vs 2734 identical re-verified firsthand), loader (128 clips, 88/88 both slots, guard => cmu-guard-13-17), manifest (158,555 B md5 5fea771b), guard previews (sizes/md5s re-verified firsthand), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below.
- BATCH-2734-DANCE-LAND-SUMMARY.md: 10,716 B, 92 lines, md5 49b419c621f8447ab0d3af3c55e55e08, mtime 2026-11-28 08:23:15 UTC. Read in full by this run; not re-landed.
- BATCH-2732-WALK-LAND-SUMMARY.md (previous WALK): 12,658 B, 103 lines, md5 7b68a2f4df68305cfca5f0325cff862f, mtime 2026-11-28 08:19:10 UTC. Its WALK mapping and eye-check claims match this run's firsthand re-verification below.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2736_run0227_land.py (2,548 B, md5 66ff775888d7ed162334be2301c5b69c, lane home) adapted from fetch_upstream_2735_run0225_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2736 WALK, dest wh_batch2736_run0227_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2736_run0227_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2735 baseline (wh_batch2735_run0225_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2736.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128. Previews missing: 0/128 (firsthand existence check).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2736_run0227_loader_check.mts (1,761 B, md5 5ea2e8ef99e37fb45701efd6e6a5d30a, in goal hidden_files, adapted from the 2735 loader check with WALK-family filter /walk/i and absolute loader/manifest paths for the hidden_files location) and ran with Bun against wiring-loader.ts, rc=0. Log wh_batch2736_run0227_loader_check.log: 6,183 B, 29 lines, md5 d91d4159dbd4cd5743ee882272d391a7 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- WALK-family resolutions: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32. walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48. walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32. crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48. Walk-family actions in clips: crouch-walk, walk, walk-carry, walk-formal, walk-zombie (5 actions, 7 clips total including cj-walk-02-01 and cj-walk-07-01 as second/third walk clips).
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
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 28M used, 485M available (6 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0227-2736a.txt, /tmp/probe-run0227-2736b.txt, hidden_files/bulk-run0227-2736.txt, fetch_upstream_2736_run0227_land.py, hidden_files/wh_batch2736_run0227_fresh_upstream.json, hidden_files/wh_batch2736_run0227_loader_check.mts, hidden_files/wh_batch2736_run0227_loader_check.log, /tmp/wh_pages2736.html, and this land file.

## Next

- Next batch: 2737 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 12336 B
- First-write md5: 5370102871e4bfc178114b746ab63211
- First-write lines: 93
- Lane-home BATCH count before: BATCH-*.md 2605; *-SUMMARY.md 2601; *-LAND-SUMMARY.md 189
- Lane-home BATCH count after (with this file): BATCH-*.md 2606; *-SUMMARY.md 2602; *-LAND-SUMMARY.md 190
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
