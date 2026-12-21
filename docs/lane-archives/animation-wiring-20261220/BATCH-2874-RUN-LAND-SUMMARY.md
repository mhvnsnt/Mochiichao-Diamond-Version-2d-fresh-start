# BATCH-2874 RUN LAND SUMMARY — worker run0412

Date: 2026-12-05 04:50 CST autonomous-continue run
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename.

## Duplicate guard + chain
- BATCH-2874-RUN-LAND-SUMMARY.md did not exist before this run (verified firsthand). Not a duplicate.
- Previous batch verified firsthand: BATCH-2873-WALK-LAND-SUMMARY.md — 6,819 B, 93 lines, md5 e104ab19c4868210d90437adce742967.
- Chain: 2873 WALK -> 2874 RUN -> next 2875 DANCE.

## Gate probes (all rc=0)
- hidden_files/animw2874w0412a.txt — create + append, 46 B, md5 9d40436e5acb9548c377d4ceb7a487f8.
- lane home animw2874w0412b.txt — create + append, 46 B, md5 e99dc0e1f87d349569c7c555d23710a5.
- hidden_files/animw2874w0412bulk.txt — 5,500 B bulk, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2874_run0412_worker.py (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, hosts [api.github.com], redirects disabled).
- Worker output: hidden_files/wh_batch2874_run0412_worker_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11).
- Parent baseline: hidden_files/wh_batch2874_run0450_parent_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d, 62 entries.
- Comparison firsthand: changed count 0, JSON identical. Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2874_run0412_worker.mts, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88.
- human-npc actions resolved: 88/88.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- Run family count (action contains run): 2 (same two clips; re-derived firsthand, matches parent-derived family).
- pending_not_wired: 3 entries.
  - intro — no intro-distinct segment (no bow, walk-in, or taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## RUN eye-check (read tool, firsthand)
- previews/run.png — PASS. Orange mannequin in a clear sprint pose: forward lean, one leg planted, trailing leg bent, arms pumped. Not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick skeleton, side view, running stride: legs split front/back, arms bent in run swing. Not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS.

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432).
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155.

## Manifest integrity (unchanged at start and end)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0 pct (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100 pct (0 changed vs parent baseline; nothing new to wire).

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2874w0412a.txt (46 B).
- animw2874w0412b.txt in lane home (46 B).
- hidden_files/animw2874w0412bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2874_run0412_worker.py.
- hidden_files/wh_batch2874_run0412_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2874_run0412_worker.mts.
- BATCH-2874-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2875 DANCE.
