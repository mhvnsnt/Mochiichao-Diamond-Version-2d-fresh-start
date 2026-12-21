# BATCH 2782 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2782 DANCE
- Run: 2026-11-28 06:05 CST autonomous-continue animation-wiring land run (worker series run0605, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2777 RUN -> 2778 DANCE -> 2779 GUARD -> 2780 WALK -> 2781 RUN -> 2782 DANCE (this batch) -> next 2783 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2782/run0605-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home and goal hidden_files for BATCH-2782* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2782* land file existed in lane home or hidden_files (No such file or directory). No collision; land proceeded. At re-check, the only *2782* names were this run's own files (worker-probe-run0605-2782a.txt, worker-bulk-run0605-2782.txt, wh_batch2782_run0605_fresh_upstream.json, wh_batch2782_run0605_loader_check.mts, wh_batch2782_run0605_loader_check.log in hidden_files; fetch_upstream_2782_run0605_land.py in lane home; worker-probe-run0605-2782.txt and run0605-2782-pages.html in /tmp) — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2655; *-SUMMARY.md 2651; *-LAND-SUMMARY.md 235. After: see self-verification block.

## Gate probes (this run's own series run0605-2782)

- hidden_files worker-probe-run0605-2782a.txt: create rc=0, append rc=0; 119 B, md5 d57d5b237676e5830e1ad996991fc7f3; tail verified (worker-probe-run0605-2782a create / append lines).
- /tmp worker-probe-run0605-2782.txt: create rc=0, append rc=0; 76 B, md5 90087c9a7ab5f6ed201711ef0c3affa3; tail verified (worker-probe-run0605-2782 create / append lines).
- hidden_files worker-bulk-run0605-2782.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/tails verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2781-RUN-LAND-SUMMARY.md (immediate previous): 12,945 B, 94 lines, md5 db236bdc2f0c4bd9ddd2a1d6044e7ae7, mtime 2026-11-28 12:09:06 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2782 DANCE.
- BATCH-2778-DANCE-LAND-SUMMARY.md (previous DANCE, read in full): 14,468 B, 94 lines, md5 5b986583e39b0623ccfda975f7df654a, mtime 2026-11-28 11:49:22 UTC. Read in full by this run. Its upstream/loader/manifest/Pages claims likewise match this run's independent checks. Its DANCE mapping (dance => cmu-dance-lambada frames 1-72 preview 36; 3 dance clips total) matches this run's firsthand re-verification below (same 3 clips, same previews, same frames); its eye-check was re-done independently this run (own wording below, not copied). Its Next names 2779 GUARD.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2782_run0605_land.py (2,549 B, md5 866086b61196114e38d5419c30478720, lane home) adapted from fetch_upstream_2781_run0600_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2782 DANCE, dest wh_batch2782_run0605_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2782_run0605_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2781 baseline (wh_batch2781_run0600_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch and re-verified via github_api.py read: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0605-2782-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 (Docs: sourcing rule (Mars, 2026-11-19)) and #429 (Docs: pre-made parts first rule (Mars, 2026-11-20)), both open.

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
- Loader check: created wh_batch2782_run0605_loader_check.mts (2,208 B, md5 f1f128095a40e047d0f13a2b33e1d0a9, in goal hidden_files, adapted from wh_batch2781_run0600_loader_check.mts with DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2782_run0605_loader_check.log: 9,007 B, 21 lines, md5 88e69b679a66eafe4f20a389ae456f73 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640 RGBA. What I see: a grey stick figure on a grey floor caught mid-step, torso turned, one arm raised and folded above the head while the other arm reaches out to the side, weight carried on one straight leg with the opposite foot lifted and toe pointed just off the ground — a rhythmic, swaying dance step, not a standing or walking pose. CONSISTENT with cmu-dance-lambada record (frames 1-72, preview 36). Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640 RGBA. What I see: a gold articulated mannequin with white ball-joint hands, head tipped down, knees soft and slightly bent, feet close together with one slightly ahead, arms held low and loose at waist height — a single frame reads as a quiet step, so I verified the motion on the two companion frames: at 0.25 (previews/b3-quat2-Dance_Loop-0_25.png, 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) the hips have shifted and the opposite arm carries the lead; at 0.75 (previews/b3-quat2-Dance_Loop-0_75.png, 389,479 B, md5 1019c8997737a573ecf24fa0a8632601) the step has alternated again — together they show a looping side-to-side dance step. CONSISTENT with quat-dance Dance_Loop record (frames 0-24). Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640 RGBA. What I see: a two-panel FK stick plot (front x-y on the left, side z-y on the right, titled "15_04 dance window, source frame 12800") with orange joint dots joined by blue segments — in the front view both arms are thrown wide and high while the legs stand apart; in the side view the figure leans with arms reaching up and forward — a wide, lifted dance stance in both projections. CONSISTENT with cj-dance-15-04 record (dance window 12625-13100, eye-check preview 12800). Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (5 preview files viewed firsthand).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). retarget_status pending.
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (second dance clip). retarget_status pending.
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (third dance clip). retarget_status pending.
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 37M used, 476M available (8 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0605-2782a.txt, /tmp/worker-probe-run0605-2782.txt, hidden_files/worker-bulk-run0605-2782.txt, /tmp/run0605-2782-pages.html, fetch_upstream_2782_run0605_land.py, hidden_files/wh_batch2782_run0605_fresh_upstream.json, hidden_files/wh_batch2782_run0605_loader_check.mts, hidden_files/wh_batch2782_run0605_loader_check.log, and this land file.

## Next

- Next batch: 2783 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 13745 B
- First-write md5: 0a33b4e7a55d33a01017a11f8167c52a
- First-write lines: 87
- Lane-home BATCH count before: BATCH-*.md 2655; *-SUMMARY.md 2651; *-LAND-SUMMARY.md 235
- Lane-home BATCH count after (with this file): BATCH-*.md 2656; *-SUMMARY.md 2652; *-LAND-SUMMARY.md 236
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
