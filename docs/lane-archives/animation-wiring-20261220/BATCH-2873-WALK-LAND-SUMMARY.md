# BATCH-2873 WALK — LAND SUMMARY

- Verdict: **LANDED (local staging only)** — no push / PR / repo writes / git commits / deletions / overwrites.
- Run: autonomous-continue 2026-12-05 04:45 CST (worker series run0407), executed firsthand by worker session.
- Chain: **2872 GUARD -> 2873 WALK -> next 2874 RUN**.
- Lane home: `~/workspace/mochiichao-work/western-heart-anims/`
- Duplicate guard: `BATCH-2873-WALK-LAND-SUMMARY.md` did not exist before this write (checked firsthand). This file is new.
- Untouched (verified md5 unchanged, see below): `wiring-manifest.json`, `INVENTORY.md`, `wiring-loader.ts`, `retarget-manifest.json`.

## 1. Gate probes (create + append, all rc=0, no EDQUOT/ENOSPC)

| Probe | Path | Size | md5 |
|---|---|---|---|
| a | `hidden_files/worker-probe-run0407-a.txt` | 51 B | `b22de015d8d43c16b9b65a8369e083b9` |
| b | lane `worker-probe-run0407-b.txt` | 51 B | `b732da5127e880ac5b14088b693dcef5` |
| c | `/tmp/worker-probe-run0407-c.txt` | 51 B | `1c8cd0d0ef274d813b2acc086a1d96a1` |
| d | `~/worker-probe-run0407-d.txt` | 51 B | `51c1768b914f248798492db84a2add28` |
| bulk | `hidden_files/worker-bulk-run0407.txt` | 5,500 B | `4d7369bf5176fd1ae39bb78d2f56c7e7` |

All tails verified (line1 + appended line2). Home disk 150G total / 37G avail (76% used); /tmp 4% used. Gate PASS — land proceeded.

## 2. GitHub access

`python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me` -> login `mhvnsnt` (id 197314870). Access proven firsthand.

## 3. Fresh upstream (worker-owned fetch, run0407)

- Script: `hidden_files/fetch_upstream_2873_run0407_worker.py` (dynamic_credentials `add_surrogate_to_request`, custom.github-api, api.github.com only, redirects disabled).
- Output: `hidden_files/wh_batch2873_run0407_worker_upstream.json` — md5 `624099ffcbf609e540dd7239aad7c87d`.
- 6 dirs / 62 entries: AshLane-prototype `public/motion/ual` 5; cape-jones `3d-assets/animation/mocap-cmu` 15; cape-jones `3d-assets/animation/mocap-sit` 2; western-heart `anims/show/cape-jones` 13; western-heart `assets/free-pull-1/cmu-mocap/fighting` 16; western-heart `game/assets/anim/oss/community` 11.
- `cmp` vs parent `hidden_files/wh_batch2873_run0445_parent_fresh_upstream.json` (md5 `624099ffcbf609e540dd7239aad7c87d`): **IDENTICAL, changed count 0**. No genuinely new upstream candidate — nothing new pulled, nothing new wired.

### Repo state (fresh, same script)

