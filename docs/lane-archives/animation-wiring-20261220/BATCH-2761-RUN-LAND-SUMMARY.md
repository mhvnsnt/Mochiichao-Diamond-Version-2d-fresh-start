# BATCH 2761 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2761 RUN
- Run: 2026-11-28 04:20 CST autonomous-continue animation-wiring land run (worker series run0420, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2757 RUN -> 2758 DANCE -> 2759 GUARD -> 2760 WALK -> 2761 RUN -> next 2762 DANCE.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2761/run0420-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2761* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2761* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2630; *-SUMMARY.md 2625; *-LAND-SUMMARY.md 214. After: see self-verification block.
- Count mismatch flagged honestly: BATCH-2760 self-verification claimed after-counts 2630/2626/214. Parent recount and this run's recount before land both give 2630/2625/214 — the *-SUMMARY.md count differs by 1 (2760 file claims 2626, observed 2625). Numbers not adjusted; reported as observed.

## Gate probes (this run's own series run0420-2761)

- hidden_files probe-run0420-2761-a.txt: create rc=0, append rc=0, second-append rc=0; 56 B, md5 557e949a1d14b41898952ce6a05f3dc1; content verified (create / append / second-append lines).
- /tmp probe-run0420-2761-b.txt: create rc=0, append rc=0, second-append rc=0; 56 B, md5 f43242e18dc78777ef55bc114fef2485; content verified.
- hidden_files bulk-run0420-2761.txt: 5,500 B bulk rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7.
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/tails verified firsthand). No percent sign was put in a printf format string (printf with text as argument throughout).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2760-WALK-LAND-SUMMARY.md (immediate previous): 12,775 B, 101 lines, md5 84a98db512da9e77f535eb85f7024e1b, mtime 2026-11-28 10:18:05 UTC. Read in full by this run. Matches parent-observed values exactly. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2761 RUN. One mismatch: its self-verification after-count for *-SUMMARY.md (2626) differs by 1 from observed 2625 (see Duplicate guard).
- BATCH-2757-RUN-LAND-SUMMARY.md (previous RUN): 11,678 B, 93 lines, md5 5d506c72a4a76d399a6a37adc5f9fa73, mtime 2026-11-28 10:02:56 UTC. Read in full by this run; matches parent-observed values exactly. Its RUN mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: the 2760 SUMMARY-count after-claim noted above only. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2761_run0420_land.py (2,547 B, md5 1cddef40358c2a8076936c5de4e43f47, lane home) adapted from fetch_upstream_2760_run0415_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2761 RUN, dest wh_batch2761_run0420_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2761_run0420_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2760 baseline (wh_batch2760_run0415_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0420-2761-pages.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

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
- Loader check: created wh_batch2761_run0420_loader_check.mts (1,674 B, md5 6c0485fc2e1e28b1e85746719a1c3f51, in goal hidden_files, adapted from wh_batch2757_run0400_loader_check.mts with RUN-family filter /run/i and absolute loader/manifest paths) and ran with Bun 1.4.4 against wiring-loader.ts, rc=0. Log wh_batch2761_run0420_loader_check.log: 4,524 B, 18 lines, md5 ca6e2ab2d3759ffb2067e5aff58643db (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- RUN-family resolutions (loader lines exactly as printed): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. sprint => null, pendingReason null (there is no sprint action word; Sprint_Loop is wired under run). Run-family actions in clips (filter /run/i): ["run"] (1 action, 2 clips including cj-run-02-03 as the second run clip); jog-family: jog (1 action, 1 clip quat-jog). Total run+jog family: 2 actions, 3 clips.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log).

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. Shows the gold articulated mannequin in a forward-leaning sprint stride, front leg planted forward, rear leg trailing bent up behind, arms bent in a running pump. Clear sprint/run pose, distinct from walk and idle. Matches quat-run Sprint_Loop record (frames 0-16). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. Shows the same gold mannequin in a jogging stride, legs split front/back, arms in a jog pump, slightly more upright than the sprint frame. Clear jog pose. Matches quat-jog Jog_Fwd_Loop record (frames 0-22). PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. Shows a grey stick skeleton in side view mid-run, legs split fore/aft, arms bent in a running pump. Clear run stride in side profile. Matches cj-run-02-03 record (frames 1-174, preview 88). PASS.
- Eye-check: 3/3 = 100 percent PASS (3 preview files viewed firsthand).

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). Source: mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip). Source: mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu/02_03.bvh.
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. Source: mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 15M used, 498M available (3 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0420-2761-a.txt, /tmp/probe-run0420-2761-b.txt, hidden_files/bulk-run0420-2761.txt, /tmp/run0420-2761-pages.html, fetch_upstream_2761_run0420_land.py, hidden_files/wh_batch2761_run0420_fresh_upstream.json, hidden_files/wh_batch2761_run0420_loader_check.mts, hidden_files/wh_batch2761_run0420_loader_check.log, and this land file.

## Next

- Next batch: 2762 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 percent (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 percent (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 11830 B
- First-write md5: c3742b4061b19f8435eb94d8cf84c8fd
- First-write lines: 85
- Lane-home BATCH count before: BATCH-*.md 2630; *-SUMMARY.md 2625; *-LAND-SUMMARY.md 214
- Lane-home BATCH count after (with this file): BATCH-*.md 2631; *-SUMMARY.md 2626; *-LAND-SUMMARY.md 215
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
