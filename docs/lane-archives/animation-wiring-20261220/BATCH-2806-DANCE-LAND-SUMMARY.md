# BATCH 2806 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2806 DANCE
- Run: 2026-11-28 20:57 CST scheduled animation-wiring run (worker series run2057, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2805 RUN -> 2806 DANCE (this batch) -> next 2807 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2806/run2057-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2806* before any 2806 land write: no BATCH-2806* land file existed in lane home (No such file or directory); no fetch_upstream_2806* and no wh_batch2806* files in lane home; no 2806 files in /tmp; goal hidden_files held only parent-probe-2806b.txt and parent-bulk-2806.txt (parent probes, not lands). No collision; land proceeded. (My own probes use distinct run2057-2806-* names.)
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2679; *-SUMMARY.md 2675; *-LAND-SUMMARY.md 259. After: see self-verification block.

## Gate probes (this run's own series run2057)

- hidden_files run2057-2806-hidden-a.txt create rc=0, append rc=0; 58 B, md5 7a62ef41ac9d6f077402ab374e87c493; content verified.
- Lane home run2057-2806-lane-a.txt create rc=0, append rc=0; 54 B, md5 8464379c92008bcd86c3d0dea1b2a00a; content verified.
- /tmp run2057-2806-tmp.txt create rc=0, append rc=0; 48 B, md5 5c0a4cf3f4ce7a7b9f5dc29153e0ae91; content verified.
- hidden_files run2057-2806-bulk.txt 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795920264 (same boot as the 2805 run; no reboot since).

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2805-RUN-LAND-SUMMARY.md (immediate previous): 13,025 B, 94 lines, md5 ea7084c75bd02d0b58c6fefd06d2a895, mtime 2026-11-29 02:47:40 UTC (its first-write size was 12,749 B; the self-verification block appended after first write accounts for the growth). Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2806_run2057_land.py (2,547 B, md5 d82a7484a88b160adc70f32c0d3adc09, lane home) adapted from fetch_upstream_2805_run2037_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2806_run2057_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2806_run2057_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2805 baseline (wh_batch2805_run2037_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431). Both unchanged from the 2805 run.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Inventory fully wired (firsthand audit this run): every staged animation file carries at least one wired clip (UAL1 glTF 45 clips + UAL2 GLB 42 clips + 16 WH fighting BVHs + 1 lambada BVH + 9 community FBXs + 15 cape-jones motion files = 128 clips); the only staged files with no clip are indexes, licenses, skeleton/bone-map JSONs, the UAL1 FBX library file (clips enumerated via its glTF mirror), and its .bin companion. The only INVENTORY CANDIDATE files never pulled are the 8 Quaternius character-part GLBs (hair/eyebrow meshes, not animation clips — deliberately excluded as meshes-not-clips since Stage 2 batch 1, per STAGE-2-SUMMARY.md). No unwired animation batch remains; this run is a rotation verification land, not a new wiring batch.
- Loader check: created wh_batch2806_run2057_loader_check.mts (1,876 B, md5 1669c08ab7c6689452cf3ea0c1f47069, in goal hidden_files, DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2806_run2057_loader_check.log: 4,569 B, 17 lines, md5 06ecccf2d64499122816cc5d6b178354 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. What I see: a gray stick skeleton mid-dance-step — one arm raised high and bent over the head, the other extended out to the side, legs stepping with one foot lifted and bent, hips shifted — an asymmetric dance pose, not idle (arms/legs displaced) and not walk (no stride travel read, arms expressive). CONSISTENT with cmu-dance-lambada cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. What I see: the gold mannequin in a standing step, knees slightly bent, feet close together, fists low at the sides — alone this single mid-frame reads as a standing step, exactly as the manifest note states; it is not claimed as a dramatic dance pose on its own. Verdict as part of the 3-frame set below: PASS/CONSISTENT.
- previews/b3-quat2-Dance_Loop-0_25.png: 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640. What I see: the gold mannequin stepping in place with weight shifted, one knee more bent, arms swinging slightly out from the sides. CONSISTENT with quat-dance Dance_Loop at the 0.25 phase. Verdict: PASS/CONSISTENT.
- previews/b3-quat2-Dance_Loop-0_75.png: 389,479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640. What I see: the gold mannequin in the opposite in-place step, torso turned slightly, arms still low — together with the mid and 0.25 frames this shows an in-place stepping rhythm distinct from idle (feet/knees/weight move across the three frames). CONSISTENT with quat-dance Dance_Loop, frames 0-24, verified-direct-preview (three-frame verification as documented; subtle loop, honestly noted). Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. What I see: an FK stick-figure plot (front x-y and side z-y panels, titled 15_04 dance window, source frame 12800) with limbs spread wide, arms raised/out, legs apart in a stepping pose — a stick plot, not a Blender render, matching its verified-fk-stick-render label. CONSISTENT with cj-dance-15-04 15_04 dance loop, frames 12625-13100 (preview 12800). Verdict: PASS/CONSISTENT.
- Eye-check: 5/5 = 100 pct PASS (5 dance-family preview files viewed firsthand, covering all 3 dance clips; quat-dance judged as its documented 3-frame set).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png.
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png.
- All three dance clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795920264.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 3.3M used, 509M available (1 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2806/run2057): hidden_files/run2057-2806-hidden-a.txt, lane home run2057-2806-lane-a.txt, /tmp/run2057-2806-tmp.txt, hidden_files/run2057-2806-bulk.txt, fetch_upstream_2806_run2057_land.py, hidden_files/wh_batch2806_run2057_fresh_upstream.json, hidden_files/wh_batch2806_run2057_loader_check.mts, hidden_files/wh_batch2806_run2057_loader_check.log, /tmp run2057 pages/prs captures, and this land file.

## Next

- Next batch: 2807 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 13630 B
- Lane-home BATCH count before: BATCH-*.md 2679; *-SUMMARY.md 2675; *-LAND-SUMMARY.md 259
- Lane-home BATCH count after (with this file): BATCH-*.md 2680; *-SUMMARY.md 2676; *-LAND-SUMMARY.md 260
