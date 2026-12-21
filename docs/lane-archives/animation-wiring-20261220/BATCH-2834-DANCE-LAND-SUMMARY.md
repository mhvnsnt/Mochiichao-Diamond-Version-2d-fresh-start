# BATCH-2834 DANCE — LAND SUMMARY (run0150, 2026-12-05 01:50 CST autonomous-continue)

Verdict: LANDED. Local-staging-only verification. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only. Playable/deployable NOT claimed (Pages 404 this run).

Rotation: 2833 RUN -> 2834 DANCE -> next 2835 GUARD. Landing stands by ACTION DANCE. Previous batch 2833 RUN landed. This batch: 2834 DANCE. Next: 2835 GUARD.

## Duplicate guard (before any 2834 write, firsthand)
- Lane home `BATCH-2834*`: none (ls: No such file or directory).
- hidden_files `*batch2834*`: none. `*run0150*`: none before my writes.
- Lane-home counts before (my own measure, ls-based): BATCH-*.md 2717, *-SUMMARY.md 2713, *-LAND-SUMMARY.md 287, total entries 4257 (ls -1 | wc -l).

## Gate probes (my own series run0150, NEW files, create + append, printf with text as argument)
- hidden_files/parent-probe-run0150a.txt: create rc=0, append rc=0, 102 B, md5 a6c4ae17ab9a543b8d6b0f4c5d76642d, contents "parent-probe run0150a hidden_files create 2026-12-05 01:50 CST worker 2834 DANCE" / "append line run0150a". FULL-OK.
- lane home parent-probe-run0150b.txt: create rc=0, append rc=0, 99 B, md5 19893a789d4170e0a52cc8ab4dc81119, contents "parent-probe run0150b lane-home create 2026-12-05 01:50 CST worker 2834 DANCE" / "append line run0150b". FULL-OK.
- /tmp/parent-probe-run0150c.txt: create rc=0, append rc=0, 93 B, md5 68459ba17ecab4ec8f1a70567a6a6332, contents "parent-probe run0150c tmp create 2026-12-05 01:50 CST worker 2834 DANCE" / "append line run0150c". FULL-OK.
- ~/parent-probe-run0150d.txt: create rc=0, append rc=0, 94 B, md5 8d797a3b9efbf470293192e663ee1549, contents "parent-probe run0150d home create 2026-12-05 01:50 CST worker 2834 DANCE" / "append line run0150d". FULL-OK.
- hidden_files/parent-bulk-run0150.txt: 5500 B exactly, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0. FULL-OK.
- Boot btime 1796456537 (/proc/stat), date Sat Dec 5 07:51:43 UTC 2026 at probe time. Disk: /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M total, 4.7M used, 508M avail, 1%. Home writes healthy (all probes rc=0).

## Previous-batch verification (stat/md5sum/wc firsthand vs expected)
- BATCH-2833-RUN-LAND-SUMMARY.md: 10851 B, 85 lines, md5 f9e78362078021081e1cf5911c96c96e — MATCH (expected 10851 B / 85 lines / f9e78362).
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d — MATCH (expected 158555 B / 5fea771b).
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — MATCH (expected 64015 B / a34f1491).
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH (expected 10850 B / e0f9940c).
- hidden_files/wh_batch2833_run0145_fresh_upstream.json (baseline): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH (expected 624099ff).
- hidden_files/wh_parent_20261205_0150_fresh_upstream.json (parent fresh fetch): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH (expected 624099ff), identical to baseline (cmp IDENTICAL).
- 6/6 expected claims MATCH from my own measurements.

## Upstream re-verification (fresh fetch, run0150)
- Adapted hidden_files/fetch_upstream_2833_run0145_land.py to NEW hidden_files/fetch_upstream_2834_run0150_land.py (batch label 2834/run0150 + dest wh_batch2834_run0150_fresh_upstream.json; dest verified by grep before running: line 43 dest = ".../wh_batch2834_run0150_fresh_upstream.json"; no 2833 dest remains). Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects. Fetch script 2631 B, md5 a6c4866327f0c82276327c94031beeb1.
- Run rc=0. Dest hidden_files/wh_batch2834_run0150_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries.
- cmp vs 2833 baseline: identical (also identical vs parent 0150 fetch). Changed 0/62 = 0% (per-dir changed 0 in all 6 dirs, by name+sha+size). No new candidate — manifest editing NOT attempted (per scope, read-only stands).
- Main heads (fresh, this run): western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, "Merge pull request #1889 ..."); fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, "Merge pull request #432 ...").
- Open PRs fresh-start: 14 — numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 + PR #429 still pending Mars.

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to NEW hidden_files/wh_batch2834_run0150_pages.html: HTTP 404, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Does NOT serve the game. Playable/deployable NOT claimed.

## Manifest + loader (read-only, derived firsthand)
- Clips total 128, distinct actions 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: pending 128/128 = 100% pending, 0/128 = 0% done (retarget_status pending for all 128; unchanged, by design).
- pending_not_wired 3, reasons present for all 3 (3/3 = 100%): intro; attack-kick (from 143_24); A_TPose.
- DANCE family derived firsthand from wiring-manifest.json:
  - Strict action dance = 3 clips: cmu-dance-lambada frames 1-72 (preview 36) previews/b2-dance-lambada-36.png verified-direct-preview (manifest index 28); quat-dance Dance_Loop frames 0-24 previews/b3-quat-Dance_Loop.png verified-direct-preview (manifest index 39); cj-dance-15-04 15_04 dance loop frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) previews/b1073-dance-1504-12800.png verified-fk-stick-render (manifest index 126).
  - All 3 characters [human-player, human-npc].
  - Supporting previews named in those clips' manifest notes (regex for previews/ paths in notes): cmu-dance-lambada none; quat-dance 2 (previews/b3-quat2-Dance_Loop-0_25.png, previews/b3-quat2-Dance_Loop-0_75.png); cj-dance-15-04 none. Supporting owed: 2, both eye-checked below.
