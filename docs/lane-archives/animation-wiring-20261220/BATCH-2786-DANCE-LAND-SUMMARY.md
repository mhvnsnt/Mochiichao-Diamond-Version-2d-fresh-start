# BATCH 2786 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2786 DANCE
- Run: 2026-11-28 06:37 CST scheduled animation-wiring run (worker series run0637, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2782 DANCE -> 2783 GUARD -> 2784 WALK -> 2785 RUN -> 2786 DANCE (this batch) -> next 2787 GUARD. Landing stands by ACTION (DANCE).
- Concurrency note (stated plainly): this run started targeting 2785 RUN. A parallel run0630 worker landed BATCH-2785-RUN-LAND-SUMMARY.md during this run's checks (mtime 2026-11-28 12:39:26 UTC), so this run did NOT write a second 2785 land file and pivoted to the next rotation batch, 2786 DANCE. This run's run0637-2785 probes and /tmp/run0637-2785-pages.html remain on disk as corroboration only; every 2786 claim below is from this run's own run0637-2786 files and fresh checks.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2786/run0637-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2786* before any 2786 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2786* land file existed in any of the four locations (No such file or directory each time). No collision; land proceeded. At re-check, the only *2786* names were this run's own files (worker-probe-run0637-2786a.txt, worker-bulk-run0637-2786.txt, wh_batch2786_run0637_fresh_upstream.json, wh_batch2786_run0637_loader_check.mts, wh_batch2786_run0637_loader_check.log in hidden_files; fetch_upstream_2786_run0637_land.py in lane home; worker-probe-run0637-2786.txt and run0637-2786-pages.html in /tmp) — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2659; *-SUMMARY.md 2655; *-LAND-SUMMARY.md 239. After: see self-verification block.

## Gate probes (this run's own series run0637-2786)

- hidden_files worker-probe-run0637-2786a.txt: create rc=0, append rc=0; 68 B, md5 53052842c7162138e100414ae1fb32cb; content verified (worker-probe-run0637-2786a create / append lines).
- /tmp worker-probe-run0637-2786.txt: create rc=0, append rc=0; 66 B, md5 d98bf6a384699811af762c54fafe8dc5; content verified (worker-probe-run0637-2786 create / append lines).
- hidden_files worker-bulk-run0637-2786.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2785-RUN-LAND-SUMMARY.md (immediate previous, landed by the parallel run0630 worker): 12,783 B, 93 lines, md5 b82be48990bc7015931de963ec481393, mtime 2026-11-28 12:39:26 UTC. Read in full by this run. Its self-verification first-write figures (12,340 B, 84 lines, md5 63245fda) describe the file before its own appended self-verification block — the on-disk values above include that block, which is the established format, not an error. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2786 DANCE.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2786_run0637_land.py (2,549 B, md5 adbab3708cf813c42ba495c9e0987026, lane home) adapted from fetch_upstream_2785_run0630_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2786 DANCE, dest wh_batch2786_run0637_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2786_run0637_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2785 baseline (wh_batch2785_run0630_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0637-2786-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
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
- Loader check: created wh_batch2786_run0637_loader_check.mts (2,210 B, md5 d1b1c06f99986bba91be150b8de0a84c, in goal hidden_files, adapted from wh_batch2785_run0630_loader_check.mts with DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2786_run0637_loader_check.log: 9,007 B, 21 lines, md5 88e69b679a66eafe4f20a389ae456f73 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. What I see: a grey stick skeleton with arms thrown wide in a dance step — one arm raised diagonally overhead, the other extended out to the side, legs split mid-step (one foot planted, the other leg bent with its foot just leaving the ground), torso upright with a slight twist. A lambada-style dance pose, not a walk or stance. CONSISTENT with cmu-dance-lambada cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. What I see: the gold mannequin in a compact rhythmic step — knees softly bent, feet close together with one foot slightly forward, elbows bent with fists held loosely at waist height, head tilted down. This single mid-frame reads as a standing dance step rather than an unmistakable dance pose on its own; the manifest records this clip as verified on three frames (mid, 0.25, 0.75), and this frame does not contradict that. CONSISTENT with quat-dance Dance_Loop, frames 0-24, verified-direct-preview (three-frame basis per manifest; this run viewed the mid frame only). Verdict: PASS/CONSISTENT (with the single-frame caveat noted).
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. What I see: a two-panel FK stick plot (front x-y and side z-y, titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)") — the stick figure holds its arms up asymmetrically with legs apart in a stepped pose in both views. This is 2D FK evidence, not a mesh render, which matches the clip's verified-fk-stick-render status. CONSISTENT with cj-dance-15-04 15_04 dance loop, frames 12625-13100 (eye-check preview 12800), verified-fk-stick-render. Verdict: PASS/CONSISTENT (as FK stick evidence).
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance; source mhvnsnt/western-heart tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (source mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf).
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (source mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu/15_04.bvh; CMU motion only, baked GLB never pulled).
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 45M used, 468M available (9 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0637-2785a.txt, /tmp/worker-probe-run0637-2785.txt, hidden_files/worker-bulk-run0637-2785.txt, /tmp/run0637-2785-pages.html (2785 corroboration, pre-pivot), hidden_files/worker-probe-run0637-2786a.txt, /tmp/worker-probe-run0637-2786.txt, hidden_files/worker-bulk-run0637-2786.txt, /tmp/run0637-2786-pages.html, fetch_upstream_2786_run0637_land.py, hidden_files/wh_batch2786_run0637_fresh_upstream.json, hidden_files/wh_batch2786_run0637_loader_check.mts, hidden_files/wh_batch2786_run0637_loader_check.log, and this land file.

## Next

- Next batch: 2787 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 14108 B
- First-write md5: fbd553393126a70dbd719a57d3622987
- First-write lines: 87
- Lane-home BATCH count before: BATCH-*.md 2659; *-SUMMARY.md 2655; *-LAND-SUMMARY.md 239
- Lane-home BATCH count after (with this file): BATCH-*.md 2660; *-SUMMARY.md 2656; *-LAND-SUMMARY.md 240
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
