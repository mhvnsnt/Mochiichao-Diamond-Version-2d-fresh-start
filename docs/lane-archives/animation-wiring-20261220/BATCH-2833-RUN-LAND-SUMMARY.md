# BATCH-2833 RUN — LAND SUMMARY (run0145, 2026-12-05 01:45 CST autonomous-continue)

Verdict: LANDED. Local-staging-only verification. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only. Playable/deployable NOT claimed (Pages 404 this run).

Rotation: 2832 WALK -> 2833 RUN -> next 2834 DANCE. Landing stands by ACTION RUN. Previous batch 2832 WALK landed. This batch: 2833 RUN. Next: 2834 DANCE.

## Duplicate guard (before any 2833 write, firsthand)
- Lane home `BATCH-2833*`: none (ls: No such file or directory).
- hidden_files `*batch2833*`: none. `*run0145*`: none before my writes.
- Lane-home counts before (my own measure): BATCH-*.md 2715, *-SUMMARY.md 2711, *-LAND-SUMMARY.md 286, total files 4275 (find maxdepth 1 type f).

## Gate probes (my own series run0145, NEW files, create + append, printf with text as argument)
- hidden_files/parent-probe-run0145a.txt: create rc=0, append rc=0, 65 B, md5 02f6e99711ef6f610e38d5da9f698a05, contents "run0145 gate probe A 2833 RUN create" / "run0145 gate probe A append". FULL-OK.
- lane home parent-probe-run0145b.txt: create rc=0, append rc=0, 65 B, md5 61909e40ace7769ca27c672e7382ec1f, contents "run0145 gate probe B 2833 RUN create" / "run0145 gate probe B append". FULL-OK.
- /tmp/parent-probe-run0145c.txt: create rc=0, append rc=0, 65 B, md5 0f3f26b354c1c4e7eef8120df489dc77, contents "run0145 gate probe C 2833 RUN create" / "run0145 gate probe C append". FULL-OK.
- ~/parent-probe-run0145d.txt: create rc=0, append rc=0, 65 B, md5 7dc96e50cd9cf20fc0c1f0742fcb238b, contents "run0145 gate probe D 2833 RUN create" / "run0145 gate probe D append". FULL-OK.
- hidden_files/parent-bulk-run0145.txt: 5500 B exactly, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0. FULL-OK.
- Boot btime 1796456537 (/proc/stat), uptime 4 min at probe time (07:47 UTC), load 3.47/2.67/1.20. Disk: /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M total, 1.4M used, 511M avail, 1%. Home writes healthy (all probes rc=0).

## Previous-batch verification (stat/md5sum/wc firsthand vs expected)
- BATCH-2832-WALK-LAND-SUMMARY.md: 13170 B, 137 lines, md5 8ed2864d3dfd384cf1b552deabb52e50 — MATCH (expected 13170 B / 137 lines / 8ed2864d).
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d — MATCH (expected 158555 B / 5fea771b).
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — MATCH (expected 64015 B / a34f1491).
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH (expected 10850 B / e0f9940c).
- hidden_files/wh_batch2832_run0140_fresh_upstream.json (baseline): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH (expected 624099ff).
- hidden_files/wh_parent_20261205_0145_fresh_upstream.json (parent fresh fetch): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH (expected 624099ff), identical to baseline.
- 6/6 expected claims MATCH from my own measurements.

## Upstream re-verification (fresh fetch, run0145)
- Adapted hidden_files/fetch_upstream_2832_run0140_land.py to NEW hidden_files/fetch_upstream_2833_run0145_land.py (batch label 2833/run0145 + dest wh_batch2833_run0145_fresh_upstream.json; dest verified by grep before running: line 43 dest = ".../wh_batch2833_run0145_fresh_upstream.json"; no 2832 dest remains). Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects. Fetch script 2629 B, md5 aca1347c7d1dd4f7b51a819cb98aaaac.
- Run rc=0. Dest hidden_files/wh_batch2833_run0145_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries.
- cmp vs 2832 baseline: identical (also identical vs parent 0145 fetch). Changed 0/62 = 0% (per-dir changed 0 in all 6 dirs, by name+sha+size). No new candidate — manifest editing NOT attempted (per scope, read-only stands).
- Main heads (fresh, this run): western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, "Merge pull request #1889 ..."); fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, "Merge pull request #432 ...").
- Open PRs fresh-start: 14 — numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 + PR #429 still pending Mars.

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to NEW hidden_files/wh_batch2833_run0145_pages.html: HTTP 404, curl rc=0, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Does NOT serve the game. Playable/deployable NOT claimed.