- Loader check: NEW hidden_files/wh_batch2834_run0150_loader_check.mts (DANCE filter actions ["dance"], exhaustive clip lines for dance, pending intro/attack-kick (from 143_24)/A_TPose, retarget counts, absolute paths), run with /opt/hatch-image/bin/bun run, rc=0, log hidden_files/wh_batch2834_run0150_loader_check.log (1074 B, md5 7e82419365010d2b1c0dbe14854115d7; .mts md5 1d0c15112ff6999207e61ae1c8a2d6ea). Log verbatim:

```
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
human-npc dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
clip dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
clip dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png
clip dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128
```

- Loader resolve: human-player 88/88 = 100%, human-npc 88/88 = 100%.

## DANCE eye-check (all 3 DANCE primary previews + 2 supporting previews viewed directly)
1. previews/b2-dance-lambada-36.png — 337824 B, md5 8605a798974b15b0f1d8233aeb517660. I see a grey stick skeleton on a grey floor with arms wide (one arm raised high diagonally, the other out to the side) and legs in a stepping mid-stride, hips shifted in a dance step. Consistent with cmu-dance-lambada (frames 1-72, preview 36, verified-direct-preview, notes "Dance loop: arms wide (one raised), stepping legs, hips in a dance step."). PASS.
2. previews/b3-quat-Dance_Loop.png — 382405 B, md5 f1500b40824357b35d2ae56fbfc26bb8. I see a gold mannequin in a standing step, feet apart, arms held low and slightly out. Consistent with quat-dance mid-frame (notes "mid (step, arms slightly out)"). PASS.
3. previews/b3-quat2-Dance_Loop-0_25.png (supporting) — 389154 B, md5 ea1992b79493d035eb6b57dfaad09aed. I see the gold mannequin stepping with arms swinging out. Consistent with notes "0.25 (stepping, arms swinging out)". PASS.
4. previews/b3-quat2-Dance_Loop-0_75.png (supporting) — 389479 B, md5 1019c8997737a573ecf24fa0a8632601. I see the gold mannequin in the opposite step. Consistent with notes "0.75 (opposite step)". PASS.
5. previews/b1073-dance-1504-12800.png — 58265 B, md5 07a02d3dcc2744c334f1f20431e937db. I see a two-panel FK stick render (front x-y / side z-y, titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)") showing a crouched wide-stance figure with one hand above head level and feet near the ground. Consistent with cj-dance-15-04 (verified-fk-stick-render, notes "crouched wide-stance dance dip... right hand above head"). PASS.
- Eye-check result: 5/5 PASS = 100% (primary 3/3, supporting 2/2).

## DANCE mapping (from loader log this run)
- playClip winner action dance: human-player -> cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72 (preview 36), previews/b2-dance-lambada-36.png); human-npc -> cmu-dance-lambada (same).
- Wired dance clips that do not win: quat-dance (Dance_Loop, frames 0-24) and cj-dance-15-04 (15_04 dance loop, frames 12625-13100). Reason verified in wiring-loader.ts (playClip, lines 194-229; rank switch lines 208-225, sort line 226): playClip filters by character+action, ranks by verification (verified-direct-preview = rank 0 for cmu-dance-lambada and quat-dance; verified-fk-stick-render = rank 5, lowest named, for cj-dance-15-04), sorts ascending by rank (stable sort preserves manifest order), returns matches[0]. cmu-dance-lambada is manifest index 28, quat-dance index 39 — first-resolved at equal rank wins; cj-dance-15-04 (index 126) ranks below both. Both non-winners remain wired and eye-checked PASS this run.

## System state
- Boot btime 1796456537, uptime 10 min at loader-check time (2026-12-05 07:52 UTC / 01:52 CST), load 3.20/3.01/1.83. Disk /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M, 4.8M used, 508M avail, 1%. Home writes healthy (all probes rc=0).

## Guardrails held
PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched. No held items decided. No proprietary files shipped. Printf lesson honoured (printf with text as argument, no percent sign in format string).

## Next batch
2835 GUARD (rotation RUN -> DANCE -> GUARD). Owed with counts: this batch DANCE 3/3 primary clips + 2/2 supporting previews eye-checked = 100% PASS; upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending_not_wired 3/3 reasons present = 100% (3 entries still unwired by design); retarget pending 128/128 = 100% pending, 0/128 = 0% done (unchanged, by design). Owed next: 2835 GUARD land (1 batch), then rotation continues. Pages still 404 (1/1 check this run = not deployable; playable/deployable NOT claimed). PR #428 + PR #429 still pending Mars (2 PRs).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 12006 B, 87 lines, md5 d0a25d12100c47ca1f2a60fd453d241e; after-counts BATCH-*.md 2718 (was 2717, +1 this file), *-SUMMARY.md 2714 (was 2713, +1 this file), *-LAND-SUMMARY.md 288 (was 287, +1 this file), total ls entries 4259 (was 4257; +1 parent-probe-run0150b.txt, +1 this file); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
