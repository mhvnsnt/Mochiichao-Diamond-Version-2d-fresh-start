# BATCH 2716 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2716 WALK
- Run: 2026-11-28 01:10 CST autonomous-continue (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2715 GUARD landed; this 2716 WALK; next 2717 RUN.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2716/run2716-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2716* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2716* file existed (ls rc=2, No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH count before this land file: 2585 (BATCH-*.md). After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files parent-probe-2716-run2716a.txt: create rc=0, append1 rc=0, append2 rc=0; 76 B, md5 0c98a7430533e2c7a7b372ded41ac25d; tail verified (create/append1/append2 lines).
- /tmp parent-probe-2716-run2716b.txt: create rc=0, append1 rc=0, append2 rc=0; 76 B, md5 ee8d81d1f639e8f9d5137a875477a439; tail verified.
- hidden_files parent-bulk-2716-run2716.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (both paths writable, appends and bulk landed).

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2715-GUARD-LAND-SUMMARY.md: 8,817 B, md5 fd7eefb46b09d900a2cb7e319f9b63fc, 89 lines, mtime 2026-11-28 07:08:10 UTC.
- BATCH-2714-DANCE-LAND-SUMMARY.md: 7,739 B, md5 f56fe750302989c2deec58ce812ea269, 72 lines, mtime 2026-11-28 07:07:25 UTC.
- BATCH-2712-WALK-LAND-SUMMARY.md (previous WALK): 10,252 B, md5 fb3521a894adfc16373598cb1ad2184a, 89 lines, mtime 2026-11-28 06:57:38 UTC.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2716_land.py (2,542 B, md5 52098d8d421e45888092c5ba9b08de47) adapted from fetch_upstream_2715_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2716 WALK, dest wh_batch2716_worker_fresh_upstream.json.
- Ran it fresh, rc=0. Output wh_batch2716_worker_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2715 baseline (wh_batch2715_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical), diff empty. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages "Site not found"), curl rc=0. Saved /tmp/pages2716-run2716.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- Clips wired: 128. Distinct actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action).
- Retarget: 0/128 = 0% (retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Loader check: created wh_batch2716_land_loader_check.mts (1,117 B, md5 8d902df80758bc3aa6f4e63d782fa546, adapted from 2715) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2716_land_loader_check.log: 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Walk resolution: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png. Walk family: walk-formal => quat-walk-formal (0-32), walk-carry => ual2-walk-carry (0-48), walk-zombie => ual2-walk-zombie (0-32). Manifest walk clips: quat-walk, cj-walk-02-01 (frames 1-344), cj-walk-07-01 (frames 1-317), plus walk-formal/walk-carry/walk-zombie.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest. No segment invented.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784. Shows a grey stick-skeleton in side view, mid-stride walk pose (legs split, one foot planted, one lifting, torso upright). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Shows a grey stick-skeleton in side view, mid-stride walk pose (forward leg bent, rear leg trailing). PASS.
- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Shows an orange 3/4 mannequin mid-step walk pose (one foot forward, arms in swing). PASS.
- Eye-check: 3/3 PASS.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json untouched (upstream 0 changed, so verification-batch land with NO manifest change per task step 8).
- New files this run: parent-probe-2716-run2716a.txt, parent-probe-2716-run2716b.txt, parent-bulk-2716-run2716.txt, fetch_upstream_2716_land.py, wh_batch2716_worker_fresh_upstream.json, wh_batch2716_land_loader_check.mts, wh_batch2716_land_loader_check.log, /tmp/pages2716-run2716.html, and this land file.

## Next

- Next batch: 2717 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0%; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 7135 B
- First-write md5: 293eb68c7d8219c58da64e12cb383e95
- Lane-home BATCH count before: 2585
- Lane-home BATCH count after (with this file): 2586
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
