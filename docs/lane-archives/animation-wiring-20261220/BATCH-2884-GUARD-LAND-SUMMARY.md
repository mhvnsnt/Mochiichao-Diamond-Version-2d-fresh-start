# BATCH-2884 GUARD LAND SUMMARY — worker run run0457

Date: 2026-12-05 05:35 CST autonomous-continue run (worker series run0457)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2884-GUARD-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at probe time and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2883-DANCE-LAND-SUMMARY.md — 7,986 B, 81 lines, md5 dac44095bf1a7598614020ddb07e629b. Read firsthand; it records chain 2882 RUN -> 2883 DANCE -> next 2884 GUARD.
- Chain: 2883 DANCE -> 2884 GUARD -> next 2885 WALK.

## Gate probes (all rc=0)
- hidden_files/animw2884w0457a.txt — create + append rc=0 each, 46 B, 2 lines, md5 37a8ae1cf5520f9b778a0bc86872ab6e. Contents: "gate probe animw2884w0457a create" / "append line".
- lane home animw2884w0457b.txt — create + append rc=0 each, 46 B, 2 lines, md5 af4a16eb362459e2f983379d14aee0a5. Contents: "gate probe animw2884w0457b create" / "append line".
- hidden_files/animw2884w0457bulk.txt — 5,500 B bulk, md5 90ccf01d7a44584a408c529991f2e23e.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2884_run0457_worker.py — 2,961 B, 54 lines, md5 439dc932a7edee4960e5378f94ee8f04 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0457-batch2884). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as parent script fetch_upstream_2884_run0535_parent.py, read firsthand.
- Worker output: hidden_files/wh_batch2884_run0457_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2884_run0535_parent_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2884_run0457_worker.mts — 2,828 B, 54 lines, md5 9966cb4e9fa29a59d67f41b8d11f4691, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- GUARD first-resolved, both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict action guard count: 2.
  - index 21 — cmu-guard-13-17 — 13_17 (Boxing) TRIMMED guard hold — frames 3176-3296 TRIM (preview 3236) — previews/b2-guard-1317-3236.png — verified-direct-preview.
  - index 56 — quat-guard-enter — Punch_Enter — frames 0-20 — previews/b3-quat-Punch_Enter.png — verified-direct-preview.
- GUARD family count (action/id/clip_name contains guard, re-derived firsthand): 3.
  - index 21 — cmu-guard-13-17 — action guard — 13_17 (Boxing) TRIMMED guard hold — frames 3176-3296 TRIM (preview 3236) — previews/b2-guard-1317-3236.png — verified-direct-preview.
  - index 56 — quat-guard-enter — action guard — Punch_Enter — frames 0-20 — previews/b3-quat-Punch_Enter.png — verified-direct-preview.
  - index 99 — ual2-guard-sword — action guard-sword — Sword_Block — frames 0-29 — previews/b4-ual2-Sword_Block.png — verified-direct-preview.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## GUARD eye-check (muse.read, firsthand)
- previews/b2-guard-1317-3236.png — PASS. Grey stick skeleton boxing guard pose: both forearms raised up in front of head/torso in guard, elbows bent, legs in staggered stance with knees bent. Guard pose, not T-pose, not broken. 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822.
- previews/b3-quat-Punch_Enter.png — PASS. Orange mannequin boxing guard stance: both fists raised tight to face/chin, elbows tucked, legs staggered with knees bent. Guard pose, not T-pose, not broken. 380,967 B, md5 6300c69db666290eca34df1d2aceaf60.
- previews/b4-ual2-Sword_Block.png — PASS. Orange mannequin sword-block guard stance: body turned, knees bent, arms positioned in blocking/guard posture (sword not rendered in preview, stance reads as block/guard). Guard-family pose, not T-pose, not broken. 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- Eye-check: 3/3 PASS = 100% (2/2 strict-guard previews + 1/1 family-extra preview; family = 3 previews total).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via worker API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed vs parent baseline; nothing new to wire).
- GUARD strict: 2/2 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2884w0457a.txt (46 B).
- animw2884w0457b.txt in lane home (46 B).
- hidden_files/animw2884w0457bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2884_run0457_worker.py (2,961 B).
- hidden_files/wh_batch2884_run0457_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2884_run0457_worker.mts (2,828 B).
- BATCH-2884-GUARD-LAND-SUMMARY.md in lane home (this file).

Next: 2885 WALK.