## Manifest + loader (read-only, derived firsthand)
- Clips total 128, distinct actions 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: pending 128/128 = 100% pending, 0/128 = 0% done (retarget_status pending for all 128; unchanged, by design).
- pending_not_wired 3, reasons present for all 3 (3/3 = 100%): intro; attack-kick (from 143_24); A_TPose.
- RUN family derived firsthand from wiring-manifest.json:
  - Strict action run = 2 clips: quat-run Sprint_Loop frames 0-16 previews/run.png (manifest index 2); cj-run-02-03 02_03 (cape-jones motion) frames 1-174 previews/b5-run-0203-88-side.png (manifest index 116).
  - Both are verified-direct-preview, characters [human-player, human-npc].
  - Supporting previews named in those clips' manifest notes (regex for previews/ paths in notes): none in either clip (0 supporting owed).
  - Action jog (quat-jog Jog_Fwd_Loop frames 0-22) is a separate action, NOT in RUN family — confirmed, excluded.
- Loader check: NEW hidden_files/wh_batch2833_run0145_loader_check.mts (RUN filter actions ["run"], exhaustive clip lines for run, pending intro/attack-kick (from 143_24)/A_TPose, retarget counts, absolute paths), run with /opt/hatch-image/bin/bun run, rc=0, log hidden_files/wh_batch2833_run0145_loader_check.log (674 B, md5 f14a0ce05318f1e1a591dcd6a1de840a; .mts 1812 B, md5 50a00e73bb2269bf2a718a9a443d9cdc). Log verbatim:

```
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
human-npc run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
clip run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
clip run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128
```

- Loader resolve: human-player 88/88 = 100%, human-npc 88/88 = 100%.

## RUN eye-check (both RUN primary previews viewed directly; supporting frames in notes: none)
1. previews/run.png — 375270 B, md5 448f38ba530accb837cbf80d920beece, 640x640 PNG RGBA. I see an orange/gold mannequin in a forward-leaning sprint stride on a grey floor, arms pumped up in front, one leg planted forward and the other trailing bent behind. Consistent with quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, notes "Forward-leaning sprint stride. Jog_Fwd_Loop not wired (not previewed)."). PASS.
2. previews/b5-run-0203-88-side.png — 332679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640 PNG RGBA. I see a grey stick skeleton in side view in a long running stride, legs split wide front/back, arms bent in a running swing. Consistent with cj-run-02-03 (02_03 (cape-jones motion), frames 1-174, preview frame 88 side, verified-direct-preview, notes "Run stride at Blender frame 88 (side): longer stride + faster cadence than the walk takes (FK mean speed 0.44 vs ~0.2 for walks). INDEX.json run <- 02_03.bvh."). PASS.
- Eye-check result: 2/2 PASS = 100% (supporting 0/0, none owed).

## RUN mapping (from loader log this run)
- playClip winner action run: human-player -> quat-run (Sprint_Loop, frames 0-16, previews/run.png); human-npc -> quat-run (same).
- Wired run clip that does not win: cj-run-02-03 (02_03 (cape-jones motion), frames 1-174). Reason verified in wiring-loader.ts (playClip, lines 194-229): playClip filters by character+action, ranks by verification (verified-direct-preview = rank 0 for both run clips), sorts ascending by rank (stable sort preserves manifest order), returns matches[0]. quat-run is manifest index 2, cj-run-02-03 is index 116 — first-resolved at equal rank wins. cj-run-02-03 remains wired and eye-checked PASS this run.

## System state
- Boot btime 1796456537, uptime 5 min at loader-check time (2026-12-05 07:47 UTC / 01:47 CST), load 3.80/2.88/1.33. Disk /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M, 3.1M used, 509M avail, 1%. Home writes healthy (all probes rc=0).

## Guardrails held
PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched. No held items decided. No proprietary files shipped. Printf lesson honoured (printf with text as argument, no percent sign in format string).

## Next batch
2834 DANCE (rotation WALK -> RUN -> DANCE -> GUARD). Owed with counts: this batch RUN 2/2 primary clips eye-checked = 100% PASS (supporting 0/0, none owed); upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending_not_wired 3/3 reasons present = 100% (3 entries still unwired by design); retarget pending 128/128 = 100% pending, 0/128 = 0% done (unchanged, by design). Owed next: 2834 DANCE land (1 batch), then rotation continues. Pages still 404 (1/1 check this run = not deployable; playable/deployable NOT claimed). PR #428 + PR #429 still pending Mars (2 PRs).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 10280 B, 84 lines, md5 0e6ec3893f5d28ea0616a976d3108901; after-counts BATCH-*.md 2716 (was 2715, +1 this file), *-SUMMARY.md 2712 (was 2711, +1 this file), *-LAND-SUMMARY.md 287 (was 286, +1 this file), total files 4278 (was 4275; +1 parent-probe-run0145b.txt, +1 this file, +1 concurrent file not written by me); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
