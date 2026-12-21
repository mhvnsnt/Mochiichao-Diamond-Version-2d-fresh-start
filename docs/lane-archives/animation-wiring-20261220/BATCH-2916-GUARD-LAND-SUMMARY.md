# BATCH-2916 GUARD LAND SUMMARY — animation-wiring run run0740w

Date: 2026-12-05 07:40 CST autonomous-continue run (job mochiichao-autonomous-continue, tag run0740w)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2916-GUARD-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2915-DANCE-LAND-SUMMARY.md — 8,777 B, 85 lines, md5 04c4bb9826ab4f76620139b8a41d899d.
- Parent baseline re-verified firsthand: wh_batch2916_guard0740parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Chain: 2915 DANCE -> 2916 GUARD -> next 2917 WALK.

## Gate probes (all rc=0)
- hidden_files/probe_run0740w_hf_2916.txt — create rc=0 + append rc=0, 42 B, md5 43844b7036e1be1d5abd6920ed4a419f. Contents verified with cat: two lines.
- lane home probe_run0740w_lane_2916.txt — create rc=0 + append rc=0, 44 B, md5 87f6b4ccf060f85310865504a57ce2cf. Contents verified with cat: two lines.
- hidden_files/bulk_run0740w_2916.txt — exactly 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796471031.
- Connector check firsthand: github_api.py me returned mhvnsnt id 197314870.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2916_run0740w.py — 3,268 B, 67 lines, md5 9af7626727ff3900628c5f243e4caab7 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2916_guard_run0740w_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2916_guard0740parent_upstream.json (cmp_identical, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand). Pages API /pages: HTTP 404 Not Found (firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, firsthand)
- Script: hidden_files/check_loader_2916_run0740w.mts — 2,398 B, 25 lines, md5 01ca4c5176a5814ed9733101881c8133 (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun 1.4.4, run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- GUARD first-resolved both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard count: 2 — index 21 cmu-guard-13-17 (above), index 56 quat-guard-enter clip_name Punch_Enter frames 0-20 preview previews/b3-quat-Punch_Enter.png verified-direct-preview.
- Family guard count: 3 — index 21 cmu-guard-13-17 action=guard (above), index 56 quat-guard-enter action=guard (above), index 99 ual2-guard-sword action=guard-sword clip_name Sword_Block frames 0-29 preview previews/b4-ual2-Sword_Block.png verified-direct-preview.
- pending_not_wired: 3 — intro (reason_len 1687, pendingReason_len 1687), attack-kick (from 143_24) (reason_len 1227, pendingReason_len 1227), A_TPose (reason_len 143, pendingReason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- DANCE corroboration of 2915: DANCE first-resolved both slots = cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard stance: both arms raised with fists up near face level, knees bent, legs apart in staggered stance. Not T-pose. PASS guard (strict).
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin in boxing guard: fists held up guarding chin/face, elbows tucked, knees bent in bounce stance. Not T-pose. PASS guard (strict).
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in wide block stance: arms extended out to sides at hip height, knees deeply bent, torso leaning. Not T-pose. PASS guard-sword (family).
- previews/b2-dance-lambada-36.png — 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance: arms raised and bent asymmetrically, legs apart with bent knees, torso twisted. Not T-pose. PASS dance (corroborates 2915).
- Eye-check: strict 2/2 = 100% PASS; family 3/3 = 100% PASS; dance corroboration 1/1 = 100% PASS.

## Manifest integrity (unchanged, firsthand md5sum)
- wiring-manifest.json — 5fea771be977af36996052af5091355d (158,555 B).
- INVENTORY.md — a34f1491b0711723af27593d4d720659 (64,015 B).
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B).
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35 (318,263 B).
- All four match expected values exactly. No mismatch.

## Pages / PR status (no playable or deployable claim)
- Pages curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Pages API /pages: HTTP 404 Not Found (firsthand). gh-pages branch: HTTP 404 Not Found (via API).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed.
- Western-heart main head: 39c142e5add6e38fc4afa3833681181f5ea13155.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.

## Counts (my measured, before this land write)
- Lane-home entries: 4,489.
- BATCH-*.md: 2,801.
- BATCH-*-LAND-SUMMARY.md: 369 (before this write; 370 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- GUARD eye-checks: strict 2/2 = 100% PASS; family 3/3 = 100% PASS; dance corroboration 1/1 = 100% PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe_run0740w_hf_2916.txt (42 B), lane home probe_run0740w_lane_2916.txt (44 B), hidden_files/bulk_run0740w_2916.txt (5,500 B).
- hidden_files/fetch_upstream_2916_run0740w.py (3,268 B), hidden_files/wh_batch2916_guard_run0740w_upstream.json (9,200 B).
- hidden_files/check_loader_2916_run0740w.mts (2,398 B).
- BATCH-2916-GUARD-LAND-SUMMARY.md in lane home (this file).

Next: 2917 WALK.
