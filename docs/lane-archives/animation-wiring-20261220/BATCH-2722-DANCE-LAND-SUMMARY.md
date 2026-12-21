# BATCH 2722 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2722 DANCE
- Run: 2026-11-28 01:40 CST autonomous-continue (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2721 RUN landed; this 2722 DANCE; next 2723 GUARD.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2722/dance2722-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2722* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2722* file existed (ls: No such file or directory, all four locations). No duplicate; land proceeded.
- Note: hidden_files/parent-probe-2722.txt (68 B, 2026-11-18) is an unrelated old probe, NOT a land file — left untouched.
- Lane-home BATCH count before this land file: 2591 (BATCH-*.md). After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files parent-probe-2722-dance2722a.txt: create rc=0, append1 rc=0, append2 rc=0; 89 B, md5 841645cb5e44d08d16d62bc09422ca40; tail verified (create/append1/append2 lines).
- /tmp parent-probe-2722-dance2722b.txt: create rc=0, append1 rc=0, append2 rc=0; 89 B, md5 6b1c1de36d1294daf9d7bdf7720e217e; tail verified.
- hidden_files parent-bulk-2722-dance2722.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All writes used printf '%s\n' with text as argument.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2721-RUN-LAND-SUMMARY.md: 8,961 B, md5 ad99b5cbc065a9a419efd3e6ec7ab444, 97 lines, mtime 2026-11-28 07:38:19 UTC.
- BATCH-2720-WALK-LAND-SUMMARY.md: 7,798 B, md5 b362d97cf6645aa5a8cb48cd9aef08d6, 80 lines, mtime 2026-11-28 07:34:48 UTC.
- BATCH-2718-DANCE-LAND-SUMMARY.md (previous DANCE): 8,671 B, md5 6fffdb16d116fce9849ea05d7cf6101d, 87 lines, mtime 2026-11-28 07:22:49 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2722_land.py (2,543 B, md5 a6466aab32ca9d0d84a115d990c9501a, lane home) adapted from fetch_upstream_2721_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2722 DANCE, dest wh_batch2722_worker_fresh_upstream.json in hidden_files. (The 2721 script lives in lane home, not hidden_files — followed the predecessor location.)
- Ran it fresh, rc=0. Output wh_batch2722_worker_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2721 baseline (wh_batch2721_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical), diff empty. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages "Site not found"), curl rc=0. Saved /tmp/pages2722-dance2722.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- Clips wired: 128. Distinct actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action).
- Retarget: 0/128 = 0 percent (retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2722_land_loader_check.mts (1,118 B, md5 431c0f65c4727b27e79ddb2d3000bf6b, adapted from 2721) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2722_land_loader_check.log: 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Dance resolution: dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png. Manifest dance clips: cmu-dance-lambada (1-72), quat-dance Dance_Loop (0-24), cj-dance-15-04 (source frames 12625-13100 @120fps, verified-fk-stick-render).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest. No segment invented.

## Eye-check DANCE family (firsthand, no new previews rendered)

- previews/b2-dance-lambada-36.png: 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Shows a grey stick figure on a grey floor: arms wide with one arm raised, stepping legs, hips in a dance step. Matches cmu-dance-lambada record (frame 36 of 72). PASS.
- previews/b3-quat-Dance_Loop.png: 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. Shows a gold mannequin in a standing step, arms slightly out with fists up. Matches quat-dance record (mid-frame step). PASS.
- previews/b3-quat2-Dance_Loop-0_25.png: 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed. Shows the gold mannequin in a standing step, fists up at hip height. Matches 0.25 record. PASS.
- previews/b3-quat2-Dance_Loop-0_75.png: 389,479 B, md5 1019c8997737a573ecf24fa0a8632601. Shows the gold mannequin in a near-identical standing step (distinct file/size/md5 from 0.25; leg weight differs slightly). Matches 0.75 record. PASS.
- previews/b1073-dance-1504-12800.png: 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db. Shows an FK stick render (front x-y and side z-y panels, blue skeleton with orange joints) titled 15_04 dance window source frame 12800. Matches cj-dance-15-04 verified-fk-stick-render record. PASS.
- Eye-check: 5/5 = 100 percent PASS.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 7M used, 506M available (2 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- Anything Tekken-derived or of unclear commercial origin stays local-only and was not staged for any public-repo push; no such file was pulled this run (0 new files pulled).
- New files this run: parent-probe-2722-dance2722a.txt, parent-probe-2722-dance2722b.txt, parent-bulk-2722-dance2722.txt, fetch_upstream_2722_land.py, wh_batch2722_worker_fresh_upstream.json, wh_batch2722_land_loader_check.mts, wh_batch2722_land_loader_check.log, /tmp/pages2722-dance2722.html, and this land file.

## Next

- Next batch: 2723 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 8721 B
- First-write md5: 3cab9d6373931b5a5d3aaa8c5d9474fc
- First-write lines: 79
- Lane-home BATCH count before: 2591
- Lane-home BATCH count after (with this file): 2592
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
