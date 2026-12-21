# BATCH-2904 GUARD LAND SUMMARY — animation-wiring worker run0532

Date: 2026-12-05 06:50 CST scheduled run (job mochiichao-autonomous-continue, worker series run0532)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2904* did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2903-DANCE-LAND-SUMMARY.md — 8,414 B, 81 lines, md5 c03db6d27587723f6f4f707d8d6ffc54 (read fully firsthand, wc/md5 match parent figures). It records chain 2902 RUN -> 2903 DANCE -> next 2904 GUARD.
- Chain: 2903 DANCE -> 2904 GUARD -> next 2905 WALK.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0532-a.txt — create rc=0 + append rc=0, 71 B, md5 6b3fc3aa23979dda5b60061701864398.
- lane home worker-probe-run0532-b.txt — create rc=0 + append rc=0, 71 B, md5 ea20a3f1b6736923dc1d0ee0f465848b.
- hidden_files/worker-bulk-run0532.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0, and fetch /user returned the same, rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2904_run0532_worker.py — 3,045 B, 57 lines, md5 5d572b6de16f80f5c664ba3f9da0c843 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0532-batch2904). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2904_run0532_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline re-verified firsthand: wh_batch2904_guard0650parent_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B (matches parent figure).
- Comparison firsthand: cmp identical vs wh_batch2904_guard0650parent_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2904_run0532_worker.mts — 2,578 B, 26 lines, md5 2195d8cc6449f47dd0e460bb3381c454, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- GUARD first-resolved, both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- DANCE first-resolved (corroborates 2903), both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict action guard count: 2.
  - index 21 — cmu-guard-13-17 — 13_17 (Boxing) TRIMMED guard hold — frames 3176-3296 TRIM (preview 3236) — previews/b2-guard-1317-3236.png — verified-direct-preview.
  - index 56 — quat-guard-enter — Punch_Enter — frames 0-20 — previews/b3-quat-Punch_Enter.png — verified-direct-preview.
- GUARD family count (action/id/clip_name contains guard): 3.
  - index 21 — cmu-guard-13-17 — action guard (same as strict).
  - index 56 — quat-guard-enter — action guard (same as strict).
  - index 99 — ual2-guard-sword — action guard-sword — Sword_Block — frames 0-29 — previews/b4-ual2-Sword_Block.png — verified-direct-preview.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.
- Parent-derived figures re-derived firsthand with NO mismatch (strict 2, family 3, first-resolved cmu-guard-13-17 both slots, total 128, resolved 88/88 both slots, pending 3 with matching reason_lens, retarget 128/128 — all confirmed by my own loader run).

## GUARD eye-check (muse.read, firsthand)
- previews/b2-guard-1317-3236.png — PASS. Grey stick figure in boxing guard hold: both forearms raised with hands up near face height, elbows tucked, torso slightly turned, legs in staggered stance. Guard pose, not T-pose, not broken. 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822.
- previews/b3-quat-Punch_Enter.png — PASS. Orange/gold mannequin in punch-enter guard: both fists raised tight to the face, elbows down, knees bent in a fighting stance, weight shifted onto the back leg. Guard pose, not T-pose, not broken. 380,967 B, md5 6300c69db666290eca34df1d2aceaf60.
- previews/b4-ual2-Sword_Block.png — PASS. Orange/gold mannequin in sword-block stance: wide staggered base, front knee bent, arms held low and out to the sides in a blocking posture, torso braced. Block/guard-family pose, not T-pose, not broken. 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- previews/b2-dance-lambada-36.png (corroborates 2903) — PASS. Grey stick figure in a dance step: arms wide (one raised overhead, one extended sideways), legs in a stepping pose with one foot lifted, torso upright. Dance pose, not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- Eye-check: strict 2/2 PASS = 100%; family 3/3 PASS = 100%.

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).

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
- hidden_files/worker-probe-run0532-a.txt (71 B), worker-probe-run0532-b.txt in lane home (71 B), hidden_files/worker-bulk-run0532.txt (5,500 B).
- hidden_files/fetch_upstream_2904_run0532_worker.py (3,045 B), hidden_files/wh_batch2904_run0532_upstream.json (9,200 B), hidden_files/check_loader_2904_run0532_worker.mts (2,578 B).
- BATCH-2904-GUARD-LAND-SUMMARY.md in lane home (this file).

Next: 2905 WALK.
