# BATCH 2746 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2746 DANCE
- Run: 2026-11-28 03:17 CST autonomous-continue animation-wiring land run (worker session run0317, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2742 DANCE -> 2743 GUARD -> 2744 WALK -> 2745 RUN -> 2746 DANCE -> next 2747 GUARD.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2746/run0317-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2746* land files before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2746* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). hidden_files held this run's run0317 check files plus the earlier run0310 check files for the same batch slot (probe, bulk, fresh upstream, loader check/log), no land file. No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2615; *-SUMMARY.md 2611; *-LAND-SUMMARY.md 199. After: see self-verification block.

## Gate probes (this run's own series run0317-2746)

- hidden_files worker-probe-2746dance-land-run0317a.txt: create rc=0, append rc=0; 109 B, md5 07693627cdb1f8bf0e432ee93b9f3f44; tail verified (create/append lines).
- /tmp worker-probe-2746dance-land-run0317b.txt: create rc=0, append rc=0; 109 B, md5 7c091ee9708c3eeb1c4c74969e026162; tail verified.
- hidden_files worker-bulk-2746dance-land-run0317.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2745-RUN-LAND-SUMMARY.md (immediate previous): 10,787 B, 93 lines, md5 4cf25bbfda67685c0dedd7b5e1dae0a1 (final on-disk after its self-verification append), mtime 2026-11-28 09:09:23 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, run => quat-run), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2746 DANCE.
- BATCH-2742-DANCE-LAND-SUMMARY.md (previous DANCE): 11,190 B, 94 lines, md5 69c68e0a7a0d31c179ed9d3dcc8e173f (final on-disk), mtime 2026-11-28 08:54:23 UTC. Read in full by this run; its DANCE mapping and eye-check claims match this run's firsthand re-verification below.
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2746_run0317_land.py (2,549 B, md5 b3961e14e2bb0675370e6d46b3a38713, lane home) adapted from fetch_upstream_2746_run0310_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to run0317, dest wh_batch2746_run0317_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2746_run0317_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2745 baseline (wh_batch2745_run0307_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2746_run0317.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2746_run0317_loader_check.mts (1,678 B, md5 07d37db009e09558865a2d09e51f0220, in goal hidden_files, adapted from the run0310 DANCE loader check with DANCE-family filter /dance/i and absolute loader/manifest paths for the hidden_files location) and ran with Bun against wiring-loader.ts, rc=0. Log wh_batch2746_run0317_loader_check.log: 4,734 B, 18 lines, md5 6292b3a3c7f61bef4363d63c6c7aaac2 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- DANCE-family resolutions: dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: dance (1 action, 3 clips total including quat-dance and cj-dance-15-04 as second/third dance clips).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640. Shows a grey stick skeleton mid-dance, arms wide (one raised up beside the head, the other out to the side), legs stepping with one foot lifted and pointed. Clear dance pose, distinct from idle/walk. Matches cmu-dance-lambada record (frames 1-72, preview 36). PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640. Shows the gold articulated mannequin mid-step, arms bent swinging low, legs in a stepping pose. Mid-frame alone reads as a standing step, so verified on three frames — mid (this preview), 0.25 (stepping, arms swinging out, previews/b3-quat2-Dance_Loop-0_25.png, 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) and 0.75 (opposite step, previews/b3-quat2-Dance_Loop-0_75.png, 389,479 B, md5 1019c8997737a573ecf24fa0a8632601). Matches quat-dance Dance_Loop record (frames 0-24). PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640. FK stick render (front x-y and side z-y plots, source frame 12800): skeleton with arms raised wide and legs apart in a dance stance in both views. Clear dance pose. Matches cj-dance-15-04 record (dance window 12625-13100, eye-check preview 12800). PASS.
- Eye-check: 3/3 = 100 percent PASS (5 preview files viewed).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (second dance clip).
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (third dance clip).
- All three dance-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 76M used, 437M available (15 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-2746dance-land-run0317a.txt, /tmp/worker-probe-2746dance-land-run0317b.txt, hidden_files/worker-bulk-2746dance-land-run0317.txt, fetch_upstream_2746_run0317_land.py, hidden_files/wh_batch2746_run0317_fresh_upstream.json, hidden_files/wh_batch2746_run0317_loader_check.mts, hidden_files/wh_batch2746_run0317_loader_check.log, /tmp/wh_pages2746_run0317.html, and this land file.

## Next

- Next batch: 2747 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10781 B
- First-write md5: 7e10da76df1b417a5df0a09a37b716fa
- First-write lines: 84
- Lane-home BATCH count before: BATCH-*.md 2615; *-SUMMARY.md 2611; *-LAND-SUMMARY.md 199
- Lane-home BATCH count after (with this file): BATCH-*.md 2616; *-SUMMARY.md 2612; *-LAND-SUMMARY.md 200
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
