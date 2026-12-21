# BATCH 2820 WALK — LAND SUMMARY

- Verdict: **LANDED** (local-staging verification batch; 0 upstream changes, no wiring change needed)
- Batch / run / rotation / chain: batch 2820 WALK, worker series run0040, 2026-12-05 00:40 CST autonomous-continue run. Rotation WALK -> RUN -> DANCE -> GUARD; previous 2819 GUARD, this 2820 WALK, next 2821 RUN.
- Scope: local-staging-only. No push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json / INVENTORY.md / wiring-loader.ts READ-ONLY this run (0 changed upstream). CMU/open + Quaternius CC0 motion only.

## Duplicate guard (firsthand, before any land write)
- `ls BATCH-2820*` in lane home: No such file — CLEAR, no collision.
- BATCH counts BEFORE: BATCH-*.md = 2697, *-SUMMARY.md = 2693, *-LAND-SUMMARY.md = 273.

## Own gate probes (series run0040, create + append, all rc=0)
- hidden_files wh_batch2820_run0040_gate_probe_hidden.txt: 104 B, md5 9b33236b771d848e70c56fb6700a13ec, 2 lines verified.
- lane home wh_batch2820_run0040_gate_probe_lane.txt: 88 B, md5 57ef7a65f752bbd7f7739320c6201a5f, 2 lines verified.
- /tmp wh_batch2820_run0040_gate_probe_tmp.txt: 86 B, md5 a670762ba5857b39fce90ca3fa84f249, 2 lines verified.
- home ~/ wh_batch2820_run0040_gate_probe_home.txt: 88 B, md5 6e1a2d8698f90103b83281a0e2bb366d, 2 lines verified.
- hidden_files wh_batch2820_run0040_bulk.txt: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK all paths + bulk. Boot btime 1796448500 (/proc/stat). Disk: /home/hatch 150G 76% used 37G avail; /tmp tmpfs 512M 10% used 463M avail.

## Previous-batch verification (firsthand stat/md5)
- BATCH-2819-GUARD-LAND-SUMMARY.md: 6,446 B, 71 lines, md5 ce44328694479163c1b5147c47016d5a, mtime 2026-12-05 06:38:08 UTC.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- hidden_files wh_batch2819_run0035_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.

## Upstream re-verification (fresh fetch, run0040)
- Script: hidden_files/fetch_upstream_2820_run0040_land.py (adapted from fetch_upstream_2819_run0035_land.py; same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects). Grep-verified dest before run. rc=0.
- Dest: hidden_files/wh_batch2820_run0040_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart community 11. Total 62.
- cmp vs 2819 baseline: identical (cmp_rc=0). Changed: **0/62 = 0%**.
- Result: verification batch. NO manifest change. Manifest/INVENTORY/loader left read-only.

## Loader check (wh_batch2820_run0040_loader_check.mts / .log, rc=0)
- clips: 128.
- human-player: actions 88, resolve 88/88 = 100%.
- human-npc: actions 88, resolve 88/88 = 100%.
- WALK family actions: walk, crouch-walk, walk-formal, walk-carry, walk-zombie. WALK clips: 7 (walk x3, crouch-walk x1, walk-formal x1, walk-carry x1, walk-zombie x1).
- First-resolved walk mapping: quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png.
- crouch-walk: quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- walk-formal: quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry: ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie: ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- Additional walk clips: cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | previews/b5-walk-0201-173-side.png; cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | previews/b5-walk-0701-159-side.png.
- pending_not_wired: 3 — intro (reason present, resolves null), attack-kick (from 143_24) (reason present, resolves null), A_TPose (reason present, resolves null).
- retarget_status: pending=128 (128/128 pending).

## WALK eye-check (read tool, firsthand) — 7/7 = 100% PASS
- previews/walk.png (378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b): orange mannequin upright mid-stride walk, one foot planted, one trailing. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b): orange mannequin in deep crouch, leaning forward, crouch-walk pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8): orange mannequin upright formal walk stride. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768): orange mannequin mid-stride with both arms forward in carry pose (no carry prop rendered). PASS as pose.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (388,059 B, md5 977278482c69bf3f4994bac3624c2cf7): orange mannequin hunched, head down, shambling zombie walk stride. PASS.
- previews/b5-walk-0201-173-side.png (319,455 B, md5 c467137825e49f00278b72c3183fd784): stick-figure skeleton side view mid-stride, legs split fore/aft. PASS.
- previews/b5-walk-0701-159-side.png (325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28): stick-figure skeleton side view mid-stride, legs split fore/aft. PASS.

## Pages + PR state (firsthand)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/: HTTP 404, saved wh_batch2820_run0040_pages.html 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, "Site not found · GitHub Pages". Playable/deployable NOT claimed.
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Open PRs (fresh-start): 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## System state
- Boot btime 1796448500. Disk /home/hatch 150G 76% (37G free); /tmp 512M 10% (463M free). Time of checks: 2026-12-05 06:41-06:42 UTC.

## Guardrails kept
- No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is NEW with a 2820/run0040-distinct name. No held confirmation items decided. printf used with '%s\n' and text as argument throughout.

## Next batch
- Next: 2821 RUN (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)
- Wiring 62/62 = 100%; clips 128; actions 88/88 = 100% both slots.
- Retarget 0/128 = 0% (128 pending, owed).
- Pending_not_wired 3 held with reasons (intro, attack-kick, A_TPose) — 0 decided this run.
- Pages 404 (no deploy claimed); PR #428/#429 pending Mars.
- Self-verification (appended to this new file only): first-write 7,000 B, 75 lines, md5 3a6d2a7497d0e9e8ee36a51448745881. BATCH counts AFTER: BATCH-*.md = 2698, *-SUMMARY.md = 2694, *-LAND-SUMMARY.md = 274 (each +1 vs BEFORE). Manifest md5s unchanged: wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9.
