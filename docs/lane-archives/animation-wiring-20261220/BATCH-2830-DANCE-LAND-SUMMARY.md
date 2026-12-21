# BATCH 2830 DANCE — LAND SUMMARY (run0130, 2026-12-05 01:30 CST)

Verdict: LANDED (local staging verification by ACTION DANCE). No GitHub push, no PR, no repo writes, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. Playable/deployable NOT claimed (Pages 404 verified below).

Rotation: RUN -> DANCE -> GUARD -> WALK. Previous 2829 RUN landed. This batch 2830 DANCE. Next 2831 GUARD.

## Duplicate guard (before any 2830 write)
- Lane home BATCH-2830*: none (ls: No such file).
- hidden_files *batch2830* / *run0130*: none before writes.
- Parent files (not duplicates): ac-0130-bulk.txt 5500 B, ac-0130a.txt 32 B, ac-0130b.txt 32 B, autonomous-20261205-0130-log.md 6339 B, fetch_upstream_parent_20261205_0130.py 2625 B, wh_parent_20261205_0130_fresh_upstream.json 9200 B.
- Before counts (mine): BATCH-*.md 2712, *-SUMMARY.md 2708, *-LAND-SUMMARY.md 283, total files 5359. Matches parent claim 2712/2708/283.

## Gate probes (run0130, create+append rc=0 all)
- hidden_files/parent-probe-run0130a.txt 44 B md5 6970818c7f1693de7d5137afd3e6aef0, contents: probe run0130a create / probe run0130a append.
- lane parent-probe-run0130b.txt 44 B md5 29acf9ef4a411c91a163fb5fb821abfe, contents: probe run0130b create / probe run0130b append.
- /tmp/parent-probe-run0130c.txt 44 B md5 df08b04188554f03351dc0948915fc4f, contents: probe run0130c create / probe run0130c append.
- ~/parent-probe-run0130d.txt 44 B md5 d0472fb94895ef49c10cde7e60c93790, contents: probe run0130d create / probe run0130d append.
- hidden_files/parent-bulk-run0130.txt 5500 B md5 aea4136523edd9484b1cd6bf5f95a022 (5500 x B).
- btime 1796448500, uptime up 2:04, df /home/hatch 150G 112G used 37G avail 76%, /tmp 512M 82M used 431M avail 16%.

## Previous-batch verification (all MATCH)
- BATCH-2829-RUN-LAND-SUMMARY.md 10707 B 84 lines md5 be51527f0657e613f612eeaecbd10fda — MATCH.
- wiring-manifest.json 158555 B 3310 lines md5 5fea771be977af36996052af5091355d — MATCH.
- INVENTORY.md 64015 B 414 lines md5 a34f1491b0711723af27593d4d720659 — MATCH.
- wiring-loader.ts 10850 B 258 lines md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH.
- wh_batch2829_run0125_fresh_upstream.json 9200 B 385 lines md5 624099ffcbf609e540dd7239aad7c87d — MATCH.
- wh_parent_20261205_0130_fresh_upstream.json 9200 B 385 lines md5 624099ffcbf609e540dd7239aad7c87d — MATCH.

## Upstream re-verification (fresh fetch run0130)
- Adapted fetch_upstream_2829_run0125_land.py -> fetch_upstream_2830_run0130_land.py; grep-verify dest = wh_batch2830_run0130_fresh_upstream.json, no 2829 dest remains (only stale comment Run0125-distinct). Same 6 dirs, custom.github-api via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects. Run rc=0.
- Dest: 9200 B 385 lines md5 624099ffcbf609e540dd7239aad7c87d. Per-dir: AshLane 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones 13, fighting 16, community 11 = 62 entries.
- cmp vs 2829 baseline: identical. Changed 0/62 = 0% changed. No new candidate; no manifest editing attempted.
- Main heads fresh: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, PR #1889), fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432). Open PRs fresh-start: 14 numbers [47,48,49,51,52,53,54,55,56,57,58,312,428,429].

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> wh_batch2830_run0130_pages.html. HTTP 404, curl rc=0, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title Site not found · GitHub Pages. It does NOT serve the game.

