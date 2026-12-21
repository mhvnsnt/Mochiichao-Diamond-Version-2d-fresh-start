# BATCH-2849 WALK — LAND SUMMARY

Verdict: LANDED (local staging only)
Worker: run0265, 2026-12-05 03:00 CST autonomous-continue run
Chain: 2848 GUARD landed -> 2849 WALK (this batch) -> next 2850 RUN

## Duplicate guard
ls BATCH-2849* in lane home: no matches (absent). Proceeded.

## Gate probes (worker-distinct run0265)
- a hidden_files/worker-probe-2849-run0265-a.txt: rc_create=0 rc_append=0 size=56 md5=518e34135dd3753742536898e821cd1b tail=[probe-2849-run0265-a append]
- b lane home worker-probe-2849-run0265-b.txt: rc_create=0 rc_append=0 size=56 md5=d752b0fd6214369e00d7a8a3685af413 tail=[probe-2849-run0265-b append]
- c /tmp/worker-probe-2849-run0265-c.txt: rc_create=0 rc_append=0 size=56 md5=cb8db0bc8a198f79f26ae6a57c9e7f26 tail=[probe-2849-run0265-c append]
- d ~/worker-probe-2849-run0265-d.txt: rc_create=0 rc_append=0 size=56 md5=7ac62fbbc3000e4cc3f917c89d6291f6 tail=[probe-2849-run0265-d append]
- bulk hidden_files/worker-bulk-2849-run0265.txt: rc=0 size=5500 md5=aea4136523edd9484b1cd6bf5f95a022
Gate: PASS (4/4 probes + bulk).

## Fresh upstream (own script, run0265)
- Script: hidden_files/fetch_upstream_2849_run0265_worker.py size=2689 md5=84701f664844b12be13b7611d45fe256 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled)
- Output: hidden_files/wh_batch2849_run0265_worker_upstream.json size=9200 md5=624099ffcbf609e540dd7239aad7c87d
- Entries: 62 total. Per-dir: AshLane-prototype/public/motion/ual=5; cape-jones/3d-assets/animation/mocap-cmu=15; cape-jones/3d-assets/animation/mocap-sit=2; western-heart/anims/show/cape-jones=13; western-heart/assets/free-pull-1/cmu-mocap/fighting=16; western-heart/game/assets/anim/oss/community=11
- cmp vs hidden_files/wh_batch2849_run0300_parent_fresh_upstream.json: IDENTICAL
- cmp vs hidden_files/wh_batch2848_run0260_worker_upstream.json: IDENTICAL
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired.

## Previous batch
BATCH-2848-GUARD-LAND-SUMMARY.md size=9059 lines=88 md5=761fb87b40c23f0fc7f8455d5f9d44de

## Manifest / inventory / loader (read-only, not modified)
- wiring-manifest.json size=158555 md5=5fea771be977af36996052af5091355d
- retarget-manifest.json size=318263 md5=1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md size=64015 md5=a34f1491b0711723af27593d4d720659
- wiring-loader.ts size=10850 md5=e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2849_run0265_worker_loader_check.mts size=2672 md5=14c30f9bcf1eecab13b4d9cd7f607674
- Log: hidden_files/wh_batch2849_run0265_worker_loader_check.log size=2580 md5=de67af6b835282f27fe93f9765753685
- clips_total=128
- pending_not_wired count=3 actions=[intro, attack-kick (from 143_24), A_TPose]
- retarget shape: format=mochiichao-wiring-manifest/1, retarget_clips=125
- wiring retarget_status counts: pending=128 (128/128 = 100.00% pending)
- human-player: actions=88 resolved=88 (88/88 = 100.00%)
- human-npc: actions=88 resolved=88 (88/88 = 100.00%)
- WALK first-resolved human-player: id=quat-walk clip_name=Walk_Loop frames=0-32 verification=verified-direct-preview preview=previews/walk.png path=staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf
- WALK first-resolved human-npc: id=quat-walk clip_name=Walk_Loop frames=0-32 verification=verified-direct-preview preview=previews/walk.png path=staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf
- Strict action=="walk" clips (3):
  - index 1 id=quat-walk clip_name=Walk_Loop frames=0-32 verification=verified-direct-preview preview=previews/walk.png characters=[human-player, human-npc]
  - index 114 id=cj-walk-02-01 clip_name=02_01 (cape-jones motion) frames=1-344 verification=verified-direct-preview preview=previews/b5-walk-0201-173-side.png characters=[human-player, human-npc]
  - index 115 id=cj-walk-07-01 clip_name=07_01 (cape-jones motion) frames=1-317 verification=verified-direct-preview preview=previews/b5-walk-0701-159-side.png characters=[human-player, human-npc]
- Pending checks:
  - intro: playClip both slots null; pendingReason present len=1687
  - attack-kick: playClip both slots null; pendingReason absent (exact-match; not a pending entry as written)
  - A_TPose: playClip both slots null; pendingReason present len=143
  - "attack-kick (from 143_24)": playClip both slots null; pendingReason present len=1227

## WALK eye-check (viewed firsthand with muse.read)
- previews/walk.png size=378836 md5=2cadfb9aca0e68e8d3acdf7b2654cd9b — orange mannequin mid-stride, one leg planted forward and the other trailing with arms swinging. PASS (reads as walk).
- previews/b5-walk-0201-173-side.png size=319455 md5=c467137825e49f00278b72c3183fd784 — grey stick skeleton side view with legs split in a stride, one leg bent forward and one trailing. PASS (reads as walk).
- previews/b5-walk-0701-159-side.png size=325027 md5=1f582443b0547a2d1665bd8c46e70c28 — grey stick skeleton side view with legs split in a stride mid-step. PASS (reads as walk).
Eye-check: 3/3 = 100.00% PASS.

## Repo state (from step-3 script + curl)
- mhvnsnt/western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, PR #1889 workshop/studio system)
- mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432 workshop/studio system)
- fresh-start open PRs: 14 [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]
- gh-pages branch: HTTP 404 Not Found
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 bytes, title "Site not found · GitHub Pages"
Playable/deployable: NOT claimed (Pages does not serve the game).

## Counts
Before land file (after probes): total ls -1 = 4295; BATCH-*.md = 2734; *-LAND-SUMMARY.md = 302
After this land file (expected +1): total = 4296; BATCH-*.md = 2735; *-LAND-SUMMARY.md = 303

## Owed (counts + percentages)
- Retarget: 128/128 clips pending = 100.00% owed (0 retargeted)
- pending_not_wired: 3 entries owed (intro, attack-kick (from 143_24), A_TPose)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 actions resolved per slot = 100.00%; 0 owed
- Eye-check: 3/3 PASS = 100.00%; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 owed (incl. #428, #429)
- Next batch: 2850 RUN

## Guardrails applied
Local staging only (lane home + hidden_files). No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
