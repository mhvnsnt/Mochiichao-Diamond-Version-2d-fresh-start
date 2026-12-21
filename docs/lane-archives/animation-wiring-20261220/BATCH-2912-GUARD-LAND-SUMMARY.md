# BATCH-2912 GUARD LAND SUMMARY — animation-wiring run animw0727

Date: 2026-12-05 07:27 CST scheduled run (job mochiichao-animation-wiring-continue, tag animw0727)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2912-GUARD-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2911-DANCE-LAND-SUMMARY.md — 8,487 B, 84 lines, md5 fcb72bdf616f8bab6f8000c583079442.
- Parent baseline re-verified firsthand: wh_batch2911_run0725parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Chain: 2911 DANCE -> 2912 GUARD -> next 2913 WALK.

## Gate probes (all rc=0)
- hidden_files/probe-2912-animw0727-hidden.txt — create rc=0 + append rc=0, 81 B, md5 faaa269af4aa87a21c14f0694145a1c4.
- lane home probe-2912-animw0727-lane.txt — create rc=0 + append rc=0, 77 B, md5 9188020d7767788e000165b2fbc85525.
- hidden_files/bulk-2912-animw0727.txt — 5,500 B, md5 54b458e9201d0cd7da1f8a2df48115c5, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796471031 unchanged (no reboot since 07:25 run).
- Connector check firsthand: github_api.py me returned mhvnsnt id 197314870.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2912_animw0727.py — 3,258 B, 67 lines, md5 879d66416397a318eeb87f7c6bfd0805 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2912_animw0727_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2911_run0725parent_upstream.json (cmp_rc=0, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand). Pages API /pages: HTTP 404 Not Found (firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.
- All upstream / repo-state values match parent expectations exactly. No mismatch.

## Loader check (bun, firsthand)
- Script: hidden_files/wh_batch2912_animw0727_loader_check.mts — 2,398 B, 25 lines, md5 01ca4c5176a5814ed9733101881c8133 (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- GUARD first-resolved both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard count: 2 — index 21 cmu-guard-13-17 (above), index 56 quat-guard-enter clip_name Punch_Enter frames 0-20 preview previews/b3-quat-Punch_Enter.png verified-direct-preview.
- Family guard count: 3 — strict 2 plus index 99 ual2-guard-sword action guard-sword clip_name Sword_Block frames 0-29 preview previews/b4-ual2-Sword_Block.png verified-direct-preview.
- pending_not_wired: 3 — intro (reason_len 1687), attack-kick (from 143_24) (reason_len 1227), A_TPose (reason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- DANCE corroboration of 2911: DANCE first-resolved both slots = cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure in boxing guard: both arms raised guarding the face, staggered stance with bent knees. Not T-pose. PASS guard.
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Gold mannequin entering a boxing guard: fists up at face height, elbows tucked, mid-step. Not T-pose. PASS guard.
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Gold mannequin in a wide defensive crouch: knees bent, arms held low and out, head down. No sword visible in this frame; pose reads as a block stance. Not T-pose. PASS guard-sword (family).
- previews/b2-dance-lambada-36.png — 337,824 B, md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance: arms raised and bent asymmetrically, legs apart with bent knees, torso twisted. Not T-pose. PASS dance (corroborates 2911).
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
- Lane-home entries: 4,478.
- BATCH-*.md: 2,797.
- BATCH-*-LAND-SUMMARY.md: 365 (before this write; 366 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- GUARD: strict 2/2 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe-2912-animw0727-hidden.txt (81 B), lane home probe-2912-animw0727-lane.txt (77 B), hidden_files/bulk-2912-animw0727.txt (5,500 B).
- hidden_files/fetch_upstream_2912_animw0727.py (3,258 B), hidden_files/wh_batch2912_animw0727_upstream.json (9,200 B).
- hidden_files/wh_batch2912_animw0727_loader_check.mts (2,398 B).
- BATCH-2912-GUARD-LAND-SUMMARY.md in lane home (this file).

Next: 2913 WALK.
