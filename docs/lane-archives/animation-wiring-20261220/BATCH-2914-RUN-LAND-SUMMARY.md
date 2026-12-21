# BATCH-2914 RUN — LAND SUMMARY

- Batch: 2914 RUN (worker tag run0735w)
- Date: 2026-12-05 07:35 CST autonomous-continue run
- Verdict: LANDED (local staging only; no push, no PR, no repo writes, no commits, no deletions, no overwrites)
- Chain: 2913 WALK -> 2914 RUN -> next 2915 DANCE

## Duplicate guard
- BATCH-2914-RUN-LAND-SUMMARY.md did NOT exist at start check and did NOT exist at immediate pre-write re-check (ls exit 2 both times). Write proceeded as a new file only.

## Gate probes (create + append + 5,500 B bulk, all rc=0)
- hidden_files/probe_run0735w_hf_2914.txt — 77 B, md5 87d85b3972ee739ba1c5a83153ca9e92 (create + append verified, tail "probe_run0735w_hf_2914 line2 append tail")
- western-heart-anims/probe_run0735w_lane_2914.txt — 81 B, md5 4224946f6684e757702f62a07ef304d3 (create + append verified, tail "probe_run0735w_lane_2914 line2 append tail")
- hidden_files/bulk_run0735w_2914.txt — 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022
- Gate: PASS. Landing proceeded.

## Upstream fetch (fresh, firsthand)
- Script: hidden_files/fetch_upstream_2914_run0735w.py (dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler)
- Worker upstream: hidden_files/wh_batch2914_run_run0735w_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d
- Parent baseline: hidden_files/wh_batch2914_run0735parent_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d
- Comparison: byte-identical (cmp rc=0) and JSON-equal across all 6 dirs / 62 entries (5+15+2+13+16+11), 0/62 changed. Per-dir: AshLane-prototype public/motion/ual 5=5, cape-jones mocap-cmu 15=15, mocap-sit 2=2, western-heart anims/show/cape-jones 13=13, free-pull-1/cmu-mocap/fighting 16=16, game/assets/anim/oss/community 11=11.
- GitHub me: mhvnsnt id 197314870.
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed (Merge pull request #432).
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155 (Merge pull request #1889).
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; #428/#429 pending Mars.
- gh-pages branch: 404 (Branch not found). Pages API: 404 (Not Found).
- Title files on main: src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, firsthand)
- Script: hidden_files/check_loader_2914_run0735w.mts (imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts; bun 1.4.4)
- Clips: 128. human-player 88/88 actions; human-npc 88/88 actions — matches parent baseline.
- RUN first-resolved (both slots): quat-run, Sprint_Loop, frames 0-16, preview previews/run.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — matches parent baseline.
- WALK corroboration (both slots): quat-walk, Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview — matches.
- Strict run count 2: index 2 quat-run (0-16, previews/run.png); index 116 cj-run-02-03 (1-174, previews/b5-run-0203-88-side.png) — matches parent baseline.
- Family run count 2: indices 2 (quat-run) and 116 (cj-run-02-03) — same set as strict.
- pending_not_wired 3: intro (reason 1,687 chars), attack-kick (from 143_24) (reason 1,227 chars), A_TPose (reason 143 chars) — matches.
- Retarget pending: 128/128 — matches.

## Eye-checks (muse.read, firsthand; size+md5 verified before read)
- previews/run.png — 375,270 B, md5 448f38ba530accb837cbf80d920beece. PASS. Orange 3D mannequin in a sprint/run pose: torso leaned forward, one leg planted extended down-forward, the other leg bent up behind, arms bent and pumping, head forward. Clearly a run pose, NOT a T-pose.
- previews/b5-run-0203-88-side.png — 332,679 B, md5 f181f997392b69949674b4c00ca00eec. PASS. Grey side-view stick figure mid-run stride: legs split wide (front leg reaching down, back leg trailing bent), arms bent pumping. Clearly a run stride from the side, NOT a T-pose.
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. PASS (walk corroboration). Orange 3D mannequin mid-stride on a grey floor: one leg forward and planted, the other trailing with toe off, arms hanging/swinging at the sides, head up. Clearly a walk pose, NOT a T-pose.
- Eye-check result: 3/3 PASS.

## Manifest integrity (firsthand md5s, no edits made)
- wiring-manifest.json — 158,555 B, md5 5fea771be977af36996052af5091355d — matches expected 5fea771b.
- INVENTORY.md — 64,015 B, md5 a34f1491b0711723af27593d4d720659 — matches expected a34f1491.
- wiring-loader.ts — 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — matches expected e0f9940c.
- retarget-manifest.json — 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35 — matches expected 1ed2f6bc.

## Pages / PR status (firsthand)
- Pages URL curl (https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/): HTTP 404, title "Site not found · GitHub Pages", body 9,115 B. No live Pages build; no playable/deployable claim made.
- Open PRs 14 as listed above; #428/#429 pending Mars. No PRs opened, merged, or touched by this run.

## Counts (firsthand, before this land write)
- Lane entries: 4,484
- BATCH-*.md: 2,799
- BATCH-*-LAND-SUMMARY.md: 367 (368 after this file)
- Previous batch BATCH-2913-WALK-LAND-SUMMARY.md: 7,803 B, 89 lines, md5 57ca486b54c43f99ae059c890ec0ebcb
- btime 1796471031; disk 76% used, 37G avail

## Owed counts (with percentages and counts behind them)
- RUN slot wiring: 2/2 strict run clips verified-direct-preview = 100% (quat-run, cj-run-02-03).
- Run-family wiring: 2/2 family clips verified-direct-preview = 100% (indices 2, 116).
- Eye-checks this batch: 3/3 PASS = 100%.
- Upstream drift: 0/62 entries changed = 0% drift (62/62 identical).
- Retarget: 0/128 clips retargeted = 0% done; 128/128 pending (all retarget_status "pending"). Still owed in full; nothing in this run claims retarget progress.
- pending_not_wired: 3 actions still unwired (intro, attack-kick from 143_24, A_TPose) — unchanged, reasons intact in manifest.
- Pages: 0 live builds (404) = 0% deployed via Pages; not claimed otherwise.
- PRs pending Mars: 2/14 open PRs (#428, #429) held for Mars; untouched by this run.

## New files created by this run
- hidden_files/probe_run0735w_hf_2914.txt (77 B)
- western-heart-anims/probe_run0735w_lane_2914.txt (81 B)
- hidden_files/bulk_run0735w_2914.txt (5,500 B)
- hidden_files/fetch_upstream_2914_run0735w.py (3,264 B)
- hidden_files/wh_batch2914_run_run0735w_upstream.json (9,200 B)
- hidden_files/check_loader_2914_run0735w.mts (2,380 B)
- western-heart-anims/BATCH-2914-RUN-LAND-SUMMARY.md (this file)

## Mismatches vs parent expectations
- None. Upstream byte-identical to parent baseline (0/62 changed); loader, manifest, eye-checks all match parent baseline values.

## Next
- 2915 DANCE (chain continues). No held Mars-only decisions taken in this run. No playable/deployable claim. Local staging only.
