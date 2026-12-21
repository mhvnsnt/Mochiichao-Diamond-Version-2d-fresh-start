# BATCH-2846 RUN LAND SUMMARY

- Batch: 2846 RUN
- Run: run0250 (worker series), autonomous-continue, 2026-12-05 02:45 CST scheduled; worker executed 2026-12-05 02:47 CST
- Verdict: LANDED (verification batch only — no manifest change, no new wiring, no repo writes)
- Chain: 2845 WALK -> 2846 RUN -> next 2847 DANCE
- Scope: local staging only, ~/workspace/mochiichao-work/western-heart-anims/ and ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/
- Playable/deployable NOT claimed. No held confirmation items decided.

## 1. Duplicate guard

- `ls BATCH-2846*` in lane home: no match ("No such file or directory"). No pre-existing BATCH-2846 RUN land file. Proceeded; nothing overwritten.

## 2. Gate probes (worker-distinct run0250, create + append, rc=0, tails verified)

- hidden_files/worker-probe-2846-run0250-a.txt: 70 B, md5 0b5094772c1be5c29cb4fab5ffb11dbe, create rc=0, append rc=0, tail "worker-probe-2846-run0250-a append" verified.
- lane home worker-probe-2846-run0250-b.txt: 70 B, md5 83e13d0947e608d359574a6b97d1d2ab, create rc=0, append rc=0, tail verified.
- /tmp/worker-probe-2846-run0250-c.txt: 70 B, md5 43dad31c092fef21e59fcdadd73d6908, create rc=0, append rc=0, tail verified.
- ~/worker-probe-2846-run0250-d.txt: 70 B, md5 bb029b97ff3174fac7488289d5bffa28, create rc=0, append rc=0, tail verified.
- hidden_files/worker-bulk-2846-run0250.txt: exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- Gate: 5/5 probes passed (100%, 5/5). No EDQUOT, no errors.

## 3. Fresh upstream (own script, fresh JSON, no copy-back)

- Script: hidden_files/fetch_upstream_2846_run0250_worker.py (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com, redirects disabled; same 6 dirs as prior runs; written fresh by this worker).
- Output: hidden_files/wh_batch2846_run0250_worker_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Baseline: hidden_files/wh_batch2846_run0245_parent_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d (re-verified firsthand; matches expected baseline md5).
- Byte compare: `cmp` rc=0 — byte-for-byte identical.
- Changed: 0/62 = 0% changed. Per-dir counts (baseline = new, all equal): mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 62 entries, 6 dirs.
- Nothing wired. No upstream change to act on.

## 4. Previous batch re-verification

- BATCH-2845-WALK-LAND-SUMMARY.md: 7,530 B, 96 lines, md5 270271582896f43cf6998bcbbe0ba9b4 (measured firsthand this run).

## 5. Manifest / INVENTORY / loader re-verification (read-only, untouched)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- No writes to any of the four this run.

## 6. Loader check (own .mts, bun)

- Script: hidden_files/wh_batch2846_run0250_worker_loader_check.mts (imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts, absolute paths, full sweep + RUN filter; written fresh by this worker).
- Log: hidden_files/wh_batch2846_run0250_worker_loader_check.log, 823 B, md5 a1fa5b729aee016bddc5c352223f7592. Bun exit code 0.
- Results (from log, verified firsthand):
  - Clips total: 128.
  - human-player resolve: 88/88 = 100%.
  - human-npc resolve: 88/88 = 100%.
  - RUN first-resolved, human-player: quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png.
  - RUN first-resolved, human-npc: quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png.
  - Strict action=="run" clips: 2 total.
    - index 2: quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | chars ["human-player","human-npc"].
    - index 116: cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png | chars ["human-player","human-npc"].
  - Pending checks: intro => null, reason present; attack-kick (from 143_24) => null, reason present; A_TPose => null, reason present. 3/3 correctly pending.
  - Retarget counts: pending=128 (128/128 = 100% pending, 0 retargeted yet).
  - pending_not_wired count: 3.

## 7. RUN eye-check (viewed firsthand with muse.read)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece. Saw: orange/brown mannequin figure in a forward-leaning sprint stride on a grey floor, one leg extended forward at toe-off, the other trailing bent behind, arms pumped in opposition. Reads as run/sprint. PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Saw: grey stick-skeleton side view, wide split stride with one leg forward and one back, arms bent and pumping. Reads as run. PASS.
- Eye-check: 2/2 = 100% PASS.

## 8. Repo state (fresh API + curl, own calls)

- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, date 2026-12-05T03:07:36Z, message "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, date 2026-12-05T02:59:21Z, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- fresh-start open PRs: 14, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 still open (pending Mars).
- gh-pages branch: not found (HTTP 404 from API).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, title "Site not found · GitHub Pages" (curl rc=0, 9,115 B body). Pages still down; playable/deployable NOT claimed.

## 9. Counts before / after

- Before this land file (measured 2026-12-05 02:48 CST, after gate probes): BATCH-*.md 2,731; *-LAND-SUMMARY.md 299; lane files 5,400.
- After this land file: see final report / run log (land file adds +1 to each of BATCH-*.md, *-LAND-SUMMARY.md, and lane files: expected 2,732 / 300 / 5,401 — verified after write).

## 10. Owed (percentages with counts)

- Batch chain: 2845 WALK landed (prior), 2846 RUN landed this run, next 2847 DANCE — 0/1 = 0% done for the DANCE slot (not started).
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Strict run clips verified: 2/2 = 100% (loader + eye-check).
- Upstream drift: 0/62 = 0% changed (nothing to wire).
- pending_not_wired: 3 remain (intro, attack-kick from 143_24, A_TPose) — 125/128 clips wired = 97.7% (3/128 = 2.3% pending).
- Retarget: 0/128 retargeted = 0% (128/128 pending) — unchanged, no retarget work in scope this run.
- Pages: HTTP 404 — deploy 0% (no live build claimed).

## 11. Guardrails

- Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites of existing files.
- Manifest / INVENTORY / loader read-only; not modified.
- CMU/open or Quaternius CC0 motion only. No Pokemon/Sonic proprietary files pulled.
- No held confirmation items decided. Playable/deployable NOT claimed.
