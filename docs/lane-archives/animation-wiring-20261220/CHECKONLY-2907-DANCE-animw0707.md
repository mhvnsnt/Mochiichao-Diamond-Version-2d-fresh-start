# CHECKONLY-2907-DANCE-animw0707

Verdict: CHECK-ONLY corroboration (no duplicate land file written)
Run: 2026-12-05 07:07 CST scheduled run (job mochiichao-animation-wiring-continue), series animw0707
Chain position: 2906 RUN -> 2907 DANCE (landed by worker run0547 during this run) -> next 2908 GUARD

## Why check-only
At run start no BATCH-2907 file existed (ls rc=2), but two other lanes were already in flight for slot 2907 (parent dance0705 fetch at 13:06 UTC, worker run0547 fetch at 13:07 UTC). Per the lane duplicate guard / no-clobber rule, this run did full firsthand verification and did NOT race-write a second land file. BATCH-2907-DANCE-LAND-SUMMARY.md appeared during this run's eye-check phase (mtime 13:08 UTC); it was then read in full and verified against this run's independent measurements (all match, see below). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Gate probes (animw0707, all rc=0)
- hidden_files/worker-probe-animw0707-a.txt — create rc=0 + append rc=0, 73 B, md5 bf1bae8419719854ed324e11d6c03b28, tails verified firsthand.
- lane home worker-probe-animw0707-b.txt — create rc=0 + append rc=0, 71 B, md5 9fee58e30e38ca3bdf3ddecc53b03139, tails verified firsthand.
- hidden_files/worker-bulk-animw0707.txt — 5,500 B exact, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch (own script)
- Script: hidden_files/fetch_upstream_2907_animw0707.py — 3,054 B, 57 lines, md5 4a94a6631105278f7fd45e40d22a48b9 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-animw0707-batch2907). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2907_animw0707_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs wh_batch2906_run0542_upstream.json (rc=0, same md5) and vs wh_batch2907_dance0705parent_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented, no manifest edits.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2907_animw0707.mts — 2,571 B, 26 lines, md5 10069fbab35f522f7f500e90417a883b, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- DANCE first-resolved, both slots: cmu-dance-lambada, clip_name cmu_55_02_lambada_loop, frames 1-72 (preview 36), preview previews/b2-dance-lambada-36.png, verification verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- RUN first-resolved (corroborates 2906), both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action dance count: 3.
  - index 28 — cmu-dance-lambada — cmu_55_02_lambada_loop — frames 1-72 (preview 36) — previews/b2-dance-lambada-36.png — verified-direct-preview.
  - index 39 — quat-dance — Dance_Loop — frames 0-24 — previews/b3-quat-Dance_Loop.png — verified-direct-preview.
  - index 126 — cj-dance-15-04 — 15_04 dance loop (multi-activity trial, dance window) — frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) — previews/b1073-dance-1504-12800.png — verified-fk-stick-render.
- DANCE family count (action/id/clip_name contains dance): 3 — same three clips as strict.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.

## DANCE eye-check (muse.read, firsthand, 3/3 PASS)
- previews/b2-dance-lambada-36.png — PASS. Grey stick figure in a dance step: arms wide (one raised overhead diagonally, one extended sideways), legs in a stepping pose with one foot lifted, torso upright. Dance pose, not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS with the manifest's own caveat: mid-frame alone reads as a standing step (arms slightly out, mid-stride), so verified across the arc — 0.25 (previews/b3-quat2-Dance_Loop-0_25.png, 389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed) and 0.75 (previews/b3-quat2-Dance_Loop-0_75.png, 389,479 B, md5 1019c8997737a573ecf24fa0a8632601) show the opposite stepping beats of the loop. Gold mannequin, dance loop, not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render (front x-y + side z-y panels, no Blender) of the 15_04 dance window at source frame 12800: arms raised above head height, legs in a stepping split. Dance-window pose, not T-pose, not broken. 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Eye-check: strict 3/3 PASS = 100%; family 3/3 PASS = 100%.

## Landed-file verification (firsthand)
- Previous batch: BATCH-2906-RUN-LAND-SUMMARY.md — 5,411 B, 57 lines, md5 644f71682fac794c5a224e9892398c32 (read fully firsthand). It records chain 2905 WALK -> 2906 RUN -> next 2907 DANCE.
- Slot land: BATCH-2907-DANCE-LAND-SUMMARY.md — 7,548 B, 80 lines, md5 11e5e43ac088d9379fc0042dda6fafad (read in full this run; landed by worker run0547 at 13:08 UTC during this run). Every value in it matches this run's independent measurements: upstream md5 624099ffcbf609e540dd7239aad7c87d (62/62 unchanged), loader 128 clips / 88/88 both slots / DANCE 3 strict + 3 family / pending 3 / retarget 128/128, eye-check sizes + md5s identical, manifest md5s identical, Pages 404, open PRs 14 incl. #428 + #429 pending Mars. This run claims no duplicate land.

## Manifest integrity (unchanged, firsthand md5sum)
- wiring-manifest.json — 5fea771be977af36996052af5091355d (158,555 B).
- INVENTORY.md — a34f1491b0711723af27593d4d720659 (64,015 B).
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B).
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35 (318,263 B).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending; blocked on Dorowani/Gabu coordinator items in RETARGET-NOTES.md, incl. spine-collapse ruling + target rig files + bone names).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose) — all closed at full-frame level in batch 8 / by definition; no genuine segment/apex exists to wire.
- Wiring upstream: 62/62 = 100% unchanged (0/62 = 0% changed vs 2906 baseline; nothing new to wire).
- DANCE strict: 3/3 = 100% eye-checked PASS; family 3/3 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-animw0707-a.txt (73 B), lane home worker-probe-animw0707-b.txt (71 B), hidden_files/worker-bulk-animw0707.txt (5,500 B).
- hidden_files/fetch_upstream_2907_animw0707.py (3,054 B), hidden_files/wh_batch2907_animw0707_upstream.json (9,200 B), hidden_files/check_loader_2907_animw0707.mts (2,571 B).
- CHECKONLY-2907-DANCE-animw0707.md in lane home (this file).

Next: 2908 GUARD.
