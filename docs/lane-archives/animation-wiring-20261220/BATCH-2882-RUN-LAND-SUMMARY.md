# BATCH-2882 RUN LAND SUMMARY — scheduled run sched0527

Date: 2026-12-05 05:27 CST scheduled animation-wiring-continue run (job mochiichao-animation-wiring-continue, attempt 1)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2882-RUN-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at probe time and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2881-WALK-LAND-SUMMARY.md — 9,112 B, 90 lines, md5 efedb55dd927e747b4644b80f2a5a55c. Read firsthand; it records chain 2879 DANCE -> 2880 GUARD -> 2881 WALK -> next 2882 RUN. Note: 2881 was landed at 11:27 UTC by worker run0447 (autonomous-continue dispatch) while this scheduled run was starting; this run did not duplicate it and continued to the next slot in chain.
- BATCH-2880-GUARD-LAND-SUMMARY.md verified firsthand: 7,414 B, 81 lines, md5 6fee63bfe3043aae2cd83d671b2f2822.
- Chain: 2880 GUARD -> 2881 WALK -> 2882 RUN -> next 2883 DANCE.

## Gate probes (all rc=0)
- hidden_files/animw2882s0527a.txt — create + append rc=0 each, 46 B, 2 lines, md5 167eaae6ba7f8a431bafb3b8c8c6b178. Contents: "animw2882s0527a create" / "animw2882s0527a append".
- lane home animw2882s0527b.txt — create + append rc=0 each, 46 B, 2 lines, md5 aa4516a20bb81bdb1626c93af357111f. Contents: "animw2882s0527b create" / "animw2882s0527b append".
- hidden_files/animw2882s0527bulk.txt — 5,500 B bulk, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2882_sched0527_worker.py — 2,968 B, 54 lines, md5 d73a4f1ba90aad8e2721a7283e31fbd3 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-sched0527-batch2882). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as the parent/worker scripts for batches 2878-2881, read firsthand from fetch_upstream_2881_run0447_worker.py.
- Worker output: hidden_files/wh_batch2882_sched0527_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline note (stated plainly): no same-batch 2882 parent baseline exists yet at write time (the parent autonomous dispatch for 2882 had not run; ls *2882* in hidden_files showed only this run's files plus old Nov parent-probe files). Comparison was therefore made against the latest parent baseline, hidden_files/wh_batch2881_run0525_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2882_sched0527_worker.mts — 2,763 B, 54 lines, md5 76170a44e193c45f17d49a73edbd768d, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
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
- previews/run.png — PASS. Orange mannequin sprint/run pose: torso leaning forward, arms pumping bent at chest/waist, one leg forward-down, other trailing bent up behind. Running pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick skeleton side view run stride: legs split wide in run gait (one reaching forward-down, one trailing), arms bent pumping. Running pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS = 100% (2/2 strict-run previews; family = same 2 previews).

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
- Wiring upstream: 62/62 = 100% (0 changed vs latest parent baseline; nothing new to wire).
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2882s0527a.txt (46 B).
- animw2882s0527b.txt in lane home (46 B).
- hidden_files/animw2882s0527bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2882_sched0527_worker.py (2,968 B).
- hidden_files/wh_batch2882_sched0527_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2882_sched0527_worker.mts (2,763 B).
- BATCH-2882-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2883 DANCE.
