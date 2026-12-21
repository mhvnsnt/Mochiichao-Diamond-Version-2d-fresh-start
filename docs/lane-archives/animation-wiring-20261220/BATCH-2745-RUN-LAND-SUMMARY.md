# BATCH 2745 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2745 RUN
- Run: 2026-11-28 03:07 CST autonomous-continue animation-wiring land run (worker session run0307, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2741 RUN -> 2742 DANCE -> 2743 GUARD -> 2744 WALK -> 2745 RUN -> next 2746 DANCE.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2745/run0307-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2745* land files before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2745* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). hidden_files held only this run's run0307 check files (probe, bulk, fresh upstream, loader check/log), no land file. No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2614; *-SUMMARY.md 2610; *-LAND-SUMMARY.md 198. After: see self-verification block.

## Gate probes (this run's own series run0307-2745)

- hidden_files worker-probe-2745run-land-run0307a.txt: create rc=0, append rc=0; 84 B, md5 749ad9752e5ebef82b88abbef7bb744f; tail verified (create/append lines).
- /tmp worker-probe-2745run-land-run0307b.txt: create rc=0, append rc=0; 84 B, md5 60f22b9368c33e6bd23e4cdf7a8e2546; tail verified.
- hidden_files worker-bulk-2745run-land-run0307.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2744-WALK-LAND-SUMMARY.md (immediate previous): 12,737 B, 102 lines, md5 86a582847edeb66b7c534a0b62d291e4, mtime 2026-11-28 09:05:41 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, walk => quat-walk), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2745 RUN.
- BATCH-2741-RUN-LAND-SUMMARY.md (previous RUN): 10,763 B, 93 lines, md5 2e2967e61a87d76cac03e66b0e3d02e9, mtime 2026-11-28 08:49:06 UTC. Read in full by this run; its RUN mapping and eye-check claims match this run's firsthand re-verification below.
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2745_run0307_land.py (2,547 B, md5 14f07da67aa9124c63b18c70ce886cc2, lane home) adapted from fetch_upstream_2744_run0300_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2745 RUN, dest wh_batch2745_run0307_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2745_run0307_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2744 baseline (wh_batch2744_run0300_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2745.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2745_run0307_loader_check.mts (2,165 B, md5 e79a57077c6d5d60d487294c28358b42, in goal hidden_files, adapted from the 2741 RUN loader check with RUN-family filter /run/i and absolute loader/manifest paths for the hidden_files location) and ran with Bun against wiring-loader.ts, rc=0. Log wh_batch2745_run0307_loader_check.log: 4,581 B, 19 lines, md5 0fe84ec8f0c77356a0e357948d4c9840 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- RUN-family resolutions: run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. sprint => null, pendingReason null (there is no sprint action word; Sprint_Loop is wired under run). Run-family actions in clips (filter /run/i): run (1 action, 2 clips including cj-run-02-03 as the second run clip); jog-family check (/jog|sprint/i): jog (1 action, 1 clip quat-jog). Total run+jog family: 2 actions, 3 clips.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. Shows the gold articulated mannequin in a forward-leaning sprint stride, front leg planted forward, rear leg trailing bent up behind, arms bent in a running pump. Clear sprint/run pose, distinct from walk and idle. Matches quat-run Sprint_Loop record (frames 0-16). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. Shows the same gold mannequin in a jogging stride, legs split front/back, arms in a jog pump, slightly more upright than the sprint frame. Clear jog pose. Matches quat-jog Jog_Fwd_Loop record (frames 0-22). PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. Shows a grey stick skeleton in side view mid-run, legs split fore/aft, arms bent in a running pump. Clear run stride in side profile. Matches cj-run-02-03 record (frames 1-174, preview 88). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 64M used, 449M available (13 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-2745run-land-run0307a.txt, /tmp/worker-probe-2745run-land-run0307b.txt, hidden_files/worker-bulk-2745run-land-run0307.txt, fetch_upstream_2745_run0307_land.py, hidden_files/wh_batch2745_run0307_fresh_upstream.json, hidden_files/wh_batch2745_run0307_loader_check.mts, hidden_files/wh_batch2745_run0307_loader_check.log, /tmp/wh_pages2745.html, and this land file.

## Next

- Next batch: 2746 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10344 B
- First-write md5: fbb827d76b4a4b132c60721e5a35a223
- First-write lines: 84
- Lane-home BATCH count before: BATCH-*.md 2614; *-SUMMARY.md 2610; *-LAND-SUMMARY.md 198
- Lane-home BATCH count after (with this file): BATCH-*.md 2615; *-SUMMARY.md 2611; *-LAND-SUMMARY.md 199
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
