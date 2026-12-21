# BATCH 2790 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2790 DANCE
- Run: 2026-11-28 07:07 CST scheduled animation-wiring run (worker series run0707, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2786 DANCE -> 2787 GUARD -> 2788 WALK -> 2789 RUN -> 2790 DANCE (this batch) -> next 2791 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2790/run0707-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2790* before any 2790 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2790* land file existed in any of the four locations (No such file or directory each time). The only *2790* names in hidden_files and ~/ are parent-probe-2790a.txt (~/, 98 B, mtime 2026-11-23) and parent-probe-2790b.txt (hidden_files, 98 B, mtime 2026-11-23) — old gate probes from 2026-11-23, not land files and not a live dispatch. No collision; land proceeded. At re-check, the only run0707 *2790* names were this run's own files (worker-probe-run0707-2790a.txt, worker-bulk-run0707-2790.txt, wh_batch2790_run0707_fresh_upstream.json, wh_batch2790_run0707_loader_check.mts, wh_batch2790_run0707_loader_check.log in hidden_files; fetch_upstream_2790_run0707_land.py in lane home; worker-probe-run0707-2790.txt, run0707-2790-pages.html, run0707-2790-prs.json, run0707-2790-prs.err in /tmp) — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2663; *-SUMMARY.md 2659; *-LAND-SUMMARY.md 243. After: see self-verification block.

## Gate probes (this run's own series run0707-2790)

- hidden_files worker-probe-run0707-2790a.txt: create rc=0, append rc=0; 70 B, md5 938d7dfa5ec140a99bf1ad8fdcc822de; content verified (worker probe run0707 2790 a create / append lines).
- /tmp worker-probe-run0707-2790.txt: create rc=0, append rc=0; 74 B, md5 e7cce588eb9414a56165a73b587a7b52; content verified (worker probe run0707 2790 tmp create / append lines).
- hidden_files worker-bulk-run0707-2790.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2789-RUN-LAND-SUMMARY.md (immediate previous): 12,695 B, 93 lines, md5 320711ad233ca59e92fb2f4dc40cbe3a, mtime 2026-11-28 13:02:00 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2790 DANCE.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2790_run0707_land.py (2,549 B, md5 b2d8786f10ba2926dcf568e24ddd113f, lane home) adapted from fetch_upstream_2789_run0657_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2790 DANCE, dest wh_batch2790_run0707_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2790_run0707_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2789 baseline (wh_batch2789_run0657_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0707-2790-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2790_run0707_loader_check.mts (2,210 B, md5 ce1e8c273bbdfe00b2a98df829ed9c7b, in goal hidden_files, adapted from wh_batch2789_run0657_loader_check.mts with DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2790_run0707_loader_check.log: 9,007 B, 21 lines, md5 50fc2d81845a182311d0d5016fc7ec5c (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. What I see: the pale stick skeleton in three-quarter view with the torso twisted, one arm raised high overhead bent at the elbow, the other arm extended out to the side at shoulder height, and the legs in a crossed stepping stance with one foot planted and the other leg crossing behind — a rhythmic dance pose mid-step, not locomotion and not a guard. CONSISTENT with cmu-dance-lambada cmu_55_02_lambada_loop, frames 1-72, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. What I see: the gold mannequin standing with knees slightly bent in a groove, both arms bent with fists held low in front of the hips, head tilted down — a dance groove pose caught mid-loop, weight settled rather than travelling. CONSISTENT with quat-dance Dance_Loop, frames 0-24, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. What I see: an FK stick-render plot with front (x-y) and side (z-y) panels titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)" — the stick figure has arms raised asymmetrically, one hand high above head level and the other out to the side, with legs in a stepped stance. CONSISTENT with cj-dance-15-04 15_04 dance loop, frames 12625-13100, verified-fk-stick-render. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance; source tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh; staged staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (second dance clip; source assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf; staged staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf).
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (third dance clip; source 3d-assets/animation/mocap-cmu/15_04.bvh; staged staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh; CMU motion only, baked GLB never pulled).
- All three dance clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 54M used, 459M available (11 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0707-2790a.txt, /tmp/worker-probe-run0707-2790.txt, hidden_files/worker-bulk-run0707-2790.txt, /tmp/run0707-2790-pages.html, /tmp/run0707-2790-prs.json, /tmp/run0707-2790-prs.err, fetch_upstream_2790_run0707_land.py, hidden_files/wh_batch2790_run0707_fresh_upstream.json, hidden_files/wh_batch2790_run0707_loader_check.mts, hidden_files/wh_batch2790_run0707_loader_check.log, and this land file.

## Next

- Next batch: 2791 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 13443 B
- First-write md5: 8a35f4882ec8f3de4538f3fbf7e774f6
- First-write lines: 86
- Lane-home BATCH count before: BATCH-*.md 2663; *-SUMMARY.md 2659; *-LAND-SUMMARY.md 243
- Lane-home BATCH count after (with this file): BATCH-*.md 2664; *-SUMMARY.md 2660; *-LAND-SUMMARY.md 244
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
