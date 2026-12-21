# CHECKONLY-2875-DANCE — animation-wiring-continue corroboration (animwchk)

Date: 2026-12-05 04:57 CST scheduled run (job mochiichao-animation-wiring-continue)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
CORROBORATED (check-only, no duplicate land). Batch 2875 DANCE was landed during this run by concurrent autonomous-continue worker run0417 (BATCH-2875-DANCE-LAND-SUMMARY.md, 6,813 B, 79 lines, md5 4447414092a05c5c304a2b7f7c5835ff — read in full firsthand). This run did NOT write a BATCH-2875 file, did NOT overwrite anything, and made no manifest/loader changes. All checks below are this run's own firsthand work and independently match the land record. No new unwired CANDIDATE batch exists: upstream unchanged, nothing pulled, nothing newly wired. Local staging only; no push/PR/repo writes/git commits/deletions.

Chain: 2874 RUN -> 2875 DANCE (landed by run0417) -> next 2876 GUARD (BATCH-2876 absent at check time).

## Gate probes (this run, all rc=0)
- hidden_files/animw2875chk-a.txt — create + append, 44 B, md5 f7b4d96f4679adbc3ad11538a75530b5.
- lane home animw2875chk-b.txt — create + append, 44 B, md5 9be6e5ba8648e737a227b1db7762145c.
- hidden_files/animw2875chk-bulk.txt — 5,499 B bulk, md5 f707fb104e384c1d3f5fa0ae773cb31a.
- Tails verified. Home disk 150G total / 37G avail (76% used); /tmp 5% used. No EDQUOT/ENOSPC. Gate PASS.
- Connector proof: github_api.py me -> login mhvnsnt (id 197314870), rc=0.

## Fresh upstream (this run's own fetch)
- Script: hidden_files/fetch_upstream_2875_animwchk_worker.py — 3,054 B, md5 cf0a541136e6c0286e30d39e77ffdb47 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled), rc=0.
- Output: hidden_files/wh_batch2875_animwchk_worker_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11).
- cmp vs parent baseline wh_batch2875_run0455_parent_fresh_upstream.json: IDENTICAL. cmp vs run0417 worker output: IDENTICAL. Changed 0/62 = 0 pct; 62/62 = 100 pct unchanged. Nothing to pull.
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432). Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. #428/#429 pending Mars.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, PR #1889).

## Loader check (this run, bun rc=0)
- Script: hidden_files/check_loader_2875_animwchk_worker.mts — 2,825 B, md5 cb47b02b040782a48f3abfc7f78605af.
- Log: hidden_files/wh_batch2875_animwchk_worker_loader_check.log — 3,986 B, md5 41fd552f466eb9d5e5eef4007a80bbe9.
- Total clips: 128. human-player resolved 88/88 = 100 pct; human-npc resolved 88/88 = 100 pct.
- DANCE first-resolved both slots: cmu-dance-lambada, cmu_55_02_lambada_loop, frames 1-72 (preview 36), previews/b2-dance-lambada-36.png, verified-direct-preview, path staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Strict dance: 3 (index 28 cmu-dance-lambada 1-72; index 39 quat-dance Dance_Loop 0-24; index 126 cj-dance-15-04 12625-13100). Family (action/id/clip_name contains dance): 3, no extra variants.
- pending_not_wired: 3 (intro reason_len 1687; attack-kick (from 143_24) reason_len 1227; A_TPose reason_len 143). Retarget pending 128/128.

## DANCE eye-check (this run, read tool, firsthand)
- previews/b2-dance-lambada-36.png — PASS. Grey stick skeleton, one arm raised overhead bent, other arm out, torso twisted, one leg bent foot off ground. Not T-pose, not broken. 337,824 B, md5 8605a798974b15b0f1d8233aeb517660.
- previews/b3-quat-Dance_Loop.png — PASS. Orange mannequin, knees soft/bent, fists low at waist, weight shifting. Not T-pose, not broken. 382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8.
- previews/b1073-dance-1504-12800.png — PASS. FK stick render front/side panels, limbs spread, arms raised, legs split. Not T-pose (verified-fk-stick-render class). 58,265 B, md5 07a02d3dcc2744c334f1f20431e937db.
- Eye-check: 3/3 = 100 pct PASS (strict set; run0417 additionally viewed 2 supporting quat2 previews — not re-viewed here, not claimed).

## Pages / manifest integrity
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404, 9,115 B (curl firsthand; saved hidden_files/wh_batch2875_animwchk_worker_pages.html, md5 1eb970ce5a18bec7165f016df8238566). Playable/deployable NOT claimed.
- wiring-manifest.json 5fea771be977af36996052af5091355d; INVENTORY.md a34f1491b0711723af27593d4d720659; wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9; retarget-manifest.json 1ed2f6bc64156d5afc676e660f85bd35 — all unchanged.
- Previous batch BATCH-2874-RUN-LAND-SUMMARY.md — 4,662 B, 73 lines, md5 c3f2481096fe2b4f930414e32b8abbae.
- Counts (firsthand, after 2875 land): lane entries 4,367; BATCH-*.md 2,761; LAND summaries 329; recursive files 5,480.

## Owed (unchanged)
- Retarget: 0/128 = 0 pct (128 pending; blocked on rigging-coordinator target rigs, not attempted by this lane).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose) — deliberate, full-frame proofs in manifest.
- Wiring upstream: 62/62 = 100 pct unchanged; 0 owed from drift.
- Pages 404; PR #428/#429 pending Mars.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2875chk-a.txt (44 B).
- animw2875chk-b.txt in lane home (44 B).
- hidden_files/animw2875chk-bulk.txt (5,499 B).
- hidden_files/fetch_upstream_2875_animwchk_worker.py (3,054 B).
- hidden_files/wh_batch2875_animwchk_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2875_animwchk_worker.mts (2,825 B).
- hidden_files/wh_batch2875_animwchk_worker_loader_check.log (3,986 B).
- hidden_files/wh_batch2875_animwchk_worker_pages.html (9,115 B).
- hidden_files/checkonly-2875-dance-animwchk.md (this file).

Next: 2876 GUARD (owned by autonomous-continue rotation; this job corroborates on its next run).
