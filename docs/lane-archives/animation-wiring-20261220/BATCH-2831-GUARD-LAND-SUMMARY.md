# BATCH-2831-GUARD-LAND-SUMMARY — 2026-12-05 01:35 CST (run0135)

## Verdict
LANDED — local-staging-only verification complete. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Playable/deployable NOT claimed.

## Batch / run / rotation
- Batch: 2831 GUARD. Run series: run0135 (autonomous-continue 01:35 CST).
- Rotation WALK -> RUN -> DANCE -> GUARD. Previous: 2830 DANCE LANDED. Next after: 2832 WALK.
- Landing stands by ACTION (GUARD): strict action guard = 2 clips; GUARD family including guard-sword = 3 clips (re-derived firsthand from manifest this run).

## Scope
LOCAL-STAGING-ONLY verification. Manifest/INVENTORY/loader READ-ONLY. Every file written is NEW with a 2831/run0135-distinct name. No held confirmation items decided.

## Duplicate guard (before any 2831 write)
- Lane home BATCH-2831*: ABSENT.
- hidden_files *batch2831*: ABSENT.
- hidden_files *run0135*: ABSENT.
- Lane home parent-probe-run0135*: ABSENT.
- Parent files present, listed separately: ac-0135a.txt (42 B), ac-0135b.txt (42 B), ac-0135-bulk.txt (5500 B), fetch_upstream_parent_20261205_0135.py (2625 B), wh_parent_20261205_0135_fresh_upstream.json (9200 B), autonomous-20261205-0135-log.md (5696 B).
- Lane-home counts BEFORE: BATCH-*.md 2713; *-SUMMARY.md 2709; *-LAND-SUMMARY.md 284; total files 4249.

## Gate probes (series run0135, create + append, rc=0, contents verified)
- hidden_files/parent-probe-run0135a.txt: 69 B, md5 efdef3b7db6878ca59ec5c1f6572e990. FULL-OK.
- lane home parent-probe-run0135b.txt: 69 B, md5 7a1c06030330d3c3953d57785a0a5e56. FULL-OK.
- /tmp/parent-probe-run0135c.txt: 69 B, md5 a61af6d94cc143803438fbf43f289a3c. FULL-OK.
- ~/parent-probe-run0135d.txt: 69 B, md5 d1cf389464b3fd9a57b8a2d0004724d3. FULL-OK.
- Bulk hidden_files/parent-bulk-run0135.txt: 5500 B, md5 aea4136523edd9484b1cd6bf5f95a022. FULL-OK.
- btime (/proc/stat): 1796448500.
- Disk: /home/hatch 150G total, 112G used, 37G avail, 76% used; /tmp 512M total, 84M used, 429M avail, 17% used.

## Previous-batch verification (stat/md5sum/wc, firsthand)
- BATCH-2830-DANCE-LAND-SUMMARY.md: 8067 B, 83 lines, md5 4fd57b840bb6767dd41abbdf420fa1d2 — MATCH parent claim (8067 B, 4fd57b84).
- wiring-manifest.json: 158555 B, md5 5fea771be977af36996052af5091355d — MATCH parent claim.
- INVENTORY.md: 64015 B, md5 a34f1491b0711723af27593d4d720659 — MATCH parent claim.
- wiring-loader.ts: 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH parent claim.
- Baseline hidden_files/wh_batch2830_run0130_fresh_upstream.json: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH parent claim.
- Parent fresh fetch wh_parent_20261205_0135_fresh_upstream.json: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH parent claim; cmp vs 2830 baseline: IDENTICAL.

## Upstream re-verification (fresh fetch)
- Adapted hidden_files/fetch_upstream_2830_run0130_land.py -> NEW hidden_files/fetch_upstream_2831_run0135_land.py; dest grepped before running: wh_batch2831_run0135_fresh_upstream.json.
- Same 6 dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects).
- Run rc=0. Output: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (62 entries total): mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11.
- cmp vs 2830 baseline: IDENTICAL. Changed 0/62 = 0%.
- Main heads printed by script: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z).
- Open PRs printed by script: 14 numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 + PR #429 still pending Mars.

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> NEW hidden_files/wh_batch2831_run0135_pages.html.
- HTTP status: 404. Bytes: 9115. md5 1eb970ce5a18bec7165f016df8238566. Title: Site not found - GitHub Pages.
- Playable NOT claimed.

