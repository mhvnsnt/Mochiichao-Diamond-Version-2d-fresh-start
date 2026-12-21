# BATCH-2896 GUARD LAND SUMMARY — animation-wiring worker run0617

Date: 2026-12-05 06:17 CST scheduled run (job mochiichao-animation-wiring-continue, worker series run0617)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- This run started as batch 2895 DANCE (next after 2894 RUN). During this run, BATCH-2895-DANCE-LAND-SUMMARY.md was landed by the parallel autonomous-continue worker run0497 (verified firsthand after landing: 7,739 B, 77 lines, md5 dcee535d36e0ccb38b4a3e7b39dec303; read fully firsthand). This run did NOT overwrite it. This run's own independent 2895 fetch corroborated it exactly (same upstream md5 624099ffcbf609e540dd7239aad7c87d, same main heads, same PR list — see below), so this run pivoted to the next batch in rotation, 2896 GUARD.
- BATCH-2896* did not exist before this run's write (verified firsthand: ls No such file at start of the 2896 pivot, exit 2; rechecked immediately before write, still absent). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2895-DANCE-LAND-SUMMARY.md (above). It records chain 2894 RUN -> 2895 DANCE -> next 2896 GUARD.
- Chain: 2895 DANCE -> 2896 GUARD -> next 2897 WALK.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0617-a.txt — create rc=0 + append rc=0, 60 B, md5 3191bfc87a7920c2fe97bc7c88da07d4.
- lane home worker-probe-run0617-b.txt — create rc=0 + append rc=0, 60 B, md5 8ad026c008f0045b0e688075eac0f379.
- hidden_files/worker-bulk-run0617.txt — 5,500 B, md5 03b5d894df176586768f4c8e4986f1a3, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: fetch script /user returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- Script (2896): hidden_files/fetch_upstream_2896_run0617_worker.py — 3,059 B, 57 lines, md5 c755453a194e425d0937c60bc3feda2b (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0617-batch2896). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output (2896): hidden_files/wh_batch2896_run0617_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Corroboration fetch (2895, this run, before the pivot): hidden_files/fetch_upstream_2895_run0617_worker.py — 3,059 B, 57 lines, md5 c461b2d60a7ee1902e754456b03e6748; output wh_batch2895_run0617_worker_upstream.json — 9,200 B, 385 lines, same md5 624099ffcbf609e540dd7239aad7c87d; cmp identical vs the run0497 worker's wh_batch2895_run0497_worker_upstream.json and vs the 2894 baseline wh_batch2894_run0492_worker_upstream.json.
- Comparison firsthand (2896): cmp identical vs wh_batch2895_run0617_worker_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2896_run0617_worker.mts — 2,290 B, 23 lines, md5 78055eb5492be521f804559666aa09fc, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- GUARD first-resolved, both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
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

## GUARD eye-check (muse.read, firsthand)
- previews/b2-guard-1317-3236.png — PASS. Grey stick figure in guard pose: forearms raised in front of face/chest, feet planted in a wide staggered stance, torso upright. Guard pose, not T-pose, not broken. 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822.
- previews/b3-quat-Punch_Enter.png — PASS. Orange mannequin in boxing guard entry: both fists up at face height, elbows tucked, knees soft, weight on the balls of the feet. Guard pose, not T-pose, not broken. 380,967 B, md5 6300c69db666290eca34df1d2aceaf60.
- previews/b4-ual2-Sword_Block.png — PASS. Orange mannequin in defensive block stance: crouched low, arms out low and ready, legs bent in a ready stance. Guard/block pose, not T-pose, not broken. 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b.
- Eye-check: 3/3 PASS = 100% (family 3/3 = 100%; strict 2/2 = 100%).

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
- Wiring upstream: 62/62 = 100% (0 changed vs 2895 baseline; nothing new to wire).
- GUARD strict: 2/2 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0617-a.txt (60 B), worker-probe-run0617-b.txt in lane home (60 B), hidden_files/worker-bulk-run0617.txt (5,500 B).
- hidden_files/fetch_upstream_2895_run0617_worker.py (3,059 B), hidden_files/wh_batch2895_run0617_worker_upstream.json (9,200 B), hidden_files/check_loader_2895_run0617_worker.mts (2,292 B) — 2895 corroboration set.
- hidden_files/fetch_upstream_2896_run0617_worker.py (3,059 B), hidden_files/wh_batch2896_run0617_worker_upstream.json (9,200 B), hidden_files/check_loader_2896_run0617_worker.mts (2,290 B).
- BATCH-2896-GUARD-LAND-SUMMARY.md in lane home (this file).

Next: 2897 WALK.
