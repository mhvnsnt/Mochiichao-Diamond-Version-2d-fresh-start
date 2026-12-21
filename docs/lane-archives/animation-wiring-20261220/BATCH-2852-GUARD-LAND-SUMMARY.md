# BATCH-2852-GUARD-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2851 DANCE -> 2852 GUARD -> next 2853 WALK (settled rotation WALK/RUN/DANCE/GUARD resumes at WALK after GUARD, per 2848 GUARD -> 2849 WALK)
Run: 2026-12-05 03:10 CST autonomous-continue (worker run0280)
Date landed: 2026-12-05

## Gate probes (run0280, FULL-OK)
- a) hidden_files/worker-probe-2852-run0280-a.txt — 56 B, md5 3d13d4d56ad8bd5915a4299da9563d8f, create rc=0, append rc=0, tail "probe-2852-run0280-a append"
- b) lane worker-probe-2852-run0280-b.txt — 56 B, md5 64dd719073f75a779d3cc6cbe32803c3, create rc=0, append rc=0, tail "probe-2852-run0280-b append"
- c) /tmp/worker-probe-2852-run0280-c.txt — 56 B, md5 fac6490dffaa1023c01885eb71b04b8e, create rc=0, append rc=0, tail "probe-2852-run0280-c append"
- d) ~/worker-probe-2852-run0280-d.txt — 56 B, md5 23c3172089a090c448d800c3146103ea, create rc=0, append rc=0, tail "probe-2852-run0280-d append"
- bulk hidden_files/worker-bulk-2852-run0280.txt — 5500 B exact, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT).

## Duplicate guard
ls BATCH-2852* in lane home: no matches (absent). Proceeded.

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2852_run0280_worker.py — 2690 B, md5 2875a037d3ca438c2d2208cba18c9ae6, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled)
- Output: hidden_files/wh_batch2852_run0280_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2851_run0275_worker_upstream.json: IDENTICAL
- cmp vs wh_batch2850_run0270_worker_upstream.json: IDENTICAL
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2851-DANCE-LAND-SUMMARY.md — 6931 B, md5 67456fe6fc59674f8f2f7b14e37533a8, 78 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2852_run0280_worker_loader_check.mts — 2727 B, md5 0a022bb829241fd869ff89942b1d3909
- Log: hidden_files/wh_batch2852_run0280_worker_loader_check.log — 2954 B, md5 79b0236a4e079343885392ef5afcab60
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose)
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- GUARD first-resolved (both slots): cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh | preview previews/b2-guard-1317-3236.png | verified-direct-preview
- strict action=="guard" clips: 2 (parent-derived candidates RE-VERIFIED firsthand, exact match)
  - index 21 cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | preview previews/b2-guard-1317-3236.png | characters [human-player, human-npc]
  - index 56 quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | preview previews/b3-quat-Punch_Enter.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## GUARD eye-check (viewed firsthand with muse.read, 2/2 PASS)
- previews/b2-guard-1317-3236.png — 343278 B, md5 572dbcce1e9e95ced921fd38a9800822 — grey stick skeleton in a staggered boxing stance, both arms raised and bent in front of the face/chest in a guard hold. PASS (unambiguous guard pose; no corroboration needed).
- previews/b3-quat-Punch_Enter.png — 380967 B, md5 6300c69db666290eca34df1d2aceaf60 — orange mannequin, both fists up guarding the face, knees bent in a fighting stance (guard-enter). PASS (unambiguous; no corroboration needed).
Eye-check: 2/2 = 100.00% PASS.

## Counts
- Before land file: BATCH-*.md 2737, *-LAND-SUMMARY.md 305, total files 4301 (includes this run's lane probe b)
- After land file (expected): BATCH-*.md 2738, *-LAND-SUMMARY.md 306, total files 4302

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2853 WALK

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
