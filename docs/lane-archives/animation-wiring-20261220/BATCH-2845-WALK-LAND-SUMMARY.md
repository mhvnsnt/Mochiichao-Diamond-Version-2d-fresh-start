# BATCH-2845 WALK LAND SUMMARY

- Batch: 2845 WALK
- Run: run0245 (worker series), autonomous-continue, 2026-12-05 02:40 CST scheduled; worker executed 2026-12-05 02:42 CST
- Verdict: LANDED (verification batch only — no manifest change, no new wiring, no repo writes)
- Chain: 2844 SIT -> 2845 WALK -> next 2846 RUN
- Scope: local staging only, ~/workspace/mochiichao-work/western-heart-anims/ and ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/
- Playable/deployable NOT claimed. No held confirmation items decided.

## 1. Duplicate guard

- `ls BATCH-2845*` in lane home: no match ("No such file or directory"). No pre-existing BATCH-2845 WALK land file. Proceeded; nothing overwritten.

## 2. Gate probes (worker-distinct, create + append, rc=0, tails verified)

- hidden_files/batch2845-run0245-worker-probe-a.txt: 85 B, md5 aef75497abf2d8f83fa9ceff6eedc33d, create rc=0, append rc=0, tail "batch2845 run0245 worker probe-a line2 append" verified.
- lane home batch2845-run0245-worker-probe-b.txt: 85 B, md5 d5c6e3e8332a55d89574f7dca24c754b, create rc=0, append rc=0, tail verified.
- /tmp/batch2845-run0245-worker-probe-c.txt: 85 B, md5 30958d1ec8871e3b7169b9e5c8ba6d6a, create rc=0, append rc=0, tail verified.
- ~/batch2845-run0245-worker-probe-d.txt: 85 B, md5 e7692334d5f2824c3ad18f2eeda954c4, create rc=0, append rc=0, tail verified.
- hidden_files/batch2845-run0245-worker-bulk.txt: exactly 5,500 B, md5 5fe9b0b8254bfe9081ce81a95df04ff2, rc=0.
- Gate: 5/5 probes passed (100%, 5/5). No EDQUOT, no errors.

## 3. Fresh upstream (own script, fresh JSON, no copy-back)

- Script: hidden_files/fetch_upstream_2845_run0245_worker.py (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com, redirects disabled; same 6 dirs as prior runs).
- Output: hidden_files/wh_batch2845_run0245_worker_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Baseline: hidden_files/wh_batch2840_run0220_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d (re-verified firsthand; matches expected baseline md5).
- Byte compare: `cmp` rc=0, `diff` empty — byte-for-byte identical.
- Changed: 0/62 = 0% changed. Per-dir counts (baseline = new, all equal): mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 62 entries, 6 dirs.
- Nothing wired. No upstream change to act on.

## 4. Previous batch re-verification

- BATCH-2844-SIT-LAND-SUMMARY.md: 8,491 B, 84 lines, md5 3654f513ca1c463344205deabb316245 (measured firsthand this run).

## 5. Manifest / INVENTORY / loader re-verification (read-only, untouched)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- No writes to any of the four this run.

## 6. Loader check (own .mts, bun)

- Script: hidden_files/wh_batch2845_run0245_worker_loader_check.mts (imports loadManifest/playClip/listActions/pendingReason from lane wiring-loader.ts, absolute paths, full sweep + WALK filter; modeled on run0220 check but written fresh).
- Log: hidden_files/wh_batch2845_run0245_worker_loader_check.log, 1,016 B, md5 74d34f4fff7f497e4a755c31df8d8050. Bun exit code 0.
- Results (from log, verified firsthand):
  - Clips total: 128.
  - human-player resolve: 88/88 = 100%.
  - human-npc resolve: 88/88 = 100%.
  - WALK first-resolved, human-player: quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png.
  - WALK first-resolved, human-npc: quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png.
  - Strict action=="walk" clips: 3 total.
    - index 1: quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | chars ["human-player","human-npc"].
    - index 114: cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png | chars ["human-player","human-npc"].
    - index 115: cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png | chars ["human-player","human-npc"].
  - Pending checks: intro => null, reason present; attack-kick (from 143_24) => null, reason present; A_TPose => null, reason present. 3/3 correctly pending.
  - Retarget counts: pending=128 (128/128 = 100% pending, 0 retargeted yet).
  - pending_not_wired count: 3.

## 7. WALK eye-check (viewed firsthand with muse.read)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Saw: orange/brown mannequin figure mid-stride on grey floor, one leg forward planted, other trailing, arms swinging in opposition. Reads as walk. PASS.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784. Saw: grey stick-skeleton side view, legs in split stride (one forward bent, one back), upright torso. Reads as walk cycle mid-stride. PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Saw: grey stick-skeleton side view, legs in split stride, walk pose. PASS.
- Eye-check: 3/3 = 100% PASS.

## 8. Repo state (fresh API + curl, own calls)

- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, date 2026-12-05T03:07:36Z, message "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, date 2026-12-05T02:59:21Z, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- fresh-start open PRs: 14, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 still open (pending Mars).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, title "Site not found · GitHub Pages" (curl rc=0, 9,115 B body). Pages still down; playable/deployable NOT claimed.

## 9. Counts before / after

- Before this land file (measured 2026-12-05 02:42 CST, after gate probes): BATCH-*.md 2,730; *-LAND-SUMMARY.md 298; lane files 4,285.
- After this land file: see final report / run log (land file adds +1 to each of BATCH-*.md, *-LAND-SUMMARY.md, and lane files: expected 2,731 / 299 / 4,286 — verified after write).

## 10. Owed (percentages with counts)

- Batch chain: 2844 SIT landed (prior), 2845 WALK landed this run, next 2846 RUN — 0/1 = 0% done for the RUN slot (not started).
- Loader resolution: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Strict walk clips verified: 3/3 = 100% (loader + eye-check).
- Upstream drift: 0/62 = 0% changed (nothing to wire).
- pending_not_wired: 3 remain (intro, attack-kick from 143_24, A_TPose) — 125/128 clips wired = 97.7% (3/128 = 2.3% pending).
- Retarget: 0/128 retargeted = 0% (128/128 pending) — unchanged, no retarget work in scope this run.
- Pages: HTTP 404 — deploy 0% (no live build claimed).

## 11. Guardrails

- Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites of existing files.
- Manifest / INVENTORY / loader read-only; not modified.
- CMU/open or Quaternius CC0 motion only. No Pokemon/Sonic proprietary files pulled.
- No held confirmation items decided. Playable/deployable NOT claimed.
