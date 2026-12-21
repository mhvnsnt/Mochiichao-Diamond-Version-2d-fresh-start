# BATCH-2902 RUN LAND SUMMARY — animation-wiring run run0522

Date: 2026-12-05 06:40 CST autonomous-continue run (job mochiichao-autonomous-continue, worker series run0522)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented, no manifest edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2902* did not exist before this run's write (verified firsthand: ls No such file at start; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2901-WALK-LAND-SUMMARY.md — 9,759 B, 90 lines, md5 332477894c250fb574dd2970db24c319 (read fully firsthand, wc/md5 verified in this run; matches parent expectation exactly, no mismatch). It records chain 2900 GUARD -> 2901 WALK -> next 2902 RUN. This run did not claim the 2901 slot; it independently corroborated 2901 WALK firsthand via the loader check below (WALK first-resolved quat-walk both slots).
- Chain: 2901 WALK -> 2902 RUN -> next 2903 DANCE.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0522-a.txt — create rc=0 + append rc=0, 60 B, md5 4ee6fce5ff62b14ea387a6540acfbc95.
- lane home worker-probe-run0522-b.txt — create rc=0 + append rc=0, 60 B, md5 fbaa64532d26bbcfead9116c09ab3d82.
- hidden_files/worker-bulk-run0522.txt — 5,500 B, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0, and fetch /user returned the same, rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2902_run0522.py — 3,041 B, 57 lines, md5 bebe97422025db9aac951fa1588a7d69 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0522-batch2902). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2902_run0522_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs wh_batch2902_run0640parent_upstream.json (rc=0, same md5) and vs wh_batch2901_animw0637_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented, no manifest edits.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2902_run0522.mts — 2,557 B, 26 lines, md5 ad0043d0b13fce1124f506323d095fae, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- WALK first-resolved (corroborates 2901), both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run): 2.
  - index 2 — quat-run — action run (same as strict).
  - index 116 — cj-run-02-03 — action run (same as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Gold mannequin sprinting: torso leaned forward, head down, elbows bent with fists up at chest height, front leg planted forward, rear leg trailing bent behind. Run pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick figure, side camera, run stride: legs in wide scissor split (front leg reaching forward, rear leg extended behind), arms bent in opposite swing, torso slightly forward. Run pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: strict 2/2 PASS = 100%; family 2/2 PASS = 100%.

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
- Wiring upstream: 62/62 = 100% (0 changed vs parent 2902 baseline and vs 2901 baseline; nothing new to wire).
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0522-a.txt (60 B), worker-probe-run0522-b.txt in lane home (60 B), hidden_files/worker-bulk-run0522.txt (5,500 B).
- hidden_files/fetch_upstream_2902_run0522.py (3,041 B), hidden_files/wh_batch2902_run0522_upstream.json (9,200 B), hidden_files/check_loader_2902_run0522.mts (2,557 B).
- BATCH-2902-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2903 DANCE.
