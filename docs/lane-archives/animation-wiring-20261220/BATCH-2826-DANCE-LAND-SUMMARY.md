# BATCH-2826 DANCE LAND SUMMARY — run0110, 2026-12-05 01:10 CST autonomous-continue

## Verdict
LANDED — DANCE family verification complete, local-staging-only. No repo writes. Playable/deployable NOT claimed.

## Batch / run / rotation
- Batch: 2826 DANCE. Worker series run0110. Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous: 2825 RUN LANDED. This batch: 2826 DANCE. Next: 2827 GUARD.
- Landing stands by ACTION (DANCE): 3 wired clips carry action dance.

## Scope
LOCAL-STAGING-ONLY verification. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is NEW with a 2826/run0110-distinct name. Manifest/INVENTORY/loader READ-ONLY (fresh upstream found no new candidate, so no manifest edit; if it had, manifest editing would stop). No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only.

## Duplicate guard (before any 2826 write)
- Lane home BATCH-2826*: none (ls: No such file or directory). PASS.
- hidden_files *batch2826*: none. PASS.
- hidden_files *run0110*: none before this run (worker files created after guard). PASS.
- Parent files listed separately (not worker duplicates): fetch_upstream_parent_20261205_0110.py 5.4K, wh_parent_20261205_0110_fresh_upstream.json 9.0K, ac-0110a.txt 44 B, ac-0110b.txt 44 B, ac-0110-bulk.txt 5.4K (all Dec 5 07:11 UTC).
- Lane-home counts before 2826 (my own measurement): BATCH-*.md 2706, *-SUMMARY.md 2702, *-LAND-SUMMARY.md 279. Matches parent-observed counts.

## Gate probes (series run0110, NEW files, create + append, rc=0 throughout)
- hidden_files/parent-probe-run0110a.txt: 54 B, md5 66e95f7d07bfde408ac567f1db7471c9, contents "gate-probe run0110a create" + "gate-probe run0110a append". rc=0 create, rc=0 append.
- Lane home parent-probe-run0110b.txt: 54 B, md5 cfda4d599141ee2cba4eeffa63781109, contents "gate-probe run0110b create" + "gate-probe run0110b append". rc=0, rc=0.
- /tmp/parent-probe-run0110c.txt: 54 B, md5 060a230d5535675f511e42dafe0c87b9, contents "gate-probe run0110c create" + "gate-probe run0110c append". rc=0, rc=0.
- ~/parent-probe-run0110d.txt: 54 B, md5 237c772af6e3736a001a6923222c77a2, contents "gate-probe run0110d create" + "gate-probe run0110d append". rc=0, rc=0.
- Bulk hidden_files/parent-bulk-run0110.txt: 5500 B, md5 aea4136523edd9484b1cd6bf5f95a022. rc=0.
- Boot btime (/proc/stat): 1796448500. Uptime at run start: 1:43, load ~1.98/2.37/2.44. Disk: /home/hatch 150G, 112G used, 37G avail, 76% (df -h). Home writes healthy at probe time.

## Previous-batch verification (stat/md5sum/wc, compared to parent claims)
- BATCH-2825-RUN-LAND-SUMMARY.md: 9498 B, 91 lines, md5 00582c7b6e04c20f76e318dd974ceec8. Parent claimed 9498 B, 91 lines, md5 00582c7b. MATCH.
- wiring-manifest.json: md5 5fea771be977af36996052af5091355d. Parent claimed 5fea771b. MATCH.
- INVENTORY.md: md5 a34f1491b0711723af27593d4d720659. Parent claimed a34f1491. MATCH.
- wiring-loader.ts: md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Parent claimed e0f9940c. MATCH.
- Baseline hidden_files/wh_batch2825_run0105_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. Parent claimed md5 624099ff. MATCH.

## Upstream re-verification (fresh fetch, run0110)
- Adapted fetch_upstream_2825_run0105_land.py -> NEW hidden_files/fetch_upstream_2826_run0110_land.py (batch label + dest changed to wh_batch2826_run0110_fresh_upstream.json; dest verified by grep before running: line 43). Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects.
- Run rc=0. Dest hidden_files/wh_batch2826_run0110_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (identical to 2825 baseline).
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries across 6 dirs.
- cmp vs 2825 baseline: rc=0 (byte-identical). Changed 0/62 = 0%. No new candidate file; manifest editing stays stopped (no edit made).
- Main heads: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, "Merge pull request #1889"); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, "Merge pull request #432").
- Open PRs (fresh-start): 14 total, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> NEW hidden_files/wh_batch2826_run0110_pages.html. HTTP 404, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, rc=0. Title "Site not found - GitHub Pages". Pages still 404. Playable/deployable NOT claimed.

