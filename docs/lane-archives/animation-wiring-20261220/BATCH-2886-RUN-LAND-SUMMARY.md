# BATCH-2886 RUN LAND SUMMARY — autonomous-continue run run0462

Date: 2026-12-05 05:40 CST autonomous-continue run (job mochiichao-autonomous-continue, worker series run0462)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2886-RUN-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at probe time and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2885-WALK-LAND-SUMMARY.md — 9,884 B, 90 lines, md5 27a564537cfa8e4fa6c3bdb840ed30d9. Read firsthand; it records chain 2884 GUARD -> 2885 WALK -> next 2886 RUN.
- Chain: 2885 WALK -> 2886 RUN -> next 2887 DANCE.

## Gate probes (all rc=0)
- hidden_files/animw2886w0462a.txt — create + append rc=0 each, 46 B, 2 lines, md5 537ece02b4b30e72aad2e87dca7e9957. Contents: "gate probe animw2886w0462a create" / "append line".
- lane home animw2886w0462b.txt — create + append rc=0 each, 46 B, 2 lines, md5 6ee3ca2c45e27537287a414c5b4419da. Contents: "gate probe animw2886w0462b create" / "append line".
- hidden_files/animw2886w0462bulk.txt — 5,500 B bulk, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2886_run0462_worker.py — 2,955 B, 54 lines, md5 bfdc25ba3a49221791c19b6fee397a71 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0462-batch2886). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as the parent/worker scripts for batches 2878-2885, read firsthand from fetch_upstream_2885_sched0537_worker.py.
- Worker output: hidden_files/wh_batch2886_run0462_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2886_run0540_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2886_run0462_worker.mts — 2,754 B, 54 lines, md5 13d69f81beed5c9026822658453d934f, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run, re-derived firsthand): 2.
  - index 2 — quat-run — action run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — action run — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Orange mannequin sprinting: torso leaned forward, one leg planted reaching forward with toe striking, other leg trailing bent up behind, arms bent pumping at chest/hip height. Run pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick figure side view mid-run stride: legs split wide fore/aft with knees bent, torso upright leaning slightly forward, arms bent in running pump. Run pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS = 100% (2/2 strict-run previews = 100%; family 2/2 = 100%).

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
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2886w0462a.txt (46 B).
- animw2886w0462b.txt in lane home (46 B).
- hidden_files/animw2886w0462bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2886_run0462_worker.py (2,955 B).
- hidden_files/wh_batch2886_run0462_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2886_run0462_worker.mts (2,754 B).
- BATCH-2886-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2887 DANCE.