- western-heart main: `39c142e5add6e38fc4afa3833681181f5ea13155` (2026-12-05T03:07:36Z, PR #1889 workshop/studio).
- fresh-start main: `4d43886e6b0122c8160409a41c6a2b096ec63fed` (2026-12-05T02:59:21Z, PR #432 workshop/studio).
- fresh-start open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. #428 = "Docs: sourcing rule (Mars, 2026-11-19)"; #429 = "Docs: pre-made parts first rule (Mars, 2026-11-20)" — both still pending Mars.
- gh-pages branch: HTTP 404 (absent).
- Title files on main: `src/lib/titleCardEffects.ts` 200, 13,998 B, sha `e7ff877d4321daf2152a374a29913bd537868f34`; `docs/title-backgrounds-layer-map.md` 200, 13,164 B, sha `436868255a28e4fc26e5801f82d2cc774d4969a6`.

## 4. Loader check (worker script, wiring-loader.ts logic replicated)

- Script: `hidden_files/wh_batch2873_run0407_worker_loader_check.py`; log: `hidden_files/wh_batch2873_run0407_worker_loader_check.log` (2,612 B, 29 lines, md5 `253961c9e88087277b714ab8096e4fb6`).
- Total clips: **128**. Actions resolved: human-player **88/88**, human-npc **88/88**.
- WALK first-resolved (both slots): `quat-walk`, clip `Walk_Loop`, frames 0-32, verified-direct-preview, preview `previews/walk.png`.
- Strict walk (`action == walk`): **3** — index 1 `quat-walk` Walk_Loop 0-32; index 114 `cj-walk-02-01` 1-344; index 115 `cj-walk-07-01` 1-317. All verified-direct-preview.
- Walk family (action/id/clip_name contains "walk"): **7** — strict 3 + index 37 `quat-crouch-walk` (crouch-walk), index 72 `quat-walk-formal` (walk-formal), index 109 `ual2-walk-carry` (walk-carry), index 113 `ual2-walk-zombie` (walk-zombie).
- Pending not wired: **3** — `intro` (no intro-distinct segment in 13_17), `attack-kick (from 143_24)` (knee raise, no clean kick apex), `A_TPose` (bind pose, not a clip).
- Retarget pending: **128/128** (all `retarget_status: pending`).

## 5. WALK eye-check (previews read firsthand)

| Clip | Preview | Size / md5 | Verdict |
|---|---|---|---|
| `quat-walk` Walk_Loop | `previews/walk.png` | 378,836 B / `2cadfb9aca0e68e8d3acdf7b2654cd9b` | **PASS** — mannequin mid-stride, one leg forward / one back, arm swing; reads as a walk. |
| `cj-walk-02-01` | `previews/b5-walk-0201-173-side.png` | 319,455 B / `c467137825e49f00278b72c3183fd784` | **PASS** — side stick skeleton in split-leg stride; reads as a walk. |
| `cj-walk-07-01` | `previews/b5-walk-0701-159-side.png` | 325,027 B / `1f582443b0547a2d1665bd8c46e70c28` | **PASS** — side stick skeleton in split-leg stride; reads as a walk. |

Eye-check: **3/3 PASS**.

## 6. Pages check

- `curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/` -> **HTTP 404**, 9,115 B, `text/html; charset=utf-8`, title "Site not found · GitHub Pages".
- Saved: `hidden_files/wh_batch2873_run0407_worker_pages.html` (md5 `1eb970ce5a18bec7165f016df8238566`).
- Consistent with gh-pages branch 404. **Not claimed playable/deployable.**

## 7. Previous batch + manifest integrity

- `BATCH-2872-GUARD-LAND-SUMMARY.md`: 9,132 B, 86 lines, md5 `567bf45db29d878037f4f2c640bdc61a` — matches parent record.
- Manifest md5s unchanged: wiring-manifest `5fea771be977af36996052af5091355d`; INVENTORY `a34f1491b0711723af27593d4d720659`; wiring-loader `e0f9940cc2ec8c0958dcc8f4378d37a9`; retarget-manifest `1ed2f6bc64156d5afc676e660f85bd35`.

## 8. Counts

| Count | Before probes | Before land (after probe b) | After land |
|---|---|---|---|
| Lane-home entries | 4,357 | 4,358 | 4,359 |
| `BATCH-*.md` | 2,758 | 2,758 | 2,759 |
| `*LAND*` | 326 | 326 | 327 |
| Recursive files | 5,470 | 5,471 | 5,472 |

## 9. Owed / held (unchanged, nothing decided here)

- Retarget: 0/128 done (128/128 pending).
- Pending not wired: 3 (intro, attack-kick from 143_24, A_TPose) — reasons in manifest, not re-litigated.
- Pages: 404 (no gh-pages branch) — rebuild still owed via clean-clone route.
- PR #428 + PR #429: still pending Mars.
- No held confirmation items decided in this run. No new files pulled (upstream changed count 0).

## 10. Next

Next batch: **2874 RUN** (chain continues 2873 WALK -> 2874 RUN).

> Count note (added at re-read): after this land, lane-home entries measured 4,360 and recursive files 5,473 — one more than the run0407-only delta above (4,359 / 5,472) because a concurrent probe `worker-probe-animw2873-b.txt` (68 B, 10:47) landed in the lane during this run. BATCH 2,759 and LAND 327 are unaffected.
