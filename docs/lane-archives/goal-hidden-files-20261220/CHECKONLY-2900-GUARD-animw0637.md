# CHECKONLY-2900 GUARD — animation-wiring run animw0637 (corroboration, no slot claim)

Date: 2026-12-05 06:37 CST scheduled run (job mochiichao-animation-wiring-continue, run animw0637)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
CHECK-ONLY corroboration. Batch 2900 GUARD was already in flight by worker run0517 (job mochiichao-autonomous-continue) when this run started, and landed as BATCH-2900-GUARD-LAND-SUMMARY.md during this run's fetch. This run did NOT write a competing 2900 land file (duplicate avoided). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. No GLB/index pull: fresh upstream unchanged, nothing new to wire. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin pulled or staged. No playable/deployable claim.

## Gate probes (all rc=0, firsthand)
- hidden_files/worker-probe-animw0637-a.txt — create rc=0 + append rc=0, 64 B, md5 f62389cac4fb012a4f049370e63b4979.
- lane home worker-probe-animw0637-b.txt — create rc=0 + append rc=0, 64 B, md5 98a2327923b5c0666aebf92e341b8695.
- hidden_files/worker-bulk-animw0637.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), and fetch /user returned the same, rc=0.

## Fresh upstream fetch (firsthand)
- Script: hidden_files/fetch_upstream_2900_animw0637.py — 3,069 B, 57 lines, md5 1a6c9e6187f01461ff994fda285978df (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-animw0637-batch2900chk). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2900_animw0637_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs wh_batch2900_run0635parent_upstream.json and vs wh_batch2900_run0517_worker_upstream.json (same md5, both cmp rc=0). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z. Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z. Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. gh-pages branch: HTTP 404. Title files: src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2900_animw0637.mts — 2,243 B, 23 lines, md5 8f60aa235103719c297ff2390ba5ba5ba5c, rc=0)
- Total clips: 128. human-player resolved 88/88 = 100%. human-npc resolved 88/88 = 100%.
- GUARD first-resolved, both slots: cmu-guard-13-17, 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), previews/b2-guard-1317-3236.png, verified-direct-preview, staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict guard: 2 (index 21 cmu-guard-13-17; index 56 quat-guard-enter Punch_Enter frames 0-20). Family guard: 3 (same 2 + index 99 ual2-guard-sword Sword_Block frames 0-29).
- pending_not_wired: 3 (intro reason_len 1687; attack-kick (from 143_24) reason_len 1227; A_TPose reason_len 143). Retarget pending: 128/128.

## GUARD eye-check (muse.read, firsthand)
- previews/b2-guard-1317-3236.png — PASS. Grey stick figure in boxing guard: forearms raised with hands near face height, staggered stance. Not T-pose, not broken. 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822.
- previews/b3-quat-Punch_Enter.png — PASS. Gold mannequin with fists tight to the face, knees bent in fighting stance. Not T-pose, not broken. 380,967 B, md5 6300c69db666290eca34df1d2aceaf60.
- previews/b4-ual2-Sword_Block.png — PASS. Gold mannequin in wide staggered block stance, arms low and out, torso braced (sword not visible, empty hands). Not T-pose, not broken. 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- Eye-check: strict 2/2 = 100% PASS; family 3/3 = 100% PASS.

## Landed 2900 file verification (firsthand)
- BATCH-2900-GUARD-LAND-SUMMARY.md — 8,068 B, 81 lines, md5 f2cfc224e3cf4743d768b00c060899b4 (read fully firsthand). All figures match this run's independent fetch/loader/eye-check with NO mismatch. Chain in that file: 2899 DANCE -> 2900 GUARD -> next 2901 WALK.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B, title Site not found). No playable/deployable claim.
- Manifest integrity unchanged: wiring-manifest.json 5fea771be977af36996052af5091355d; INVENTORY.md a34f1491b0711723af27593d4d720659; wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9; retarget-manifest.json 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% done (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed; nothing new to wire).
- Next in chain: 2901 WALK (landed separately by this run as BATCH-2901-WALK-LAND-SUMMARY.md).
