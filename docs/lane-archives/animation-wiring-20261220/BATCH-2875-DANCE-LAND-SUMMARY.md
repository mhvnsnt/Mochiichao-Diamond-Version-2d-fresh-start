# BATCH-2875 DANCE LAND SUMMARY — worker run0417

Date: 2026-12-05 04:55 CST autonomous-continue run
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename.

## Duplicate guard + chain
- BATCH-2875-DANCE-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file). Not a duplicate.
- Previous batch verified firsthand: BATCH-2874-RUN-LAND-SUMMARY.md — 4,662 B, 73 lines, md5 c3f2481096fe2b4f930414e32b8abbae. Read firsthand; it records chain 2873 WALK -> 2874 RUN -> next 2875 DANCE.
- Chain: 2874 RUN -> 2875 DANCE -> next 2876 GUARD.

## Gate probes (all rc=0)
- hidden_files/animw2875w0417a.txt — create + append rc=0 each, 46 B, 2 lines, md5 9d8bfd03006719aaea789d06be8c11a0. Contents: "animw2875w0417a create" / "animw2875w0417a append".
- lane home animw2875w0417b.txt — create + append rc=0 each, 46 B, 2 lines, md5 c64cbe834860e794b5d25209277eabd4. Contents: "animw2875w0417b create" / "animw2875w0417b append".
- hidden_files/animw2875w0417bulk.txt — 5,500 B bulk, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2875_run0417_worker.py — 3,050 B, 68 lines, md5 5282514447b9e9254debed6c6f08f48d (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0417-batch2875).
- Worker output: hidden_files/wh_batch2875_run0417_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11).
- Parent baseline: hidden_files/wh_batch2875_run0455_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand, matches parent claim).
- Comparison firsthand: cmp identical, changed 0/62 = 0 pct changed (62/62 = 100 pct unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2875_run0417_worker.mts — 2,824 B, 54 lines, md5 3aa6c3df90e8ce2a80c66c3798d85b17, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100 pct.
- human-npc actions resolved: 88/88 = 100 pct.
- DANCE first-resolved, both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict action dance count: 3.
  - index 28 — cmu-dance-lambada — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- Dance family count (action/id/clip_name contains dance, re-derived firsthand): 3 (same three clips; matches parent-derived cross-check, no difference).
- pending_not_wired: 3 entries.
  - intro — no intro-distinct segment (reason_len 1687; no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — wired as attack-knee, not a clean kick apex; no kick clip claimed from this take (reason_len 1227).
  - A_TPose — bind pose, not a clip; never wired as an action (reason_len 143).
- Retarget pending: 128/128.

## DANCE eye-check (read tool, firsthand)
- previews/b2-dance-lambada-36.png — PASS. Grey stick skeleton in a dance pose: one arm raised overhead, other arm out, legs in a stepping stance. Not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS. Orange mannequin mid dance step: arms bent slightly out, feet in a step, head down. Not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render plot titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)", front (x-y) and side (z-y) panels showing an articulated stick figure with limbs extended in a dance posture. Not T-pose, not broken (plot render, consistent with verified-fk-stick-render). 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Supporting (manifest notes for quat-dance, found firsthand in wiring-manifest.json line 958):
  - previews/b3-quat2-Dance_Loop-0_25.png — PASS. Orange mannequin stepping, arms swinging out. Not T-pose, not broken. 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed.
  - previews/b3-quat2-Dance_Loop-0_75.png — PASS. Orange mannequin in opposite step, arms out. Not T-pose, not broken. 389,479 B, md5 1019c8997737a573ecf24fa0a8632601.
- Eye-check: 5/5 PASS = 100 pct (3/3 strict-dance previews + 2/2 supporting).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432).
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0 pct (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100 pct (0 changed vs parent baseline; nothing new to wire).
- DANCE strict: 3/3 = 100 pct eye-checked PASS; loader resolved 88/88 = 100 pct both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2875w0417a.txt (46 B).
- animw2875w0417b.txt in lane home (46 B).
- hidden_files/animw2875w0417bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2875_run0417_worker.py (3,050 B).
- hidden_files/wh_batch2875_run0417_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2875_run0417_worker.mts (2,824 B).
- BATCH-2875-DANCE-LAND-SUMMARY.md in lane home (this file).

Next: 2876 GUARD.
