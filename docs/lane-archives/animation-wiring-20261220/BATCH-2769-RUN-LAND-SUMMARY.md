# BATCH 2769 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2769 RUN
- Run: 2026-11-28 05:00 CST autonomous-continue animation-wiring land run (worker series run0500, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2764 WALK -> 2765 RUN -> 2766 DANCE -> 2767 GUARD -> 2768 WALK -> 2769 RUN (this batch) -> next 2770 DANCE.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2769/run0500-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2769* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2769* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- hidden_files/parent-probe-2769.txt confirmed firsthand: 75 B, mtime 2026-11-18 10:27 UTC, content "[2769] parent probe 2026-11-18 ~04:28 CST event-22 clearance-holding check" — an old probe, NOT a land file. No conflict.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2642; *-SUMMARY.md 2638; *-LAND-SUMMARY.md 222. After: see self-verification block.

## Gate probes (this run's own series run0500-2769)

- hidden_files probe-run0500-2769-a.txt: create rc=0, append rc=0, second-append rc=0; 86 B, 3 lines, md5 b358581296169d1b85c50de7bdc1125f; content verified (probe-run0500-2769-a create / probe-run0500-2769-a append1 / probe-run0500-2769-a append2).
- /tmp probe-run0500-2769-b.txt: create rc=0, append rc=0, second-append rc=0; 86 B, 3 lines, md5 b319e365907b1c3898fbb8e971820a48; content verified (probe-run0500-2769-b create / probe-run0500-2769-b append1 / probe-run0500-2769-b append2).
- hidden_files bulk-run0500-2769.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). No percent sign was put in a printf format string (printf with text as argument throughout).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2768-WALK-LAND-SUMMARY.md (immediate previous): 14,483 B, 97 lines, md5 05adbd3cb8993e43b7c937eb7cab9325, mtime 2026-11-28 10:59:47 UTC. Matches parent-observed values exactly (14483 B, 97 lines, md5 05adbd3c). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2769 RUN.
- BATCH-2765-RUN-LAND-SUMMARY.md (previous RUN): 12,391 B, 94 lines, md5 fb21758d303295855e22b86ba9ac2ad0, mtime 2026-11-28 10:42:58 UTC. Read in full by this run; its RUN mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- GitHub access proved firsthand: python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me returned login mhvnsnt, rc=0.
- Fetch script: fetch_upstream_2769_run0500_land.py (2,547 B, md5 39c98274f1e471471e10d6773fec5b66, new file in lane home, copied from fetch_upstream_2768_run0455_land.py; same 6 candidate dirs, same custom.github-api route via dynamic_credentials, api.github.com only, no redirects; docstring/dest updated to 2769 RUN, dest wh_batch2769_run0500_fresh_upstream.json in hidden_files).
- Fresh fetch run rc=0. Per-dir counts: mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 6 dirs, 62 entries.
- Fresh JSON: hidden_files/wh_batch2769_run0500_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Byte-diff vs 2768 baseline wh_batch2768_run0455_fresh_upstream.json (9,200 B md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0, byte-identical. Changed entries: 0/62 = 0 pct. This is a verification batch with NO manifest change.
- Main heads observed by the fetch: mhvnsnt/western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge pull request #1868); mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge pull request #431).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ checked firsthand this run: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (/tmp/run0500-2769-pages.html, title "Site not found · GitHub Pages"). Not playable; no playable claim.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches expected values exactly. Untouched this run.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Untouched this run.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Untouched this run.
- Clips wired: 128. Distinct actions in clips: 88. action_vocabulary: 84. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. staged_path missing: 0/128. preview missing: 0/128. pending_not_wired: 3 (intro; attack-kick from 143_24; A_TPose). Retarget: 0/128 = 0 pct (128/128 pending).
- Loader check: hidden_files/wh_batch2769_run0500_loader_check.mts (2,195 B, md5 1896086c61a3249c68bb7dd71d1b8c59, new file, copied from wh_batch2768_run0455_loader_check.mts with RUN-family filter /run/i), run with Bun 1.4.4 (/opt/hatch-image/bin/bun run) against wiring-loader.ts rc=0, log hidden_files/wh_batch2769_run0500_loader_check.log (8,652 B, 20 lines, md5 b8165550d7c455d1a2a3e5147e796b15). Runtime stated plainly: same Bun route as the 2768 and 2765 checks; no new harness invented.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- RUN resolutions exactly as printed: run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. sprint => null, pendingReason null (no clip, no pending record — as printed; Sprint_Loop is wired under run). run-family actions in clips (filter /run/i): ["run"]. Clips: quat-run action=run clip_name=Sprint_Loop preview=previews/run.png verification=verified-direct-preview frames=0-16 retarget_status=pending; cj-run-02-03 action=run clip_name=02_03 (cape-jones motion) preview=previews/b5-run-0203-88-side.png verification=verified-direct-preview frames=1-174 retarget_status=pending. Note: this run used the task-specified /run/i exhaustive filter, so jog appears via the direct check above rather than the exhaustive list; total RUN-family clips including jog = 3 (quat-run, cj-run-02-03, quat-jog), same as 2765.
- Pending nulls with reasons (loader printed): intro => null with full intro reason (no intro-distinct segment in 13_17 across batches 2-8, no segment invented); attack-kick (from 143_24) => null with full 143_24 reason (knee raise, not a clean kick apex, full-frame proof batch 8); A_TPose => null with reason (bind pose, not a clip, never wired).
- Retarget counts (loader printed): retarget_status counts {"pending":128}; retarget_pending_creatures dorowani NOT wired, gabu NOT wired (same text as manifest).

## Eye-check RUN family (viewed firsthand this run, no PASS from md5 alone)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. What I see: gold articulated mannequin in a forward-leaning sprint stride on a grey floor, front leg planted forward, rear leg trailing bent up behind, arms bent in a running pump. Clear sprint/run pose, distinct from walk and idle. CONSISTENT with quat-run Sprint_Loop, frames 0-16, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. What I see: same gold mannequin in a jogging stride, legs split front/back, arms in a jog pump, slightly more upright than the sprint frame. Clear jog pose. CONSISTENT with quat-jog Jog_Fwd_Loop, frames 0-22, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. What I see: grey stick skeleton in side view mid-run, legs split fore/aft, arms bent in a running pump. Clear run stride in side profile. CONSISTENT with cj-run-02-03, frames 1-174 (preview 88), verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check result: 3/3 PASS/CONSISTENT. No new previews rendered this run.

## RUN mapping (this run, firsthand verified)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.
- sprint => null (no sprint action word in the manifest; Sprint_Loop is wired under run). No sprint clip claimed separately.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 30M used, 483M available (6 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run. Not playable; no playable claim.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0500-2769-a.txt, /tmp/probe-run0500-2769-b.txt, hidden_files/bulk-run0500-2769.txt, /tmp/run0500-2769-pages.html, fetch_upstream_2769_run0500_land.py, hidden_files/wh_batch2769_run0500_fresh_upstream.json, hidden_files/wh_batch2769_run0500_loader_check.mts, hidden_files/wh_batch2769_run0500_loader_check.log, and this land file.

## Next

- Next batch: 2770 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 11973 B
- First-write md5: bb9ca6e252522351af9830852717cd48
- First-write lines: 82
- Lane-home BATCH count before: BATCH-*.md 2642; *-SUMMARY.md 2638; *-LAND-SUMMARY.md 222
- Lane-home BATCH count after (with this file): BATCH-*.md 2643; *-SUMMARY.md 2639; *-LAND-SUMMARY.md 223
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
