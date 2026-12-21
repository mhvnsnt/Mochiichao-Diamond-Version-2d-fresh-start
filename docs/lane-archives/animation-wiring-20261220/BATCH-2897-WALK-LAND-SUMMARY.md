# BATCH-2897 WALK LAND SUMMARY — animation-wiring worker run0502

Date: 2026-12-05 06:20 CST scheduled run (job mochiichao-autonomous-continue, worker series run0502)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2897* did not exist before this run's write (verified firsthand: ls No such file at start, exit 2; rechecked immediately before write, still absent). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2896-GUARD-LAND-SUMMARY.md — 8,641 B, 82 lines, md5 ae63f43a90039f6477a174acaa9dde14 (read fully firsthand, wc/md5 match parent figures). It records chain 2895 DANCE -> 2896 GUARD -> next 2897 WALK.
- Chain: 2895 DANCE -> 2896 GUARD -> 2897 WALK -> next 2898 RUN.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0502-a.txt — create rc=0 + append rc=0, 58 B, md5 8df59e742866b62fb9e69119d3435ba3.
- lane home worker-probe-run0502-b.txt — create rc=0 + append rc=0, 58 B, md5 ca5ffea93bbb577713fefac6f6609b01.
- hidden_files/worker-bulk-run0502.txt — 5,500 B, md5 28211be4831299811a19f5bd2e20c30b, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: fetch script /user returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2897_run0502_worker.py — 3,059 B, 57 lines, md5 3ef9ea6595dd4155d6ca6590ba6213ca (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0502-batch2897). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2897_run0502_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline re-verified firsthand: wh_batch2897_run0620parent_upstream.json md5 624099ffcbf609e540dd7239aad7c87d (matches parent figure).
- Comparison firsthand: cmp identical vs wh_batch2897_run0620parent_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2897_run0502_worker.mts — 2,225 B, 23 lines, md5 b8e76f97c1ecec6fe2dd8dc75cfc161d, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- WALK first-resolved, both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action walk count: 3.
  - index 1 — quat-walk — Walk_Loop — frames 0-32 — previews/walk.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — 02_01 (cape-jones motion) — frames 1-344 — previews/b5-walk-0201-173-side.png — verified-direct-preview.
  - index 115 — cj-walk-07-01 — 07_01 (cape-jones motion) — frames 1-317 — previews/b5-walk-0701-159-side.png — verified-direct-preview.
- WALK family count (action/id/clip_name contains walk): 7.
  - index 1 — quat-walk — action walk (same as strict).
  - index 37 — quat-crouch-walk — action crouch-walk — Crouch_Fwd_Loop — frames 0-48 — previews/b3-quat-Crouch_Fwd_Loop.png — verified-direct-preview.
  - index 72 — quat-walk-formal — action walk-formal — Walk_Formal_Loop — frames 0-32 — previews/b3-quat-Walk_Formal_Loop.png — verified-direct-preview.
  - index 109 — ual2-walk-carry — action walk-carry — Walk_Carry_Loop — frames 0-48 — previews/b4-ual2-Walk_Carry_Loop.png — verified-direct-preview.
  - index 113 — ual2-walk-zombie — action walk-zombie — Zombie_Walk_Fwd_Loop — frames 0-32 — previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — action walk (same as strict).
  - index 115 — cj-walk-07-01 — action walk (same as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.
- Parent-derived figures re-derived firsthand with NO mismatch (strict 3, family 7, first-resolved quat-walk both slots — all confirmed by my own loader run).

## WALK eye-check (muse.read, firsthand)
- previews/walk.png — PASS. Orange mannequin mid-stride: one leg forward planted, other trailing with toe-off, arms hanging naturally at sides, torso upright with slight forward lean. Walk pose, not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange mannequin in deep crouch stepping forward: knees bent low, torso hunched forward, hands near knees, one foot planted forward. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange mannequin in upright formal walk stride: legs in scissor stride, arms straight at sides, posture tall. Walk pose, not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange mannequin walking while carrying: both arms forward holding an unseen load at waist height, legs mid-stride. Walk-carry pose, not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange mannequin in lurching zombie walk: head dropped to one side, torso slumped, legs staggered mid-shamble, arms hanging limp. Walk pose, not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick figure, side camera, mid-stride: one leg forward planted, other leg bent trailing behind, arms hanging at sides. Walk pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick figure, side camera, mid-stride: front leg reaching forward, back leg extended in toe-off, arms swinging at sides. Walk pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- Eye-check: strict 3/3 PASS = 100%; family 7/7 PASS = 100%.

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
- WALK strict: 3/3 = 100% eye-checked PASS; family 7/7 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0502-a.txt (58 B), worker-probe-run0502-b.txt in lane home (58 B), hidden_files/worker-bulk-run0502.txt (5,500 B).
- hidden_files/fetch_upstream_2897_run0502_worker.py (3,059 B), hidden_files/wh_batch2897_run0502_worker_upstream.json (9,200 B), hidden_files/check_loader_2897_run0502_worker.mts (2,225 B).
- BATCH-2897-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2898 RUN.