## Manifest + loader (read-only)
- Clips total 128. Distinct actions 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget pending 128 (retarget: pending=128). Counts field: clips_wired 128, pending_actions 3, previews_rendered 209.
- pending_not_wired (3, reasons present): intro (13_17.bvh, no bow/walk-in/taunt segment), attack-kick (from 143_24) (knee not kick), A_TPose (bind pose not a clip).
- DANCE family strict action==dance: 3 clips — MATCH parent derivation:
  - cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72 (preview 36), previews/b2-dance-lambada-36.png, verified-direct-preview, chars human-player+human-npc)
  - quat-dance (Dance_Loop, frames 0-24, previews/b3-quat-Dance_Loop.png, verified-direct-preview; supporting previews/b3-quat2-Dance_Loop-0_25.png + previews/b3-quat2-Dance_Loop-0_75.png, chars human-player+human-npc)
  - cj-dance-15-04 (15_04 dance loop, frames 12625-13100 eye-check 12800, previews/b1073-dance-1504-12800.png, verified-fk-stick-render, chars human-player+human-npc)
- Loader check wh_batch2830_run0130_loader_check.mts (dance filter ["dance"]), bun rc=0. Log verbatim:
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
- playClip winner dance both slots: cmu-dance-lambada.

## DANCE eye-check (viewed directly, 640x640 RGBA all)
- previews/b2-dance-lambada-36.png 337824 B md5 8605a798974b15b0f1d8233aeb517660: I see a grey stick/bone figure on grey floor, one arm raised high, other arm out, legs in stepping dance pose. Consistent with manifest arms wide one raised stepping legs. PASS.
- previews/b3-quat-Dance_Loop.png 382405 B md5 f1500b40824357b35d2ae56fbfc26bb8: I see an orange/gold mannequin standing step, arms slightly out with white fists, head down. Consistent with manifest mid-frame standing step. PASS.
- previews/b3-quat2-Dance_Loop-0_25.png 389154 B md5 ea1992b79493d035eb6b57dfaad09aed (supporting): I see same mannequin stepping, arms swinging out. Consistent. PASS.
- previews/b3-quat2-Dance_Loop-0_75.png 389479 B md5 1019c8997737a573ecf24fa0a8632601 (supporting): I see same mannequin opposite step, arms out. Consistent. PASS.
- previews/b1073-dance-1504-12800.png 58265 B md5 07a02d3dcc2744c334f1f20431e937db: I see FK stick render chart front (x-y) and side (z-y) with blue bones/orange joints, title 15_04 dance window frame 12800. Consistent with verified-fk-stick-render. PASS.
- Primary 3/3 = 100% PASS, supporting 2/2 = 100% PASS.

## DANCE mapping
- human-player dance => cmu-dance-lambada; human-npc dance => cmu-dance-lambada. Alternates in family: quat-dance, cj-dance-15-04.

## Owed (with counts)
- Retarget to WH-Canonical-22 — 0% done (0/128 retargeted, 128/128 pending).
- pending_not_wired resolution — 0% done (0/3 wired: intro, attack-kick from 143_24, A_TPose).
- Creature retarget Dorowani/Gabu — 0% done (0/2 wired per retarget_pending_creatures).
- Pages deploy serving game — 0% done (0/1, HTTP 404).
- Upstream new candidates this batch — 0/62 changed = 0% new.

## Next batch
2831 GUARD.

## Guardrails
Local-staging-only verification. No GitHub push/PR/repo writes/commits/deletions/overwrites. Manifest/INVENTORY/loader read-only. No held confirmation items decided. Playable/deployable not claimed.
Self-verification (run0130): re-stat/md5/wc above; manifest/INVENTORY/loader md5s unchanged vs step 3; after-counts re-measured; append-only correction line, no rewrite.
