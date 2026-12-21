# BATCH 2765 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2765 RUN
- Run: 2026-11-28 04:40 CST autonomous-continue animation-wiring land run (worker series run0440, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2761 RUN -> 2762 DANCE -> 2763 GUARD -> 2764 WALK -> 2765 RUN -> next 2766 DANCE.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2765/run0440-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2765* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2765* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded. The only *2765* name found was hidden_files/parent-probe-2765.txt (not a BATCH file) and an agent directory, neither a land duplicate.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2636; *-SUMMARY.md 2632; *-LAND-SUMMARY.md 218 (includes a parallel BATCH-ANIMW-0437-HIT-REACTIONS-SUMMARY.md — observed firsthand and reported as counted). After: see self-verification block.

## Gate probes (this run's own series run0440-2765)

- hidden_files run0440-2765-probe-hidden.txt: create rc=0, append rc=0, second append rc=0; 132 B, 3 lines, md5 17c06a96f06bb4b15cf5baae3efecb8c; content verified (run0440-2765 gate probe hidden line1 / line2 append / line3 second append).
- /tmp run0440-2765-probe-tmp.txt: create rc=0, append rc=0, second append rc=0; 123 B, 3 lines, md5 d65d6a3f565b44ba0fa780008c4aed5f; content verified.
- hidden_files run0440-2765-bulk.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2764-WALK-LAND-SUMMARY.md (immediate previous): 13,120 B, 101 lines, md5 3b334d3c0098f5d22b58bcfe835bedad, mtime 2026-11-28 10:37:59 UTC. Read in full by this run. Matches parent-observed values exactly. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2765 RUN.
- BATCH-2761-RUN-LAND-SUMMARY.md (previous RUN): 12,273 B, 94 lines, md5 c00c3734bfb5eb0ff07fdf034c8d1202, mtime 2026-11-28 10:22:52 UTC. Read in full by this run; matches parent-observed values exactly. Its RUN mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2765_run0440_land.py (2,547 B, md5 e8195f731c1f683f269c5d08ae19919f, lane home) adapted from fetch_upstream_2764_run0435_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2765 RUN, dest wh_batch2765_run0440_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2765_run0440_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2764 baseline (wh_batch2764_run0435_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0440-2765-pages.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 percent. Previews missing: 0/128 = 0 percent (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2765_run0440_loader_check.mts (2,225 B, md5 51bb17726d2e1e809a11023332047c29, in goal hidden_files, adapted from wh_batch2764_run0435_loader_check.mts with RUN-family filter /run|jog|sprint/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun 1.4.4 against wiring-loader.ts, rc=0. Log wh_batch2765_run0440_loader_check.log: 8,823 B, 21 lines, md5 38ee621f7315c1ffe0f41b794812dbc0 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- RUN-family resolutions (loader lines exactly as printed): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. sprint => null, pendingReason null (there is no sprint action word; Sprint_Loop is wired under run). Run-family actions in clips (filter /run|jog|sprint/i): ["jog","run"] (2 actions, 3 clips total including cj-run-02-03 as the second run clip; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. Shows the gold articulated mannequin in a forward-leaning sprint stride, front leg planted forward, rear leg trailing bent up behind, arms bent in a running pump. Clear sprint/run pose, distinct from walk and idle. Matches quat-run Sprint_Loop record (frames 0-16). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. Shows the same gold mannequin in a jogging stride, legs split front/back, arms in a jog pump, slightly more upright than the sprint frame. Clear jog pose. Matches quat-jog Jog_Fwd_Loop record (frames 0-22). PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. Shows a grey stick skeleton in side view mid-run, legs split fore/aft, arms bent in a running pump. Clear run stride in side profile. Matches cj-run-02-03 record (frames 1-174, preview 88). PASS.
- Eye-check: 3/3 = 100 percent PASS (3 preview files viewed firsthand).

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). Source: mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip). Source: mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu/02_03.bvh.
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. Source: mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- sprint => null (no sprint action word in the manifest; Sprint_Loop is wired under run). No sprint clip claimed separately.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 20M used, 493M available (4 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/run0440-2765-probe-hidden.txt, /tmp/run0440-2765-probe-tmp.txt, hidden_files/run0440-2765-bulk.txt, /tmp/run0440-2765-pages.html, fetch_upstream_2765_run0440_land.py, hidden_files/wh_batch2765_run0440_fresh_upstream.json, hidden_files/wh_batch2765_run0440_loader_check.mts, hidden_files/wh_batch2765_run0440_loader_check.log, and this land file.

## Next

- Next batch: 2766 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 percent (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 percent (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 11948 B
- First-write md5: 5c1f81041786e97f0290304d7c17954c
- First-write lines: 85
- Lane-home BATCH count before: BATCH-*.md 2636; *-SUMMARY.md 2632; *-LAND-SUMMARY.md 218
- Lane-home BATCH count after (with this file): BATCH-*.md 2637; *-SUMMARY.md 2633; *-LAND-SUMMARY.md 219
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
