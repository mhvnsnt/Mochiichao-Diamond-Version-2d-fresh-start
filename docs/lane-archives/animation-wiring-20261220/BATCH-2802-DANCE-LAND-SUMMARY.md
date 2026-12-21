# BATCH 2802 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2802 DANCE
- Run: 2026-11-28 12:27 CST scheduled animation-wiring run (worker series run1227, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2801 RUN -> 2802 DANCE (this batch) -> next 2803 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2802/run1227-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home, hidden_files, /tmp, and ~/ for BATCH-2802* before any 2802 land write (and again immediately before this write): no BATCH-2802* land file existed in lane home, hidden_files, or ~/ (No such file or directory). /tmp held only prior check-only files from runs 1107–1217, which were wiped by the mid-run reboot (see Gate probes); no home land file existed. No collision; land proceeded. (My own probes use distinct run1227w-2802-* pre-reboot and run1227b-2802-* post-reboot names.)
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2675; *-SUMMARY.md 2671; *-LAND-SUMMARY.md 255. After: see self-verification block.

## Gate probes (this run's own series run1227w pre-reboot, run1227b post-reboot)

- Pre-reboot run1227w: hidden_files run1227w-2802-hidden-a.txt create rc=1 Disk quota exceeded, append rc=1, file absent; lane home run1227w-2802-lane-a.txt create rc=1, append rc=1, file absent; hidden_files 5,500 B bulk rc=1, file absent; final retries run1227w-2802-hidden-retry.txt / run1227w-2802-lane-retry.txt both rc=1, files absent. /tmp run1227w-2802-tmp.txt create rc=0, append rc=0, 48 B, md5 007fd1143967483a0764362c9ff283f8, content verified; /tmp bulk 5,500 B rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9. Gate pre-reboot: HOME BLOCKED (EDQUOT on both home paths, /tmp FULL-OK), boot btime 1795884038.
- VM rebooted mid-run: btime changed 1795884038 -> 1795890639; /tmp wiped (all pre-reboot /tmp artifacts destroyed; re-land is a fresh re-run, not copy-back). Pre-reboot upstream/loader verification was discarded and re-run fresh post-reboot below. Eye-check preview viewing was done firsthand this run pre-reboot; preview md5s re-verified post-reboot, unchanged.
- Post-reboot run1227b: hidden_files run1227b-2802-hidden-a.txt create rc=0, append rc=0; 63 B, md5 06e00ff0473fff847bb2231d27b3aca2; content verified. /tmp run1227b-2802-tmp.txt create rc=0, append rc=0; 60 B, md5 fdff2afbe389a623073a0df854606a1e; content verified. Lane home run1227b-2802-lane-a.txt create rc=0, append rc=0; 61 B, md5 0cbaa24bb3a8a2d3a2c2153207137324; content verified. Hidden_files run1227b-2802-bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate post-reboot: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795890639.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2801-RUN-LAND-SUMMARY.md (immediate previous): 11,917 B, 93 lines, md5 c2000773beec920ff00260cac2e3ae61. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run, post-reboot)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2802_run1227_land.py (2,547 B, md5 b4ffbcccb7329822455de480f2818f0d, lane home) adapted from fetch_upstream_2801_run1057_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2802_run1227_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2802_run1227_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2801 baseline (wh_batch2801_run1057_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2802_run1227_loader_check.mts (1,892 B, md5 539aa9881595bb81e73ecb4fd30d46e6, in goal hidden_files, DANCE-family filter /(dance)/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2802_run1227_loader_check.log: 4,836 B, 19 lines, md5 824bcf2ee06897362c655f5bb1e117a4 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. What I see: a gray stick skeleton in three-quarter view, one arm raised diagonally overhead and the other arm extended out to the side, torso twisted, legs stepping with one foot lifted off the ground — a lambada-style dance pose, not a locomotion stride. CONSISTENT with cmu-dance-lambada cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. What I see: the gold mannequin standing with knees slightly bent and feet planted close, fists held low at waist/hip height, head bowed — a looping dance bounce; the mid-frame alone reads as a standing step, so it is verified with the 0.25/0.75 companions below. CONSISTENT with quat-dance Dance_Loop, frames 0-24, verified-direct-preview. Verdict: PASS/CONSISTENT (with companions).
- previews/b3-quat2-Dance_Loop-0_25.png: 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640. What I see: the gold mannequin in a stepping phase, weight shifted with one knee more bent, arms still held low — a dance step phase distinct from the mid-frame. CONSISTENT with quat-dance Dance_Loop. Verdict: PASS/CONSISTENT.
- previews/b3-quat2-Dance_Loop-0_75.png: 389,479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640. What I see: the gold mannequin in the opposite step phase, legs staggered and torso slightly turned, arms low — the alternate half of the dance loop. CONSISTENT with quat-dance Dance_Loop. Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. What I see: an FK stick-render chart titled 15_04 dance window, source frame 12800 (FK stick render, no Blender), with front (x-y) and side (z-y) stick-figure panels; both panels show arms wide with one raised and legs in a stepping dance configuration. CONSISTENT with cj-dance-15-04 15_04 dance loop (multi-activity trial, dance window), frames 12625-13100 (eye-check preview 12800), verified-fk-stick-render. Verdict: PASS/CONSISTENT.
- Eye-check: 5/5 = 100 pct PASS (5 preview files viewed firsthand; md5s re-verified post-reboot, unchanged).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png.
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (CMU motion only, baked GLB never pulled).
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795890639 (rebooted mid-run from 1795884038; no reboot count claimed).
- Disk: /home/hatch 150G total, 112G used, 37G available (76 pct used); /tmp tmpfs 512M total, 2.5M used, 510M available (1 pct used, post-reboot).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2802/run1227): /tmp run1227w pre-reboot probes (lost in reboot), hidden_files/run1227b-2802-hidden-a.txt, /tmp/run1227b-2802-tmp.txt, lane home run1227b-2802-lane-a.txt, hidden_files/run1227b-2802-bulk.txt, fetch_upstream_2802_run1227_land.py, hidden_files/wh_batch2802_run1227_fresh_upstream.json, hidden_files/wh_batch2802_run1227_loader_check.mts, hidden_files/wh_batch2802_run1227_loader_check.log, /tmp run1227b pages/prs captures, and this land file.

## Next

- Next batch: 2803 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 13856 B
- Lane-home BATCH count before: BATCH-*.md 2675; *-SUMMARY.md 2671; *-LAND-SUMMARY.md 255
- Lane-home BATCH count after (with this file): BATCH-*.md 2676; *-SUMMARY.md 2672; *-LAND-SUMMARY.md 256
