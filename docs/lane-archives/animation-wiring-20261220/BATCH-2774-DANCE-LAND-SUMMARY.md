# BATCH 2774 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2774 DANCE
- Run: 2026-11-28 05:25 CST autonomous-continue animation-wiring land run (worker series run0525, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2770 DANCE -> 2771 GUARD -> 2772 WALK -> 2773 RUN -> 2774 DANCE (this batch) -> next 2775 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2774/run0525-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2774* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2774* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded. At first check, /tmp held /tmp/run0525-2774-pages.html (9,115 B, Pages fetch, not a land file). At re-check, the only *2774* names in hidden_files were this run's own files (worker-probe-run0525-2774a.txt, worker-bulk-run0525-2774.txt, wh_batch2774_run0525_fresh_upstream.json, wh_batch2774_run0525_loader_check.mts, wh_batch2774_run0525_loader_check.log) plus parent-probe-2774.txt from 2026-11-18 — none is a BATCH land file. In /tmp at re-check: this run's worker-probe-run0525-2774b.txt and run0525-2774-pages.html only.
- hidden_files/parent-probe-2774.txt verified firsthand: 75 B, md5 cc0e88923a907d84984187b35460b9f1, mtime 2026-11-18 10:42 UTC, content "[2774] parent probe 2026-11-18 ~04:43 CST event-22 clearance-holding check" — an old probe, NOT a land file. Matches parent-observed values exactly. No conflict.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2647; *-SUMMARY.md 2643; *-LAND-SUMMARY.md 227. Matches parent-observed values exactly. After: see self-verification block.

## Gate probes (this run's own series run0525-2774)

- hidden_files worker-probe-run0525-2774a.txt: create rc=0, append rc=0, second-append rc=0; 109 B, 3 lines, md5 1115275bc7ca1d526db5cdd1e18bee5b; content verified (worker-probe-run0525-2774a create / append / second-append lines).
- /tmp worker-probe-run0525-2774b.txt: create rc=0, append rc=0, second-append rc=0; 109 B, 3 lines, md5 a0273a075078c468a86b7493c16ea74d; content verified (worker-probe-run0525-2774b create / append / second-append lines).
- hidden_files worker-bulk-run0525-2774.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2773-RUN-LAND-SUMMARY.md (immediate previous): 13,050 B, 95 lines, md5 94b4af56a794a2300b81099b5b072e3d, mtime 2026-11-28 11:22:30 UTC. Matches parent-observed values exactly (13050 B, 95 lines, md5 94b4af56a794a2300b81099b5b072e3d). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2774 DANCE.
- BATCH-2770-DANCE-LAND-SUMMARY.md (previous DANCE): 13,157 B, 94 lines, md5 1b52dbab0c251adfdde56c2e73f0d8ee, mtime 2026-11-28 11:08:08 UTC (exact mtime verified firsthand). Matches parent-observed values (13157 B, 94 lines, md5 1b52dbab0c251adfdde56c2e73f0d8ee). Read in full by this run. Its DANCE mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2774_run0525_land.py (2,549 B, md5 6062a05ae86b3024129ba481e866b235, lane home) adapted from fetch_upstream_2773_run0520_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2774 DANCE, dest wh_batch2774_run0525_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2774_run0525_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2773 baseline (wh_batch2773_run0520_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431). Both match parent-observed values exactly.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0525-2774-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Matches parent-observed values exactly. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches parent-observed values exactly. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Matches parent-observed values exactly. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Matches parent-observed values exactly. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2774_run0525_loader_check.mts (2,212 B, md5 3d444c9329914ce36980de39f12c6ad4, in goal hidden_files, adapted from wh_batch2770_run0505_loader_check.mts with DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2774_run0525_loader_check.log: 9,007 B, 21 lines, md5 88e69b679a66eafe4f20a389ae456f73 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total including quat-dance and cj-dance-15-04 as second/third dance clips; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640 RGBA. What I see: grey stick skeleton mid-dance on a grey floor, arms wide (one raised up beside the head, the other out to the side), legs stepping with one foot lifted and pointed. Clear dance pose, distinct from idle/walk. CONSISTENT with cmu-dance-lambada record (frames 1-72, preview 36). Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640 RGBA. What I see: gold articulated mannequin mid-step, arms bent swinging low, legs in a stepping pose. Mid-frame alone reads as a standing step, so verified on three frames — mid (this preview), 0.25 (stepping, arms swinging out, previews/b3-quat2-Dance_Loop-0_25.png, 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) and 0.75 (opposite step, previews/b3-quat2-Dance_Loop-0_75.png, 389,479 B, md5 1019c8997737a573ecf24fa0a8632601). CONSISTENT with quat-dance Dance_Loop record (frames 0-24). Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640 RGBA. What I see: FK stick render (front x-y and side z-y plots, source frame 12800): skeleton with arms raised wide and legs apart in a dance stance in both views. Clear dance pose. CONSISTENT with cj-dance-15-04 record (dance window 12625-13100, eye-check preview 12800). Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (5 preview files viewed firsthand).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). retarget_status pending.
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (second dance clip). retarget_status pending.
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (third dance clip). retarget_status pending.
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388. Matches parent-observed value.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 41M used, 472M available (8 pct used). Matches parent-observed 36G free.
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0525-2774a.txt, /tmp/worker-probe-run0525-2774b.txt, hidden_files/worker-bulk-run0525-2774.txt, /tmp/run0525-2774-pages.html, fetch_upstream_2774_run0525_land.py, hidden_files/wh_batch2774_run0525_fresh_upstream.json, hidden_files/wh_batch2774_run0525_loader_check.mts, hidden_files/wh_batch2774_run0525_loader_check.log, and this land file.

## Next

- Next batch: 2775 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 13602 B
- First-write md5: cb08b5bc364cc01c5a9b0d9a1ad60a43
- First-write lines: 85
- Lane-home BATCH count before: BATCH-*.md 2647; *-SUMMARY.md 2643; *-LAND-SUMMARY.md 227
- Lane-home BATCH count after (with this file): BATCH-*.md 2648; *-SUMMARY.md 2644; *-LAND-SUMMARY.md 228
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
