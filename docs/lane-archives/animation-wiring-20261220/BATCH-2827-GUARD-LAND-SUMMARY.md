# BATCH-2827 GUARD LAND SUMMARY — run0115, 2026-12-05 01:15 CST autonomous-continue

## Verdict
LANDED — GUARD family verification complete, local-staging-only. No repo writes. Playable/deployable NOT claimed.

## Batch / run / rotation
- Batch: 2827 GUARD. Worker series run0115. Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous: 2826 DANCE LANDED. This batch: 2827 GUARD. Next: 2828 WALK.
- Landing stands by ACTION (GUARD): 2 wired clips carry strict action guard; GUARD family including guard-sword = 3 clips (per 2823/2819 convention, re-derived from manifest this run).

## Scope
LOCAL-STAGING-ONLY verification. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is NEW with a 2827/run0115-distinct name. Manifest/INVENTORY/loader READ-ONLY (fresh upstream found no new candidate, so no manifest edit; if it had, manifest editing would stop). No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only.

## Duplicate guard (before any 2827 write)
- Lane home BATCH-2827*: none (ls: No such file or directory). PASS.
- hidden_files *batch2827*: none. PASS.
- hidden_files *run0115*: none before this run (worker files created after guard). PASS.
- Parent files listed separately (not worker duplicates): fetch_upstream_parent_20261205_0115.py 2625 B, wh_parent_20261205_0115_fresh_upstream.json 9200 B, ac-0115a.txt 54 B, ac-0115b.txt 54 B, ac-0115-bulk.txt 5500 B (all Dec 5 07:16 UTC).
- Lane-home counts before 2827 (my own measurement): BATCH-*.md 2707, *-SUMMARY.md 2703, *-LAND-SUMMARY.md 280, total files 4238.

## Gate probes (series run0115, NEW files, create + append, rc=0 throughout)
- hidden_files/parent-probe-run0115a.txt: 56 B, md5 0729809fb7c13613b0b9a65a11bf0121, contents "run0115 gate probe a create" + "run0115 gate probe a append". rc=0 create, rc=0 append.
- Lane home parent-probe-run0115b.txt: 56 B, md5 c21b17a197fa785a3b8e52d1117aa914, contents "run0115 gate probe b create" + "run0115 gate probe b append". rc=0, rc=0.
- /tmp/parent-probe-run0115c.txt: 56 B, md5 6bbc72f1221f3db28340b11b1e32fd24, contents "run0115 gate probe c create" + "run0115 gate probe c append". rc=0, rc=0.
- ~/parent-probe-run0115d.txt: 56 B, md5 905c01e8f195a330def4bf651979c904, contents "run0115 gate probe d create" + "run0115 gate probe d append". rc=0, rc=0.
- Bulk hidden_files/parent-bulk-run0115.txt: 5500 B, md5 4d7369bf5176fd1ae39bb78d2f56c7e7. rc=0.
- Boot btime (/proc/stat): 1796448500. Uptime at run start: 1:48, load 1.91/2.18/2.36. Disk: /home/hatch 150G, 112G used, 37G avail, 76% (df -h); /tmp tmpfs 512M, 76M used, 437M avail, 15%. Home writes healthy at probe time.

## Previous-batch verification (stat/md5sum/wc, compared to parent claims)
- BATCH-2826-DANCE-LAND-SUMMARY.md: 11406 B, 90 lines, md5 bb3c199c70f71988faeffba1399928de. Parent claimed 11406 B, 90 lines, md5 bb3c199c. MATCH.
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d. Parent claimed 5fea771b. MATCH.
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659. Parent claimed a34f1491. MATCH.
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Parent claimed e0f9940c. MATCH.
- Baseline hidden_files/wh_batch2826_run0110_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. Parent claimed md5 624099ff. MATCH.
- Parent fresh fetch wh_parent_20261205_0115_fresh_upstream.json: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d, cmp vs 2826 baseline identical. MATCH (re-verified firsthand).

## Upstream re-verification (fresh fetch, run0115)
- Adapted fetch_upstream_2826_run0110_land.py -> NEW hidden_files/fetch_upstream_2827_run0115_land.py (batch label + dest changed to wh_batch2827_run0115_fresh_upstream.json; dest verified by grep before running: line 43). Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects.
- Run rc=0. Dest hidden_files/wh_batch2827_run0115_fresh_upstream.json: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d (identical to 2826 baseline).
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries across 6 dirs.
- cmp vs 2826 baseline: rc=0 (byte-identical). Changed 0/62 = 0%. No new candidate file; manifest editing stays stopped (no edit made).
- Main heads: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, "Merge pull request #1889"); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, "Merge pull request #432").
- Open PRs (fresh-start): 14 total, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> NEW hidden_files/wh_batch2827_run0115_pages.html. HTTP 404, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, rc=0. Title "Site not found - GitHub Pages". Pages still 404. Playable/deployable NOT claimed.

