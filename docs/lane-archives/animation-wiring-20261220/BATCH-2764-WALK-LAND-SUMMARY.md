# BATCH 2764 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2764 WALK
- Run: 2026-11-28 04:35 CST autonomous-continue animation-wiring land run (worker series run0435, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2760 WALK -> 2761 RUN -> 2762 DANCE -> 2763 GUARD -> 2764 WALK -> next 2765 RUN.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2764/run0435-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2764* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2764* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2634; *-SUMMARY.md 2630; *-LAND-SUMMARY.md 217. After: see self-verification block. Note: parent brief expected *-SUMMARY.md 2629; this run observed 2630 firsthand and reports the observed number without adjusting.

## Gate probes (this run's own series run0435-2764)

- hidden_files probe-run0435-2764-a.txt: create rc=0, append rc=0, second append rc=0; 85 B, md5 c850d056243a3924270a4176d3238b86; content verified (probe-run0435-2764-a create / append / append2 lines).
- /tmp probe-run0435-2764-b.txt: create rc=0, append rc=0, second append rc=0; 85 B, md5 07a5d4388ae1320e90b6052955c19bd6; content verified.
- hidden_files bulk-run0435-2764.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2763-GUARD-LAND-SUMMARY.md (immediate previous): 11,591 B, 93 lines, md5 8ee9651dca4d2d3ef275556273bc3c41, mtime 2026-11-28 10:32:28 UTC. Read in full by this run. Matches parent-observed values exactly. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2764 WALK.
- BATCH-2760-WALK-LAND-SUMMARY.md (previous WALK): 12,775 B, 101 lines, md5 84a98db512da9e77f535eb85f7024e1b, mtime 2026-11-28 10:18:05 UTC. Read in full by this run; matches parent-observed values exactly. Its WALK mapping and eye-check claims match this run's firsthand re-verification below (same 7 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks. (One count note only: parent brief expected *-SUMMARY.md 2629 before this land; this run counted 2630 firsthand. BATCH-*.md 2634 and *-LAND-SUMMARY.md 217 match the parent brief.)

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2764_run0435_land.py (2,548 B, md5 32711b3e69a4fd6f4497debc9a4c75ef, lane home) adapted from fetch_upstream_2763_run0430_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2764 WALK, dest wh_batch2764_run0435_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2764_run0435_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2763 baseline (wh_batch2763_run0430_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0435-2764-pages.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 percent. Previews missing: 0/128 = 0 percent (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2764_run0435_loader_check.mts (1,670 B, md5 0c84ffa9cbece54727384a75196b3b87, in goal hidden_files, adapted from wh_batch2763_run0430_loader_check.mts with WALK-family filter /walk/i and absolute loader/manifest paths) and ran with Bun 1.4.4 against wiring-loader.ts, rc=0. Log wh_batch2764_run0435_loader_check.log: 5,289 B, 22 lines, md5 fc345ec0e999ec61ef249c437adbae22 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- WALK-family resolutions (loader lines exactly as printed): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). Walk-family actions in clips: ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"] (5 actions, 7 clips total including cj-walk-02-01 and cj-walk-07-01 as second/third walk clips; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log).

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. Shows the gold articulated mannequin mid-stride: one leg forward planted, the other back with heel lifted, arms swinging in opposition. Clear walk pose, distinct from idle/run. Matches quat-walk Walk_Loop record (frames 0-32). PASS.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. Grey stick skeleton, side view, mid-stride with legs split front/back, one foot planted and the other in toe-off. Clear walk pose. Matches cj-walk-02-01 record (frames 1-344, preview 173). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. Grey stick skeleton, side view, mid-stride with legs split front/back. Clear walk pose. Matches cj-walk-07-01 record (frames 1-317, preview 159). PASS.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640. Gold mannequin upright mid-stride, legs split, arms controlled at sides. Formal walk read. Matches quat-walk-formal record (frames 0-32). PASS.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640. Gold mannequin stepping with both arms raised forward in a carrying hold. Carry walk read. Matches ual2-walk-carry record (frames 0-48). PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640. Gold mannequin hunched forward, head down, arms hanging, shuffling step. Zombie walk read. Matches ual2-walk-zombie record (frames 0-32). PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640. Gold mannequin in deep crouch, knees bent, hips low, stepping forward. Crouch walk read. Matches quat-crouch-walk record (frames 0-48). PASS.
- Eye-check: 7/7 = 100 percent PASS (7 preview files viewed firsthand).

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

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 19M used, 494M available (4 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0435-2764-a.txt, /tmp/probe-run0435-2764-b.txt, hidden_files/bulk-run0435-2764.txt, /tmp/run0435-2764-pages.html, fetch_upstream_2764_run0435_land.py, hidden_files/wh_batch2764_run0435_fresh_upstream.json, hidden_files/wh_batch2764_run0435_loader_check.mts, hidden_files/wh_batch2764_run0435_loader_check.log, and this land file.

## Next

- Next batch: 2765 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 percent (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 percent (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 12677 B
- First-write md5: 9bbc57326d1d03ec318245cafa4da167
- First-write lines: 92
- Lane-home BATCH count before: BATCH-*.md 2634; *-SUMMARY.md 2630; *-LAND-SUMMARY.md 217
- Lane-home BATCH count after (with this file): BATCH-*.md 2635; *-SUMMARY.md 2631; *-LAND-SUMMARY.md 218
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
