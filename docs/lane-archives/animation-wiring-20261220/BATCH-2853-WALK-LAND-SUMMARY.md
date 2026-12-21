# BATCH-2853-WALK-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2852 GUARD -> 2853 WALK -> next 2854 RUN (settled rotation WALK/RUN/DANCE/GUARD resumes at RUN after WALK)
Run: 2026-12-05 03:15 CST autonomous-continue (worker run0285)
Date landed: 2026-12-05

## Gate probes (run0285, FULL-OK)
- a) hidden_files/worker-probe-2853-run0285-a.txt — 46 B, md5 1d1c4c9ca7e91b31d61db87b79f60bb3, create rc=0, append rc=0, tail "probe a append run0285"
- b) lane worker-probe-2853-run0285-b.txt — 46 B, md5 66c25b08311be1a399df0b7ef1c43e28, create rc=0, append rc=0, tail "probe b append run0285"
- c) /tmp/worker-probe-2853-run0285-c.txt — 46 B, md5 3716a58a4506a34f97c26fb46fbcd47c, create rc=0, append rc=0, tail "probe c append run0285"
- d) ~/worker-probe-2853-run0285-d.txt — 46 B, md5 5ae7a40fefe971b4c8c96292f1b7ef44, create rc=0, append rc=0, tail "probe d append run0285"
- bulk hidden_files/worker-bulk-2853-run0285.txt — 5500 B exact, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT).

## Duplicate guard
ls BATCH-2853* in lane home: no matches (absent). Proceeded.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2853_run0285_worker.py — 2689 B, md5 9e8d164d41558aa0eb94b2a72be6a087, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled)
- Output: hidden_files/wh_batch2853_run0285_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2853_run0315_parent_fresh_upstream.json: IDENTICAL
- cmp vs wh_batch2852_run0280_worker_upstream.json: IDENTICAL
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2852-GUARD-LAND-SUMMARY.md — 6723 B, md5 d5c53820f0a3c16ff5edc2fcacadd44a, 77 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2853_run0285_worker_loader_check.mts — 1956 B, md5 fffc4fe32af08a8dac1c9ff23f4dd74e
- Log: hidden_files/wh_batch2853_run0285_worker_loader_check.log — 1791 B, md5 87b172de1e5be844acd2574e7157390c
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose)
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- WALK first-resolved (both slots): quat-walk | Walk_Loop | frames 0-32 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/walk.png | verified-direct-preview
- strict action=="walk" clips: 3 (parent-derived candidates RE-VERIFIED firsthand, exact match)
  - index 1 quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | preview previews/walk.png | characters [human-player, human-npc]
  - index 114 cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | preview previews/b5-walk-0201-173-side.png | characters [human-player, human-npc]
  - index 115 cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | preview previews/b5-walk-0701-159-side.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## WALK eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/walk.png — 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — orange mannequin mid-stride, one leg forward planted, other trailing with toe-off, arms swinging low. PASS (unambiguous walk pose).
- previews/b5-walk-0201-173-side.png — 319455 B, md5 c467137825e49f00278b72c3183fd784 — grey stick skeleton side view mid-stride, legs split front/back in a walk step. PASS (unambiguous walk pose).
- previews/b5-walk-0701-159-side.png — 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — grey stick skeleton side view mid-stride, legs split front/back in a walk step. PASS (unambiguous walk pose).
Eye-check: 3/3 = 100.00% PASS.

## Counts
- Before land file: BATCH-*.md 2738, *-LAND-SUMMARY.md 306, total files 4303 (includes this run's lane probe b)
- After land file (expected): BATCH-*.md 2739, *-LAND-SUMMARY.md 307, total files 4304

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
- Next in chain: 2854 RUN

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