## Manifest + loader (read-only, firsthand)
- Manifest: 128 clips, 88 distinct actions. Verification mix: verified-direct-preview 111, partial-direct-preview 5, verified-joint-render 10, verified-fk-stick-render 2.
- Retarget: pending 128/128 = 100% pending.
- GUARD family derived firsthand (matches parent derivation, re-derived, not adopted):
  - cmu-guard-13-17 (action guard): 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png, characters [human-player, human-npc].
  - quat-guard-enter (action guard): Punch_Enter, frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png, characters [human-player, human-npc].
  - ual2-guard-sword (action guard-sword): Sword_Block, frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png, characters [human-player, human-npc].
- Supporting previews in notes (regex previews/): none beyond each clip's own primary preview (3 refs total, one per clip).
- All 3 primary previews exist on disk: b2-guard-1317-3236.png 343278 B md5 572dbcce1e9e95ced921fd38a9800822; b3-quat-Punch_Enter.png 380967 B md5 6300c69db666290eca34df1d2aceaf60; b4-ual2-Sword_Block.png 390012 B md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- pending_not_wired: 3 confirmed with reasons present — intro, attack-kick (from 143_24), A_TPose.
- Loader check NEW hidden_files/wh_batch2831_run0135_loader_check.mts (1868 B, md5 5b23920279d49dbf026ff019dc71b64c), run with /opt/hatch-image/bin/bun run, rc=0, log NEW hidden_files/wh_batch2831_run0135_loader_check.log (1269 B, md5 1d2af0cce0274617f67d9d9fc3e71434). Log verbatim:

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

## Eye-check (3 GUARD primary previews viewed with muse.read)
- previews/b2-guard-1317-3236.png (cmu-guard-13-17): PASS — stick figure, both fists raised in front of face, feet planted in staggered stance, torso upright (boxing guard hold). md5 572dbcce1e9e95ced921fd38a9800822.
- previews/b3-quat-Punch_Enter.png (quat-guard-enter): PASS — orange mannequin, fists up at face, stepping forward, upright (guard entry). md5 6300c69db666290eca34df1d2aceaf60.
- previews/b4-ual2-Sword_Block.png (ual2-guard-sword): PASS — orange mannequin, knees bent, one arm forward-down, other arm back (sword block stance, no prop). md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- Eye-check result: 3/3 = 100% PASS.

## Owed
- Retarget: 0/128 done = 0% (pending 128/128).
- pending_not_wired: 3 (intro, attack-kick (from 143_24), A_TPose) — reasons present, unchanged.
- Pages: still 404 (Site not found).
- PR #428 + PR #429 still pending Mars.
- Playable/deployable NOT claimed.

## Next batch
2832 WALK (rotation WALK -> RUN -> DANCE -> GUARD).

## Guardrails
Local-staging-only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No held confirmation items decided.

## New files written this run
- hidden_files/parent-probe-run0135a.txt (69 B)
- lane home parent-probe-run0135b.txt (69 B)
- /tmp/parent-probe-run0135c.txt (69 B)
- ~/parent-probe-run0135d.txt (69 B)
- hidden_files/parent-bulk-run0135.txt (5500 B)
- hidden_files/fetch_upstream_2831_run0135_land.py
- hidden_files/wh_batch2831_run0135_fresh_upstream.json (9200 B)
- hidden_files/wh_batch2831_run0135_pages.html (9115 B)
- hidden_files/wh_batch2831_run0135_loader_check.mts (1868 B)
- hidden_files/wh_batch2831_run0135_loader_check.log (1269 B)
- BATCH-2831-GUARD-LAND-SUMMARY.md (this file)

## Counts after
- Lane-home counts AFTER (this summary + probe b): BATCH-*.md 2714; *-SUMMARY.md 2710; *-LAND-SUMMARY.md 285; total files 4251.
