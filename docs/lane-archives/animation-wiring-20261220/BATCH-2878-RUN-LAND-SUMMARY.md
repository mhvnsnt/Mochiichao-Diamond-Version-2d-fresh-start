# BATCH-2878 RUN LAND SUMMARY — worker run0432

Date: 2026-12-05 05:10 CST autonomous-continue run
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename.

## Duplicate guard + chain
- BATCH-2878-RUN-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file, rechecked before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2877-WALK-LAND-SUMMARY.md — 8,389 B, 88 lines, md5 12510506d6c70322a6044a4bdff65ef5. Read firsthand; it records chain 2876 GUARD -> 2877 WALK -> next 2878 RUN.
- Chain: 2876 GUARD -> 2877 WALK -> 2878 RUN -> next 2879 DANCE.

## Gate probes (all rc=0)
- hidden_files/animw2878w0432a.txt — create + append rc=0 each, 46 B, 2 lines, md5 15bec99cc333bf1baa691ad5dd821aeb. Contents: "animw2878w0432a create" / "animw2878w0432a append".
- lane home animw2878w0432b.txt — create + append rc=0 each, 46 B, 2 lines, md5 4da0ce4c88d8e676fcef148a094bcc44. Contents: "animw2878w0432b create" / "animw2878w0432b append".
- hidden_files/animw2878w0432bulk.txt — 5,500 B bulk, md5 aea4136523edd9484b1cd6bf5f95a022.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2878_run0432_worker.py — 2,981 B, 54 lines, md5 2c19a180892c7938a4da0b9c9fe41c42 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0432-batch2878). Dir list read firsthand from parent script fetch_upstream_2878_run0510_parent.py (2,963 B, 54 lines, md5 a201121934dba12bf5265b78c6029499): 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Worker output: hidden_files/wh_batch2878_run0432_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2878_run0510_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2878_run0432_worker.mts — 2,754 B, 54 lines, md5 a4a9c2050019bc1c368fc13da1d0f0fa, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2 (matches parent-derived cross-check, re-verified firsthand).
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run, re-derived firsthand): 2 (same clips as strict).
  - index 2 — quat-run — action run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — action run — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Orange mannequin sprint/run pose: torso leaning forward, arms pumping bent, one leg extended back, one leg forward. Running pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick skeleton side view run stride: legs split wide in run gait, arms bent pumping. Running pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS = 100% (2/2 strict-run previews; family = same 2 previews).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432).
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
- hidden_files/animw2878w0432a.txt (46 B).
- animw2878w0432b.txt in lane home (46 B).
- hidden_files/animw2878w0432bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2878_run0432_worker.py (2,981 B).
- hidden_files/wh_batch2878_run0432_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2878_run0432_worker.mts (2,754 B).
- BATCH-2878-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2879 DANCE.
