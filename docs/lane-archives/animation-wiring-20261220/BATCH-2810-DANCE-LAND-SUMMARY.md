# BATCH 2810 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2810 DANCE
- Run: 2026-12-04 23:47 CST scheduled animation-wiring run (worker series run2347, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2809 RUN -> 2810 DANCE (this batch) -> next 2811 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2810/run2347-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2810* before any 2810 land write: no BATCH-2810* land file existed in lane home (No such file or directory); no fetch_upstream_2810* and no wh_batch2810* files in lane home; no 2810 files in /tmp; no 2810 land files in goal hidden_files. No collision; land proceeded. (My own probes use distinct run2347-2810-* names.)
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2683; *-SUMMARY.md 2679; *-LAND-SUMMARY.md 263. After: see self-verification block.

## Gate probes (this run's own series run2347)

- hidden_files run2347-2810-hidden-a.txt create rc=0, append rc=0; 54 B, md5 3d7328f5f19dc0607d3e2b7189d32eda; content verified.
- Lane home run2347-2810-lane-a.txt create rc=0, append rc=0; 54 B, md5 3d7328f5f19dc0607d3e2b7189d32eda; content verified.
- /tmp run2347-2810-tmp.txt create rc=0, append rc=0; 54 B, md5 3d7328f5f19dc0607d3e2b7189d32eda; content verified.
- Home ~/run2347-2810-home-a.txt create rc=0, append rc=0; 54 B, md5 3d7328f5f19dc0607d3e2b7189d32eda; content verified.
- hidden_files run2347-2810-bulk.txt 5,500 B bulk rc=0, md5 fa535bd9cb6328a516b3f9b22e559aeb.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2809-RUN-LAND-SUMMARY.md (immediate previous): 13,012 B, 94 lines, md5 929695e08e88212b1c6dbae3782304f6, mtime 2026-11-29 03:29:59 UTC. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2810_run2347_land.py (2,547 B, md5 fed38b94f9317879045ae31445e10428, lane home) adapted from fetch_upstream_2809_run2127_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2810_run2347_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2810_run2347_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2809 baseline (wh_batch2809_run2127_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Both heads moved since the 2809 run; neither move touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0%. Previews missing: 0/128 = 0% (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Inventory fully wired (firsthand audit this run): every staged animation file carries at least one wired clip (UAL1 glTF 45 clips + UAL2 GLB 42 clips + 16 WH fighting BVHs + 1 lambada BVH + 9 community FBXs + 15 cape-jones motion files = 128 clips; 43 distinct staged paths carry clips); the only staged files with no clip (15) are indexes, licenses, skeleton/bone-map JSONs, the UAL1 FBX library file (clips enumerated via its glTF mirror), and its .bin companion. The only INVENTORY CANDIDATE files never pulled are the 8 Quaternius character-part GLBs (hair/eyebrow meshes, not animation clips — deliberately excluded as meshes-not-clips since Stage 2 batch 1, per STAGE-2-SUMMARY.md). No unwired animation batch remains; this run is a rotation verification land, not a new wiring batch.
- Loader check: created wh_batch2810_run2347_loader_check.mts (1,882 B, md5 e33f1b0b527b496020a80569981d76e6, in goal hidden_files, DANCE-family filter /dance/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2810_run2347_loader_check.log: 4,676 B, 18 lines, md5 7b1dc4c16ca234f144e0bbd1a1c9e728 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- DANCE-family resolutions (loader lines exactly as printed): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: ["dance"] (1 action, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. What I see: a gray stick skeleton in a dance pose — one arm raised high and bent near the head, the other arm extended out to the side, torso upright, legs in a stepping pose with one foot lifted off the ground and the other planted — a mid-step dance frame, not a neutral stand (arms wide and asymmetric, weight shifted onto one leg). CONSISTENT with cmu-dance-lambada cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. What I see: the gold mannequin in a standing step — feet close together mid-step, arms slightly out with fists at waist height, head bowed. On its own this mid-frame reads as a standing step (exactly as the manifest note records), so this clip is verified on the three-frame set below, not on this frame alone. CONSISTENT with quat-dance Dance_Loop, frames 0-24, verified-direct-preview (three-frame read). Verdict: PASS/CONSISTENT (as the mid member of the set).
- previews/b3-quat2-Dance_Loop-0_25.png: 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640. What I see: the gold mannequin stepping with arms swinging out, weight shifted, one foot leading — a rhythmic step phase distinct from the mid-frame. CONSISTENT with quat-dance Dance_Loop at the 0.25 phase. Verdict: PASS/CONSISTENT.
- previews/b3-quat2-Dance_Loop-0_75.png: 389,479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640. What I see: the gold mannequin in the opposite step phase — weight and arm swing reversed versus the 0.25 frame, feet in the alternate step position. Together the 0.25 and 0.75 frames show alternating rhythmic stepping, which is the dance-loop read; neither frame alone is the whole proof. CONSISTENT with quat-dance Dance_Loop at the 0.75 phase. Verdict: PASS/CONSISTENT.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. What I see: a pure-Python FK stick render with front (x-y) and side (z-y) panels for source frame 12800 — the skeleton has arms raised wide (one arm high, the other out), torso upright, legs split in a stepping stance with feet apart — a dance-window pose, not a neutral stand. This is the lowest verification class (verified-fk-stick-render, no Blender on this VM) and is recorded as such; it is not upgraded by this eye-check. CONSISTENT with cj-dance-15-04 15_04 dance loop, frames 12625-13100 (eye-check preview 12800), verified-fk-stick-render. Verdict: PASS/CONSISTENT (at FK-stick-render level, as recorded).
- Eye-check: 5/5 = 100% PASS (5 dance-family preview files viewed firsthand, covering all 3 dance clips).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (plus 0.25/0.75 phase frames b3-quat2-Dance_Loop-0_25.png / b3-quat2-Dance_Loop-0_75.png).
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png.
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1796448500.
- Disk: /home/hatch 150G total, 112G used, 37G available (76% used); /tmp tmpfs 512M total, 4.0K used, 512M available (1% used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2810/run2347): hidden_files/run2347-2810-hidden-a.txt, lane home run2347-2810-lane-a.txt, /tmp/run2347-2810-tmp.txt, ~/run2347-2810-home-a.txt, hidden_files/run2347-2810-bulk.txt, fetch_upstream_2810_run2347_land.py, hidden_files/wh_batch2810_run2347_fresh_upstream.json, hidden_files/wh_batch2810_run2347_loader_check.mts, hidden_files/wh_batch2810_run2347_loader_check.log, /tmp run2347 pages/prs captures, and this land file.

## Next

- Next batch: 2811 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0% (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 14217 B
- Lane-home BATCH count before: BATCH-*.md 2683; *-SUMMARY.md 2679; *-LAND-SUMMARY.md 263
- Lane-home BATCH count after (with this file): BATCH-*.md 2684; *-SUMMARY.md 2680; *-LAND-SUMMARY.md 264