## Manifest + loader (read-only)
- Clips: 128. Distinct actions: 88. Verification mix (manifest counts): verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: pending=128 (all clips).
- GUARD family derived firsthand from manifest this run: strict action guard = 2 clips: cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png); quat-guard-enter (Punch_Enter, frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png). GUARD family including guard-sword = 3 clips: + ual2-guard-sword (Sword_Block, frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png). Matches parent derivation exactly.
- Supporting previews named in those 3 clips' manifest notes: 0 (regex for previews/ paths in notes returned empty for all 3; checked firsthand).
- Staged/preview presence: all 3 GUARD primary previews present on disk (sizes below); staged paths are manifest strings (staging/...), not re-verified as local files in this batch beyond preview existence.
- pending_not_wired 3, reasons present in manifest: (1) intro — no intro-distinct segment in 13_17 or any pulled set (full-frame proof in batch 8; no bow/walk-in/taunt anywhere; no segment invented). (2) attack-kick (from 143_24) — 143_24 is a knee raise, not a kick; full-frame proof shows no clean kick apex; do not re-sample. (3) A_TPose — bind pose, not a clip; never wired as an action.
- Loader check NEW hidden_files/wh_batch2827_run0115_loader_check.mts (GUARD family filter actions ["guard", "guard-sword"], exhaustive clip lines for both, pending intro/attack-kick/A_TPose, retarget counts, absolute paths), run with /opt/hatch-image/bin/bun run, rc=0, log hidden_files/wh_batch2827_run0115_loader_check.log (1269 B, md5 1d2af0cce0274617f67d9d9fc3e71434; script md5 0dabc5a411abb98cd3eed4f76729be0f). Log verbatim:
```
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
human-player guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
human-npc guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
human-npc guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
clip guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
clip guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png
clip guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128
```

## GUARD eye-check (every preview viewed directly with muse.read; 3 images)
Primary clips: 3. Supporting frames: 0 (none named in manifest notes). Result: 3/3 primary clips = 100% PASS; supporting 0/0 (none owed).

1. previews/b2-guard-1317-3236.png — 343278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640 PNG. I see a grey stick figure on a grey floor against a dark background, legs in a staggered planted stance, torso upright, both arms raised and bent in front of the upper body at face/chest height with hands up. Consistent with cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM, preview frame 3236, verified-direct-preview, notes "preview frame 3236 shows feet planted, fists up in front of face/chest, torso upright"). PASS.
2. previews/b3-quat-Punch_Enter.png — 380967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640 PNG. I see an orange mannequin in a stepping stance with knees bent, both fists (white gloves) raised up in front of the face, weight shifting forward. Consistent with quat-guard-enter (Punch_Enter, frames 0-20, verified-direct-preview, notes "Entry into a fighting guard: fists raised at face, stepping forward"). PASS.
3. previews/b4-ual2-Sword_Block.png — 390012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 PNG. I see an orange mannequin with knees bent in a staggered stance, one arm forward-down (white glove at waist height), the other arm back and out to the side, no sword prop visible. Consistent with ual2-guard-sword (Sword_Block, frames 0-29, verified-direct-preview, notes "Sword block stance: knees bent, one arm forward-down, other arm back. Sword prop absent; guard arm pose only"). PASS.

## GUARD mapping
- playClip winner for action guard: human-player -> cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM); human-npc -> cmu-guard-13-17 (same). First-resolved guard per 2823 convention, re-verified via loader this run.
- playClip winner for action guard-sword: human-player -> ual2-guard-sword (Sword_Block, frames 0-29); human-npc -> ual2-guard-sword (same). Sole guard-sword clip.
- Wired guard clip that does not win: quat-guard-enter (Punch_Enter, frames 0-20, verified-direct-preview) — a guard ENTRY, not the held guard (held guard is the 13_17 trim, per its manifest notes).

## System state
- Boot btime 1796448500, uptime 1:48 at run start (2026-12-05 07:17 UTC), load 1.91/2.18/2.36. Disk /home/hatch 150G total, 112G used, 37G avail, 76%. Home writes healthy (all probes rc=0).

## Guardrails held
PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched. No held items decided. No proprietary files shipped. Printf lesson honoured (printf with text as argument).

## Next batch
2828 WALK (rotation WALK -> RUN -> DANCE -> GUARD). Owed with counts: this batch GUARD 3/3 primary clips eye-checked = 100% PASS (supporting 0/0, none owed); upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending_not_wired 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Owed next: 2828 WALK land (1 batch), then rotation continues. Pages still 404 (1/1 check this run = not deployable; playable/deployable NOT claimed).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 11814 B, 93 lines, md5 2f6423eba30aedf47bf354c3570d623a; after-counts BATCH-*.md 2709 (was 2707; +1 this file, +1 parallel BATCH-ANIMW-0014-GUARD-SUMMARY.md 5134 B at 07:18 UTC, not mine), *-SUMMARY.md 2705 (was 2703, same +2), *-LAND-SUMMARY.md 281 (was 280, +1 this file only); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
