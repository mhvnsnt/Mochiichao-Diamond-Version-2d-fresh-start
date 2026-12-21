# BATCH 2726 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2726 DANCE
- Run: 2026-11-28 01:55 CST autonomous-continue run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2725 RUN landed; this 2726 DANCE; next 2727 GUARD.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2726/run2726-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2726* before any 2726 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2726* file existed (No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2595; *-SUMMARY.md 2591; *-LAND-SUMMARY.md 179. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files animw2726-run2726a.txt: create rc=0, append1 rc=0, append2 rc=0; 50 B, md5 04113d29a5493d702cde20f2af966694; tail verified (create/append1/append2 lines).
- /tmp animw2726-run2726b.txt: create rc=0, append1 rc=0, append2 rc=0; 50 B, md5 512308a7ad48366f74b1e83d64e47be4; tail verified.
- hidden_files animw2726-bulk-run2726.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2725-RUN-LAND-SUMMARY.md: 9,405 B, 91 lines, md5 c25a0b8d342d5650b5d33c1fa1b55389, mtime 2026-11-28 07:53:55 UTC.
- BATCH-2722-DANCE-LAND-SUMMARY.md (previous DANCE): 9,057 B, 88 lines, md5 67f5b3d60a3db02f17448762b2303a00, mtime 2026-11-28 07:43:14 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2726_run2726_land.py (2,549 B, md5 128f6e7e557d4e5792f3363058c2d6b0, lane home) adapted from fetch_upstream_2725_run2725_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2726 DANCE, dest wh_batch2726_run2726_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2726_run2726_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2725 baseline (wh_batch2725_run2725_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128. Previews missing: 0/128 (firsthand existence check).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2726_run2726_loader_check.mts (1,541 B, md5 9c62958823dbaf0dd47657d25ad125e2) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2726_run2726_loader_check.log: 5,065 B, md5 6c40f2b04c1c13f1438f8109b15f147d.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- DANCE-family resolutions: dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance). Dance-family actions in clips: dance (1 action, 3 clips total including quat-dance and cj-dance-15-04).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Shows a grey stick/joint skeleton mid-dance step, arms wide with one arm raised overhead, torso twisted, legs in a stepping pose with one knee bent and foot lifted. Clear dance pose, distinct from idle/walk. Matches cmu-dance-lambada record (frames 1-72, preview 36). PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Shows a gold articulated mannequin in a standing step pose, arms slightly out with fists low, feet planted mid-step. Mid-frame alone reads as a subtle standing step (as the manifest notes); the two supporting frames confirm the loop: b3-quat2-Dance_Loop-0_25.png (389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) shows stepping with arms swinging out, and b3-quat2-Dance_Loop-0_75.png (389,479 B, md5 1019c8997737a573ecf24fa0a8632601) shows the opposite step. Matches quat-dance Dance_Loop record (frames 0-24). PASS (three-frame read, mid-frame subtle as documented).
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. Shows a pure-Python FK stick render with front (x-y) and side (z-y) joint plots at source frame 12800, limbs spread wide in a dance-window pose with arms raised and legs apart. FK evidence for the documented dance loop window, no Blender render. Matches cj-dance-15-04 record (frames 12625-13100, preview 12800). PASS.
- Eye-check: 3/3 = 100 percent PASS (5 preview files viewed including the two quat supporting frames).

## DANCE mapping (from wiring-manifest.json, verified firsthand)

- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png (second dance clip).
- dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source @120fps) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png (third dance clip).

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 21M used, 492M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/animw2726-run2726a.txt, /tmp/animw2726-run2726b.txt, hidden_files/animw2726-bulk-run2726.txt, fetch_upstream_2726_run2726_land.py, hidden_files/wh_batch2726_run2726_fresh_upstream.json, wh_batch2726_run2726_loader_check.mts, wh_batch2726_run2726_loader_check.log, /tmp/wh_pages2726.html, and this land file.

## Next

- Next batch: 2727 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 9535 B
- First-write md5: 5dd4bd9341bf2bb33a74cfb342fd5f48
- First-write lines: 82
- Lane-home BATCH count before: BATCH-*.md 2595; *-SUMMARY.md 2591; *-LAND-SUMMARY.md 179
- Lane-home BATCH count after (with this file): BATCH-*.md 2596; *-SUMMARY.md 2592; *-LAND-SUMMARY.md 180
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
