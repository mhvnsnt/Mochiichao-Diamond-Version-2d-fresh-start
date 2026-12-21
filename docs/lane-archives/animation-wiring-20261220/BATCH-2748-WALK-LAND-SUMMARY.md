# BATCH 2748 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2748 WALK
- Run: 2026-11-28 03:20 CST autonomous-continue animation-wiring land run (worker session run0320, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2744 WALK -> 2745 RUN -> 2746 DANCE -> 2747 GUARD -> 2748 WALK -> next 2749 RUN.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2748/run0320-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2748* land files before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2748* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). hidden_files held parent-probe-run0320-2748a.txt (57 B) + parent-bulk-run0320-2748.txt (5,500 B) plus this run's run0320 check files (probe, bulk, fresh upstream, loader check/log), no land file. No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2617; *-SUMMARY.md 2613; *-LAND-SUMMARY.md 201. After: see self-verification block.

## Gate probes (this run's own series run0320-2748)

- hidden_files worker-probe-2748walk-land-run0320a.txt: create rc=0, append rc=0; 44 B, md5 9198cd86ff13dd7276b7edad37d8f568; tail verified (create/append lines).
- /tmp worker-probe-2748walk-land-run0320b.txt: create rc=0, append rc=0; 44 B, md5 de855273866940768a1ae56f76005758; tail verified.
- hidden_files worker-bulk-2748walk-land-run0320.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2747-GUARD-LAND-SUMMARY.md (immediate previous): 11,142 B, 93 lines, md5 f750d3ed04daba5805ca8d7291735af7. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, guard => cmu-guard-13-17), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2748 WALK.
- BATCH-2744-WALK-LAND-SUMMARY.md (previous WALK): 12,737 B, 102 lines, md5 86a582847edeb66b7c534a0b62d291e4. Read in full by this run; its WALK mapping and eye-check claims match this run's firsthand re-verification below.
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2748_run0320_land.py (2,548 B, md5 c4da4cf1be27096b6bde1e402bb5d0be, lane home) adapted from fetch_upstream_2747_run0315_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2748 WALK, dest wh_batch2748_run0320_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2748_run0320_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2747 baseline (wh_batch2747_run0315_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2748_run0320.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 percent. Previews missing: 0/128 = 0 percent (firsthand existence check).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2748_run0320_loader_check.mts (1,667 B, md5 9a04215ba243be43eb5509f56b0a9732, in goal hidden_files, adapted from wh_batch2747_run0315_loader_check.mts with WALK-family filter /walk/i and absolute loader/manifest paths) and ran with Bun against wiring-loader.ts, rc=0. Log wh_batch2748_run0320_loader_check.log: 5,373 B, 22 lines, md5 6c1a608d9d8908ead5d41fcec8087b3d (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- WALK-family resolutions: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32. walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48. walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32. crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48. Walk-family actions in clips: crouch-walk, walk, walk-carry, walk-formal, walk-zombie (5 actions, 7 clips total including cj-walk-02-01 and cj-walk-07-01 as second/third walk clips).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. Shows the gold articulated mannequin mid-stride with one leg forward planted and the other trailing, arms hanging at the sides. Clear walking pose, distinct from idle/run. Matches quat-walk Walk_Loop record (frames 0-32). PASS.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. Shows a grey stick skeleton in side view mid-stride, legs split front/back with one leg forward planted. Clear walking pose. Matches cj-walk-02-01 record (frames 1-344, preview 173). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. Shows a grey stick skeleton in side view mid-stride, legs split front/back with a slight forward lean. Clear walking pose. Matches cj-walk-07-01 record (frames 1-317, preview 159). PASS.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640. Shows the gold mannequin upright mid-stride, arms held close at the sides, one leg forward. Formal/stiff gait; in this single still it reads close to Walk_Loop, distinct clip record. Matches quat-walk-formal Walk_Formal_Loop record (frames 0-32). PASS.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640. Shows the gold mannequin mid-stride with both hands forward cupped as if carrying. No carried prop is visible; hand pose + stride only. Matches ual2-walk-carry Walk_Carry_Loop record (frames 0-48). PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640. Shows the gold mannequin hunched forward with head down, arms hanging forward-down, in a shambling stride. Clear zombie-walk pose. Matches ual2-walk-zombie Zombie_Walk_Fwd_Loop record (frames 0-32). PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640. Shows the gold mannequin in a deep crouch, knees bent, torso leaning forward, mid-stride. Distinct from static crouch idle. Matches quat-crouch-walk Crouch_Fwd_Loop record (frames 0-48). PASS.
- Eye-check: 7/7 = 100 percent PASS. All seven preview paths verified against the manifest/loader output firsthand — every path matches the manifest's actual preview path exactly; no path correction needed.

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
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 89M used, 424M available (18 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-2748walk-land-run0320a.txt, /tmp/worker-probe-2748walk-land-run0320b.txt, hidden_files/worker-bulk-2748walk-land-run0320.txt, fetch_upstream_2748_run0320_land.py, hidden_files/wh_batch2748_run0320_fresh_upstream.json, hidden_files/wh_batch2748_run0320_loader_check.mts, hidden_files/wh_batch2748_run0320_loader_check.log, /tmp/wh_pages2748_run0320.html, and this land file.

## Next

- Next batch: 2749 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 12485 B
- First-write md5: c11fd732995d5cba29158cc33e99f028
- First-write lines: 93
- Lane-home BATCH count before: BATCH-*.md 2617; *-SUMMARY.md 2613; *-LAND-SUMMARY.md 201
- Lane-home BATCH count after (with this file): BATCH-*.md 2618; *-SUMMARY.md 2614; *-LAND-SUMMARY.md 202
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
