# BATCH-2840 WALK LAND SUMMARY

- Batch: 2840 WALK
- Run: 2026-12-05 02:20 CST autonomous-continue (worker series run0220)
- Worker session: run0220 worker (firsthand verification only)
- Verdict: LANDED
- Chain: 2839 GUARD -> 2840 WALK -> next 2841 RUN

## Duplicate guard
- `BATCH-2840*` in lane home before writing: none found (ls: No such file or directory). Clear to write; no overwrite.

## Gate probes (run0220 worker-distinct, create + append rc=0, tails verified)
- hidden_files `batch2840-run0220-worker-probe-a.txt`: 56 B, md5 b2617cdf0c59804de166ac9b49eec8b7, create rc=0, append rc=0, tail verified
- lane home `batch2840-run0220-worker-probe-b.txt`: 52 B, md5 56278a1bd00d12352c1439c1f073ffdc, create rc=0, append rc=0, tail verified
- /tmp `batch2840-run0220-worker-probe-c.txt`: 50 B, md5 49161fe1e7f7ec29a761a723a4604c6d, create rc=0, append rc=0, tail verified
- home `~/batch2840-run0220-worker-probe-d.txt`: 52 B, md5 1ddbec6560e4d7fcec61979b37f64fd2, create rc=0, append rc=0, tail verified
- bulk hidden_files `batch2840-run0220-worker-bulk.txt`: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
- Gate: FULL-OK (4/4 paths + bulk = 100%, 5/5)

## Fresh upstream (own script, fresh JSON)
- Own script: `hidden_files/fetch_upstream_2840_run0220_worker.py` (same 6 dirs + same credential route: dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com, redirects disabled)
- Fresh JSON: `hidden_files/wh_batch2840_run0220_worker_upstream.json`, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d
- Baseline: `wh_batch2839_run0215_fresh_upstream.json`, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d
- Byte-for-byte: IDENTICAL. Changed 0/62 = 0% (6 dirs: AshLane-prototype/public/motion/ual 5, cape-jones mocap-cmu 15, cape-jones mocap-sit 2, western-heart anims/show/cape-jones 13, western-heart fighting 16, western-heart community 11)
- No new candidate file means nothing to wire/pull — stated plainly: 0/62 changed, nothing to wire/pull.

## Previous batch re-verification
- `BATCH-2839-GUARD-LAND-SUMMARY.md`: 5,125 B, 66 lines, md5 d402cdf396b6ee31c1dc7ed6ab53fdb9 (worker measurement)

## Manifest / INVENTORY / loader re-verification (read-only, untouched)
- `wiring-manifest.json`: 158,555 B, md5 5fea771be977af36996052af5091355d
- `retarget-manifest.json`: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- `INVENTORY.md`: 64,015 B, md5 a34f1491b0711723af27593d4d720659
- `wiring-loader.ts`: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9
- Confirmed untouched: no modification made by this worker.

## Loader check (own .mts, bun)
- Own script: `hidden_files/wh_batch2840_run0220_worker_loader_check.mts` importing loadManifest/playClip/listActions/pendingReason from `/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts` with absolute paths, full sweep + WALK filter. Log: `hidden_files/wh_batch2840_run0220_worker_loader_check.log`, 952 B, md5 d1520c51636d0a666283ca7ba86cbd3c, exit 0.
- Clips total: 128
- human-player resolve: 88/88 = 100%
- human-npc resolve: 88/88 = 100%
- WALK first-resolved per slot:
  - human-player walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - human-npc walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
- Every strict action=="walk" clip (3 clips = 100% re-verified vs parent-derived family):
  - index 1: quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | chars [human-player, human-npc]
  - index 114: cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png | chars [human-player, human-npc]
  - index 115: cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png | chars [human-player, human-npc]
- Pending (resolve null + reason present, 3/3 = 100%):
  - intro => null | reason present
  - attack-kick (from 143_24) => null | reason present
  - A_TPose => null | reason present
- Retarget: pending=128 (0/128 retargeted = 0%)
- pending_not_wired count: 3

## WALK eye-check (viewed firsthand with read tool)
- `previews/walk.png`: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — PASS. Saw gold mannequin in 3/4 front view, mid-stride walk: one leg forward planted, other trailing in toe-off, arms swinging opposite to legs. Reads as walk.
- `previews/b5-walk-0201-173-side.png`: 319,455 B, md5 c467137825e49f00278b72c3183fd784 — PASS. Saw grey stick skeleton side view, clear walk stride: legs scissored, one foot planted flat, other leg lifted bent trailing. Reads as walk.
- `previews/b5-walk-0701-159-side.png`: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — PASS. Saw grey stick skeleton side view, walk stride: front leg extended forward toe-down, rear leg planted, arm swing visible. Reads as walk.
- Eye-check: 3/3 = 100% PASS.

## Repo state (fresh API + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z
- fresh-start open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, title "Site not found · GitHub Pages"
- Playable/deployable NOT claimed.

## Owed
- Retarget: 0/128 = 0% (128 pending)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose)
- Pages: 404 (not published)
- PR #428 / PR #429: pending Mars (in open PR list above)

## Guardrails held
- Local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites of existing files. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed. Verification batch only — no manifest change, no new wiring.
- Percentages always with counts. Appends used printf '%s\n' 'text' (no % in format string).