## Manifest + loader (read-only)
- Clips: 128. Distinct actions: 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: pending=128 (all clips).
- Staged/preview presence: all 3 DANCE primary previews present on disk (sizes below); staged paths are manifest strings (staging/...), not re-verified as local files in this batch beyond preview existence.
- pending_not_wired 3, reasons present in manifest: (1) intro — no intro-distinct segment in 13_17 or any pulled set (full-frame proof in batch 8; no bow/walk-in/taunt anywhere; no segment invented). (2) attack-kick (from 143_24) — 143_24 is a knee raise, not a kick; full-frame proof shows no clean kick apex; do not re-sample. (3) A_TPose — bind pose, not a clip; never wired as an action.
- Loader check NEW hidden_files/wh_batch2826_run0110_loader_check.mts (adapted from wh_batch2825_run0105_loader_check.mts; DANCE family filter actions ["dance"], exhaustive clip lines for action dance, pending intro/attack-kick/A_TPose, retarget counts, absolute paths), run with /opt/hatch-image/bin/bun run, rc=0, log hidden_files/wh_batch2826_run0110_loader_check.log. Log verbatim:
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

## DANCE eye-check (every preview viewed directly with muse.read; 5 images)
Primary clips: 3. Supporting frames: 2 (both quat). Result: 3/3 primary clips = 100% PASS; supporting 2/2 PASS (counted separately).

1. previews/b2-dance-lambada-36.png — 337824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640 PNG. I see a grey stick figure on a grey floor against a dark background, arms wide with one arm raised diagonally up and the other extended out to the side, legs stepping with one knee bent, hips shifted in a dance step. Consistent with cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72, preview frame 36, verified-direct-preview, notes "arms wide (one raised), stepping legs, hips in a dance step"). PASS.
2. previews/b3-quat-Dance_Loop.png — 382405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640 PNG. I see an orange mannequin in a standing step pose, arms slightly out at waist height with fists near the hips, legs in a step stance. Consistent with quat-dance (Dance_Loop, frames 0-24, verified-direct-preview, notes "mid (step, arms slightly out)"). PASS.
3. previews/b3-quat2-Dance_Loop-0_25.png (supporting) — 389154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640 PNG. I see the same orange mannequin stepping, arms swinging out slightly wider than the mid frame. Consistent with quat-dance notes "0.25 (stepping, arms swinging out)". PASS.
4. previews/b3-quat2-Dance_Loop-0_75.png (supporting) — 389479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640 PNG. I see the same orange mannequin in the opposite step (weight shifted to the other leg), arms at a similar height. Consistent with quat-dance notes "0.75 (opposite step)". PASS.
5. previews/b1073-dance-1504-12800.png — 58265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640 PNG. I see an FK stick plot titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)" with front (x-y) and side (z-y) panels: front shows a wide stance with low hips (~12 cm) and one hand above head height (~23 cm vs head ~19-20 cm), feet near the ground; side shows a crouched dip with folded legs. Consistent with cj-dance-15-04 (15_04 dance loop, frames 12625-13100, eye-check preview 12800, verified-fk-stick-render, notes "crouched wide-stance dance dip, hips ~12.3, right hand ~22.3 above head ~19.6, feet near ground"). PASS.

## DANCE mapping
- playClip winner for action dance: human-player -> cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72); human-npc -> cmu-dance-lambada (same). First-resolved dance per 2822 convention, re-verified via loader this run.
- Wired dance clips that do not win: quat-dance (Dance_Loop, frames 0-24, verified-direct-preview) and cj-dance-15-04 (15_04 dance loop, frames 12625-13100, verified-fk-stick-render, ranked lowest in the loader per its manifest notes).

## System state
- Boot btime 1796448500, uptime ~1:44 at land time (2026-12-05 07:12 UTC), load ~2.23/2.38/2.45. Disk /home/hatch 150G total, 112G used, 37G avail, 76%. Home writes healthy (all probes rc=0).

## Guardrails held
PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched. No held items decided. No proprietary files shipped. Printf lesson honoured (printf with text as argument).

## Next batch
2827 GUARD (rotation WALK -> RUN -> DANCE -> GUARD). Owed with counts: this batch DANCE 3/3 primary clips eye-checked = 100% PASS (supporting 2/2 PASS); upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending_not_wired 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Owed next: 2827 GUARD land (1 batch), then rotation continues. Pages still 404 (1/1 check this run = not deployable; playable/deployable NOT claimed).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 10988 B, 89 lines, md5 7f677fdd7d4183d6a5c28883e8233af5; after-counts BATCH-*.md 2707 (was 2706), *-SUMMARY.md 2703 (was 2702), *-LAND-SUMMARY.md 280 (was 279); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
