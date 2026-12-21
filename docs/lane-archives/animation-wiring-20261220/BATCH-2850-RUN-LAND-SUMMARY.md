# BATCH-2850-RUN-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2849 WALK -> 2850 RUN -> next 2851 DANCE
Run: 2026-12-05 03:05 CST autonomous-continue (worker series run0270)
Date landed: 2026-12-05

## Gate probes (run0270, FULL-OK)
- a) hidden_files/worker-probe-2850-run0270-a.txt — 51 B, md5 f83ea6c8bd70517dcbbabff76d5df315, create rc=0, append rc=0, tail verified
- b) lane worker-probe-2850-run0270-b.txt — 51 B, md5 f83ea6c8bd70517dcbbabff76d5df315, create rc=0, append rc=0, tail verified
- c) /tmp/worker-probe-2850-run0270-c.txt — 51 B, md5 f83ea6c8bd70517dcbbabff76d5df315, create rc=0, append rc=0, tail verified
- d) ~/worker-probe-2850-run0270-d.txt — 51 B, md5 f83ea6c8bd70517dcbbabff76d5df315, create rc=0, append rc=0, tail verified
- bulk hidden_files/worker-bulk-2850-run0270.txt — 5500 B exact, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0

## Duplicate guard
ls BATCH-2850* — none found, clear to land.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2850_run0270_worker.py — 2708 B, md5 d6d4425c665b0ebeb2ec786b6616bd24, rc=0
- Output: hidden_files/wh_batch2850_run0270_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs parent wh_batch2850_run0305_parent_fresh_upstream.json (9200 B, md5 624099ffcbf609e540dd7239aad7c87d): IDENTICAL, changed 0
- cmp vs wh_batch2849_run0265_worker_upstream.json (9200 B, md5 624099ffcbf609e540dd7239aad7c87d): IDENTICAL, changed 0

## Repo state (from same script)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566

## Previous batch
- BATCH-2849-WALK-LAND-SUMMARY.md — 6761 B, md5 8fbcbded0ac376515234fcac6184570b, 85 lines

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2850_run0270_worker_loader_check.mts — 2285 B, md5 79bd473c8d5457fd9bf2d158ef29f7e5
- Log: hidden_files/wh_batch2850_run0270_worker_loader_check.log — 6888 B, md5 7119393946d8b9008af68db37fe7dc80
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose)
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- RUN first-resolved (both slots): quat-run | Sprint_Loop | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview=previews/run.png | verified-direct-preview
- strict action=="run" clips: 2
  - quat-run | Sprint_Loop | frames 0-16 | preview previews/run.png
  - cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | preview previews/b5-run-0203-88-side.png
- pending checks: intro -> reason present, playClip null; attack-kick -> pending null, playClip null; A_TPose -> reason present, playClip null; attack-kick (from 143_24) -> reason present, playClip null

## RUN eye-check (viewed firsthand, 2/2 PASS)
- previews/run.png — 375270 B, md5 448f38ba530accb837cbf80d920beece — golden mannequin mid-sprint, forward lean, arms pumped, front leg driving down, rear leg extended behind. PASS.
- previews/b5-run-0203-88-side.png — 332679 B, md5 f181f997392b69949674b4c00ca00eec — stick skeleton side view mid-run stride, legs split fore/aft, arms bent in running carriage. PASS.

## Counts
- Before land file: BATCH-*.md 2735, *-LAND-SUMMARY.md 303, total files 4296
- After land file (expected): BATCH-*.md 2736, *-LAND-SUMMARY.md 304, total files 4297

## Owed
- Actions wired: 88/88 = 100% resolved per slot (human-player, human-npc)
- Retarget: 0/128 = 0% retargeted (all pending) — owed in full
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0% wired, by design (no clean source / bind pose)
- Next in chain: 2851 DANCE

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
