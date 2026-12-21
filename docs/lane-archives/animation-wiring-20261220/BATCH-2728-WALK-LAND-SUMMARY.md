# BATCH 2728 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2728 WALK
- Run: 2026-11-28 02:00 CST animation-wiring scheduled run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2727 GUARD landed (verified firsthand by this run, not re-landed); this 2728 WALK; next 2729 RUN.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2728/run2728-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2728* before any 2728 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2728* land file existed (parent-probe-2728*.txt probe files in hidden_files are probes, not land files). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2597; *-SUMMARY.md 2593; *-LAND-SUMMARY.md 181. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files wh_batch2728_run2728_gateprobe.txt: create rc=0, append1 rc=0, append2 rc=0; 39 B, md5 59af83e9c9d7b4c1f796d175f7c1d95c; tail verified (create/append1/append2 lines).
- /tmp wh_batch2728_run2728_gateprobe.txt: create rc=0, append1 rc=0, append2 rc=0; 36 B, md5 88d3375058e07fb4704b0d38bda28ebc; tail verified.
- hidden_files wh_batch2728_run2728_bulk.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2727-GUARD-LAND-SUMMARY.md: 11,253 B, 94 lines, md5 e08791966b7f82cb8ad89b99504b1341. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, guard => cmu-guard-13-17), and manifest (158,555 B md5 5fea771b) claims all match this run's independent checks.
- BATCH-2724-WALK-LAND-SUMMARY.md (previous WALK): 10,872 B, 98 lines, md5 e01a216693c7321700f8f97d24442be9.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2728_run2728_land.py (2,548 B, md5 2effdb701fa269e8cc28f4c9517abce9, lane home) adapted from fetch_upstream_2727_run2727_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2728 WALK, dest wh_batch2728_run2728_fresh_upstream.json in hidden_files. Note: first run wrote to a sed-mangled dest (wh_batch2727_run2728_fresh_upstream.json, 9,200 B); dest corrected and fetch re-run fresh to the correct dest; the misnamed file is left in place (no deletions).
- Ran it fresh, rc=0. Output wh_batch2728_run2728_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2727 baseline (wh_batch2727_run2727_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2728.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2728_run2728_loader_check.mts (1,556 B, md5 501b04096621eafccf095b46b8277309) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2728_run2728_loader_check.log: 5,901 B, md5 e8eb26b14ceb1ea97c1a6e8c4d63875f. Note: the check list repeats "guard" once (harmless duplicate line in the log) and the executed filter is /walk/i; the log output is correct.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- WALK-family resolutions: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). Walk-family actions in clips: crouch-walk, walk, walk-carry, walk-formal, walk-zombie (5 actions, 7 clips total including cj-walk-02-01 and cj-walk-07-01 as second/third walk clips).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. Shows a grey stick skeleton in side view mid-stride, one leg forward and planted, the other trailing bent behind. Clear walking pose, distinct from idle/run. Matches cj-walk-02-01 record (frames 1-344, preview 173). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. Shows a grey stick skeleton in side view mid-stride, legs split front/back with a slight forward lean. Clear walking pose. Matches cj-walk-07-01 record (frames 1-317, preview 159). PASS.
- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. Shows the gold articulated mannequin mid-stride with arms swinging opposite the legs. Clear walking pose. Matches quat-walk Walk_Loop record (frames 0-32). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk).
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png (second walk clip).
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png (third walk clip).
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 21M used, 492M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/wh_batch2728_run2728_gateprobe.txt, /tmp/wh_batch2728_run2728_gateprobe.txt, hidden_files/wh_batch2728_run2728_bulk.txt, fetch_upstream_2728_run2728_land.py, hidden_files/wh_batch2728_run2728_fresh_upstream.json, hidden_files/wh_batch2727_run2728_fresh_upstream.json (misnamed first-run dest, left in place), wh_batch2728_run2728_loader_check.mts, wh_batch2728_run2728_loader_check.log, /tmp/wh_pages2728.html, and this land file.

## Next

- Next batch: 2729 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10215 B
- First-write md5: d4031b112e1ca282b345f8db072b2f6f
- First-write lines: 87
- Lane-home BATCH count before: BATCH-*.md 2597; *-SUMMARY.md 2593; *-LAND-SUMMARY.md 181
- Lane-home BATCH count after (with this file): BATCH-*.md 2598; *-SUMMARY.md 2594; *-LAND-SUMMARY.md 182
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
