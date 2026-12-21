# BATCH-2898 RUN LAND SUMMARY — animation-wiring worker run0507

Date: 2026-12-05 06:25 CST scheduled run (job mochiichao-autonomous-continue, worker series run0507)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2898* did not exist before this run's write (verified firsthand: ls No such file at start; rechecked immediately before write, still absent). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2897-WALK-LAND-SUMMARY.md — 9,490 B, 90 lines, md5 3715315fdf7259203a8d572008f2a953 (read fully firsthand, wc/md5 match parent figures). It records chain 2896 GUARD -> 2897 WALK -> next 2898 RUN.
- Chain: 2896 GUARD -> 2897 WALK -> 2898 RUN -> next 2899 DANCE.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0507-a.txt — create rc=0 + append rc=0, 58 B, md5 ce128cf6c58b4fccbbad8c44a5506485.
- lane home worker-probe-run0507-b.txt — create rc=0 + append rc=0, 58 B, md5 ce128cf6c58b4fccbbad8c44a5506485.
- hidden_files/worker-bulk-run0507.txt — 5,500 B, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: fetch script /user returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2898_run0507_worker.py — 3,051 B, 57 lines, md5 05aa973d956cab0550b5352350221485 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0507-batch2898). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2898_run0507_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline re-verified firsthand: wh_batch2898_run0625parent_upstream.json md5 624099ffcbf609e540dd7239aad7c87d (matches parent figure).
- Comparison firsthand: cmp identical vs wh_batch2898_run0625parent_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2898_run0507_worker.mts — 2,560 B, 26 lines, md5 218aeb956196b603153866ac27ef53a5, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run): 2 (same 2 as strict).
  - index 2 — quat-run — action run (same as strict).
  - index 116 — cj-run-02-03 — action run (same as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.
- Parent-derived figures re-derived firsthand with NO mismatch (strict 2, family 2, first-resolved quat-run both slots, total 128, resolved 88/88 both slots, pending 3 with matching reason_lens, retarget 128/128 — all confirmed by my own loader run).

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Orange mannequin in sprint pose: torso leaning forward, arms pumping bent at the elbows, one leg driving forward with foot planted, other leg trailing kicked up behind. Run pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick figure, side camera, mid-stride run: one leg extended forward reaching for ground contact, other leg trailing behind, arms bent pumping in opposition. Run pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: strict 2/2 PASS = 100%; family 2/2 PASS = 100%. Parent eye-check figures re-verified firsthand (bytes and md5s match).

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
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0507-a.txt (58 B), worker-probe-run0507-b.txt in lane home (58 B), hidden_files/worker-bulk-run0507.txt (5,500 B).
- hidden_files/fetch_upstream_2898_run0507_worker.py (3,051 B), hidden_files/wh_batch2898_run0507_worker_upstream.json (9,200 B), hidden_files/check_loader_2898_run0507_worker.mts (2,560 B).
- BATCH-2898-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2899 DANCE.
