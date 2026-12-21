# CHECKONLY-2867-DANCE-animw0417

Verdict: CHECK-ONLY corroboration (no duplicate land file written)
Run: 2026-12-05 04:17 CST animation-wiring-continue (job mochiichao-animation-wiring-continue), series animw-0417
Chain position: 2866 RUN -> 2867 DANCE (landed by run0377 during this run) -> next 2868 GUARD

## Why check-only
At run start no BATCH-2867 file existed, but the autonomous-continue worker run0377 was already in flight landing 2867 DANCE (its probes/upstream landed 04:16-04:17 CST). Per the lane duplicate guard / no-clobber rule, this run did full firsthand verification and did NOT race-write a second land file. BATCH-2867-DANCE-LAND-SUMMARY.md appeared during this run's loader check; it was then read in full and verified against this run's independent measurements (all match, see below).

## Gate probes (animw-0417, FULL-OK)
- a) hidden_files/animw-0417a.txt — 100 B, md5 93d4c320c2b69d78292f5880d64745c4, create rc=0, append rc=0, tails verified
- b) lane animw-0417b.txt — 100 B, md5 75c808e4300f3b885568308ffc4ba2c3, create rc=0, append rc=0, tails verified
- c) /tmp/animw-0417c.txt — 77 B, md5 831df0c0222fd50460e7871cdc43ce9b, create rc=0, append rc=0, tails verified
- d) ~/animw-0417d.txt — 77 B, md5 b9c8ad9bc179873f83bfaaed2b4a2d66, create rc=0, append rc=0, tails verified
- bulk hidden_files/animw-bulk-0417.txt — 5500 B exact, md5 c2f617762858cacb8d0d46072b12e47d, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC). Boot 894299f6-2bbc-4287-9e00-f1d273ef3e30, uptime -s 2026-12-05 09:46:13 UTC. Disk /home/hatch 150G 112G used 37G avail (76 pct); /tmp 512M 10M used 503M avail (2 pct).

## Fresh upstream (own script)
- Connector proof: ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me -> login mhvnsnt, rc=0
- Script: hidden_files/fetch_upstream_animwiring_20261205_0417.py — 2693 B, md5 a7668dfb27e4fe29272ccc4e0f8237ff, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled)
- Output: hidden_files/wh_animwiring_20261205_0417_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2867_run0415_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566 (saved to hidden_files/wh_animwiring_20261205_0417_pages.html)
Playable/deployable: NOT claimed (Pages does not serve the game).

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_animwiring_20261205_0417_loader_check.mts — 3481 B, md5 acc842946ef1702c980dbba72391c1cf
- Log: hidden_files/wh_animwiring_20261205_0417_loader_check.log — 3107 B, md5 8d0c07f1c02edb1fb7f047021012ae4e (byte-identical to run0377's loader log, same md5)
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- DANCE first-resolved (both slots): cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | preview previews/b2-dance-lambada-36.png | verified-direct-preview
- strict action=="dance" clips: 3 (index 28 cmu-dance-lambada; index 39 quat-dance Dance_Loop frames 0-24; index 126 cj-dance-15-04 frames 12625-13100)
- DANCE family (action/id/clip_name contains dance): 3 clips across 1 action; no additional variants
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## DANCE eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/b2-dance-lambada-36.png — 337824 B, md5 8605a798974b15b0f1d8233aeb517660 — grey stick skeleton, one arm raised bent overhead, other extended to the side, torso twisted, legs staggered with one foot lifted. PASS (unambiguous dance pose).
- previews/b3-quat-Dance_Loop.png — 382405 B, md5 f1500b40824357b35d2ae56fbfc26bb8 — orange mannequin mid-dance-step, knees slightly bent, arms bent with fists at sides, weight shifting between feet. PASS (dance loop mid-frame).
- previews/b1073-dance-1504-12800.png — 58265 B, md5 07a02d3dcc2744c334f1f20431e937db — FK stick render, front (x-y) and side (z-y) panels, arms raised asymmetrically, legs in a stepped stance, labelled "15_04 dance window, source frame 12800". PASS (matches verified-fk-stick-render type).
Eye-check: 3/3 = 100.00% PASS.

## Landed-file verification (firsthand)
- BATCH-2867-DANCE-LAND-SUMMARY.md — 9327 B, 86 lines, md5 8c3122d121489c621ca2dfbf3c1d85ca (read in full this run; landed by run0377 during this run)
- Every checkable claim in it matches this run's independent measurements: upstream md5 624099ffcbf609e540dd7239aad7c87d + 0/62 drift; manifest/retarget/INVENTORY/loader sizes+md5s; loader counts (128 clips, 88/88 both slots, DANCE first-resolved, 3 strict dance, pending checks, 0 missing); preview sizes+md5s; repo heads; 14 open PRs; gh-pages 404; Pages 404/9115 B/md5 1eb970ce. No discrepancy found.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips); all RESTRICTED material stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before this check-only file: lane-home files 4336, BATCH-*.md 2753, *-LAND-SUMMARY.md 321, recursive files 5449 (find . -type f). Note: lane count includes animw-0417b.txt from this run's gate probes and BATCH-2867 landed by run0377.
- After this check-only file (expected): lane-home files 4337, BATCH-*.md 2753, *-LAND-SUMMARY.md 321, recursive files 5450

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 3/3 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2868 GUARD

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
