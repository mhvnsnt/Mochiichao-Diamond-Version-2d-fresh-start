# BATCH-2913 WALK — LAND SUMMARY

- Batch: 2913 WALK (worker tag run0730w)
- Date: 2026-12-05 07:30 CST autonomous-continue run
- Verdict: LANDED (local staging only; no push, no PR, no repo writes, no commits, no deletions, no overwrites)
- Chain: 2912 GUARD -> 2913 WALK -> next 2914 RUN

## Duplicate guard
- BATCH-2913-WALK-LAND-SUMMARY.md did NOT exist at start check and did NOT exist at immediate pre-write re-check (ls exit 2 both times). Write proceeded as a new file only.

## Gate probes (create + append + 5,500 B bulk, all rc=0)
- hidden_files/probe_run0730w_hf_2913.txt — 35 B, md5 bfeb8140c90303269b47af4f90d3deef (create + append verified)
- western-heart-anims/probe_run0730w_lh_2913.txt — 35 B, md5 3921029c7bdb4ba84f4081c127cab2fd (create + append verified)
- hidden_files/bulk_run0730w_2913.txt — 5,500 B, md5 4d7369bf5176fd1ae39bb78d2f56c7e7
- Gate: PASS. Landing proceeded.

## Upstream fetch (fresh, firsthand)
- Script: hidden_files/fetch_upstream_2913_run0730w.py (dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler)
- Worker upstream: hidden_files/wh_batch2913_walk_run0730w_upstream.json — 9,201 B, md5 1ea8d959c27b0edbaf17a813a3bd5603
- Parent baseline: hidden_files/wh_batch2913_walk0730parent_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d
- Comparison: content identical across all 6 dirs / 62 entries (5+15+2+13+16+11), 0/62 changed. Byte-level cmp differs only by a single trailing newline (worker file 9,201 B vs parent 9,200 B; cmp reports EOF on parent after byte 9200). No entry-level diff.
- GitHub me: mhvnsnt id 197314870 — matches parent expectation.
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed (Merge pull request #432) — matches.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155 (Merge pull request #1889) — matches.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; #428/#429 pending Mars — matches.
- gh-pages branch: 404 (Branch not found) — matches.
- Pages API: 404 (Not Found) — matches.
- Title files on main: src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6 — both match.
- Extra dump: hidden_files/wh_batch2913_walk_run0730w_extra.json

## Loader check (bun, firsthand)
- Script: hidden_files/check_loader_2913_run0730w.mts (imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts; bun 1.4.4)
- Clips: 128. human-player 88/88 actions; human-npc 88/88 actions — matches.
- WALK first-resolved (both slots): quat-walk, Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview — matches.
- Strict walk count 3: index 1 quat-walk (0-32, previews/walk.png); index 114 cj-walk-02-01 (1-344, previews/b5-walk-0201-173-side.png); index 115 cj-walk-07-01 (1-317, previews/b5-walk-0701-159-side.png) — matches.
- Family walk count 7: indices 1 (quat-walk), 37 (quat-crouch-walk, crouch-walk, 0-48), 72 (quat-walk-formal, walk-formal, 0-32), 109 (ual2-walk-carry, walk-carry, 0-48), 113 (ual2-walk-zombie, walk-zombie, 0-32), 114 (cj-walk-02-01), 115 (cj-walk-07-01) — matches.
- GUARD corroboration: cmu-guard-13-17, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verified-direct-preview — matches.
- pending_not_wired 3: intro (reason 1,687 chars), attack-kick (from 143_24) (reason 1,227 chars), A_TPose (reason 143 chars) — matches.
- Retarget pending: 128/128 — matches.

## Eye-checks (muse.read, firsthand; size+md5 verified before read)
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. PASS. Orange 3D mannequin mid-stride on a grey floor: one leg forward and planted, the other trailing with toe off, arms hanging/swinging at the sides, head up. Clearly a walk pose, NOT a T-pose.
- previews/b5-walk-0201-173-side.png — 319,455 B, md5 c467137825e49f00278b72c3183fd784. PASS. Grey side-view stick figure in a split stride: front leg reaching down to the ground, back leg bent and trailing behind, arms hanging down. Clearly a walk stride from the side, NOT a T-pose.
- previews/b5-walk-0701-159-side.png — 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. PASS. Grey side-view stick figure mid-stride: one leg bent at the knee stepping forward, the other extended behind, arms down at the sides. Clearly a walk pose, NOT a T-pose.
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. PASS (guard corroboration). Grey stick figure with feet planted apart, both fists raised in front of the face/chest, torso upright. Clearly a guard stance, NOT a T-pose.
- Eye-check result: 4/4 PASS.

## Manifest integrity (firsthand md5s, no edits made)
- wiring-manifest.json — 158,555 B, md5 5fea771be977af36996052af5091355d — matches.
- INVENTORY.md — 64,015 B, md5 a34f1491b0711723af27593d4d720659 — matches.
- wiring-loader.ts — 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — matches.
- retarget-manifest.json — 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35 — matches.

## Pages / PR status (firsthand)
- Pages URL curl (https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/): HTTP 404, title "Site not found · GitHub Pages", body 9,115 B — matches parent expectation. No live Pages build; no playable/deployable claim made.
- Open PRs 14 as listed above; #428/#429 pending Mars. No PRs opened, merged, or touched by this run.

## Counts (firsthand, before this land write)
- Lane entries: 4,481 (parent expectation 4,480; +1 is this run's own probe_run0730w_lh_2913.txt, created by the gate step before counting)
- BATCH-*.md: 2,798 — matches.
- BATCH-*-LAND-SUMMARY.md: 366 — matches (367 after this file).
- Previous batch BATCH-2912-GUARD-LAND-SUMMARY.md: 8,494 B, 86 lines, md5 2e0f30c1a0e7da0f2d1d02177b7726e7 — matches.
- btime 1796471031; disk 76% used, 37G avail — matches.

## Owed counts (with percentages and counts behind them)
- WALK slot wiring: 3/3 strict walk clips verified-direct-preview = 100% (quat-walk, cj-walk-02-01, cj-walk-07-01).
- Walk-family wiring: 7/7 family clips verified-direct-preview = 100% (indices 1, 37, 72, 109, 113, 114, 115).
- Eye-checks this batch: 4/4 PASS = 100%.
- Upstream drift: 0/62 entries changed = 0% drift (62/62 identical in content).
- Retarget: 0/128 clips retargeted = 0% done; 128/128 pending (all retarget_status "pending", target WH-Canonical-22). Still owed in full; nothing in this run claims retarget progress.
- pending_not_wired: 3 actions still unwired (intro, attack-kick from 143_24, A_TPose) — unchanged, reasons intact in manifest.
- Pages: 0 live builds (404) = 0% deployed via Pages; not claimed otherwise.
- PRs pending Mars: 2/14 open PRs (#428, #429) held for Mars; untouched by this run.

## New files created by this run
- hidden_files/probe_run0730w_hf_2913.txt (35 B)
- western-heart-anims/probe_run0730w_lh_2913.txt (35 B)
- hidden_files/bulk_run0730w_2913.txt (5,500 B)
- hidden_files/fetch_upstream_2913_run0730w.py
- hidden_files/wh_batch2913_walk_run0730w_upstream.json (9,201 B)
- hidden_files/wh_batch2913_walk_run0730w_extra.json
- hidden_files/check_loader_2913_run0730w.mts
- western-heart-anims/BATCH-2913-WALK-LAND-SUMMARY.md (this file)

## Mismatches vs parent expectations
- None substantive. Two noted deltas, both explained: (1) worker upstream file is 9,201 B vs parent 9,200 B — single trailing newline only, 0/62 entries changed; (2) lane entry count 4,481 vs expected 4,480 — this run's own gate probe file in lane home accounts for the +1.

## Next
- 2914 RUN (chain continues). No held Mars-only decisions taken in this run. No playable/deployable claim.
