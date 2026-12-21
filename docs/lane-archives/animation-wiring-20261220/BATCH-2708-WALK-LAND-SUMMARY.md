# BATCH 2708 WALK — LAND SUMMARY

- **Verdict:** LANDED (WALK slot 2708, animation-wiring lane)
- **Batch:** 2708 WALK
- **Chain:** 2703 GUARD -> 2704 WALK -> 2705 RUN -> 2706 DANCE -> 2707 GUARD -> **2708 WALK** -> 2709 RUN (next)
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating
- **Run time:** 2026-11-28 ~00:30–00:37 CST (2026-11-28 06:30–06:37 UTC), autonomous-continue run scheduled 2026-11-28 00:30:40 CST
- **Worker:** animation-wiring LAND worker (firsthand values only)

## WALK mapping

- Slot 2708 WALK follows 2707 GUARD in the WALK -> RUN -> DANCE -> GUARD rotation; next slot is 2709 RUN.
- WALK slot verified against the previous WALK landing (2704 WALK): same rotation position, same land-file form, no re-land of any earlier WALK.
- WALK family in the manifest (verified firsthand this run, 3 clips with action `walk`): `quat-walk` (Walk_Loop, frames 0-32, verified-direct-preview, previews/walk.png), `cj-walk-02-01` (02_01 (cape-jones motion), frames 1-344, verified-direct-preview, previews/b5-walk-0201-173-side.png), `cj-walk-07-01` (07_01 (cape-jones motion), frames 1-317, verified-direct-preview, previews/b5-walk-0701-159-side.png). Loader resolves `walk` => quat-walk for human-player (see Loader check).
- Eye-check: no new likeness, no Pokemon/Sonic art or code in this land file; the file is a text-only batch record, same as prior WALK landings. Clip-family eye-checks are recorded separately below.
- Upstream showed 0 changed this run (see Upstream re-verification), so this lands as a verification batch with NO manifest change: no file pulled, no clip wired, no new preview rendered.

## Duplicate guard

- Checked lane home `~/workspace/mochiichao-work/western-heart-anims/`, goal hidden_files `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`, `/tmp`, and home root `~/` for `BATCH-2708*` before any write: **none found in any of the four locations**.
- Old probe artifact seen in goal hidden_files (not a land file, left untouched, not deleted): `parent-probe-2708.txt` (72 B, md5 `f38e5108369fb146dd5fc935377a4a9d`, mtime 2026-11-18 06:17:48 UTC, content "[2708] parent probe 2026-11-18 ~00:18 CST event-21 clearance-hold check").
- Re-checked immediately before writing this land file: **still none found** (0 BATCH-2708 matches in lane home, hidden_files, /tmp, or home; `BATCH-2708-WALK-LAND-SUMMARY.md` did not exist).

## Previous batch verified

- `BATCH-2707-GUARD-LAND-SUMMARY.md` present in lane home, firsthand:
  - size: 11,227 B
  - md5: `c3cbcab1a592d2ada22a60fb6ad5ce29`
  - mtime: 2026-11-28 06:28:03 UTC
  - Note: the 2707 file's own self-verification block records its first-write measurements (10,944 B); the values above are the current on-disk measurements including that appended block. 2707 GUARD is NOT re-landed.
- `BATCH-2704-WALK-LAND-SUMMARY.md` (previous WALK) also verified firsthand: 10,787 B, md5 `0428face69f10f5cc5b078c635d727be`, mtime 2026-11-28 06:17:14 UTC. Its self-verification block records first-write measurements (10,504 B).
- Chain confirmed: 2704 WALK -> 2705 RUN -> 2706 DANCE -> 2707 GUARD -> **2708 WALK**.

## Gate probes (series parent-probe-2708-run2708) — FULL-OK, both paths + bulk

- Goal hidden_files `parent-probe-2708-run2708a.txt`: create rc=0, append rc=0, second-append rc=0, size 76 B, md5 `6227d5e16b583e4e62aae386b9c111bc`, tails verified (create + append + second-append lines present).
- `/tmp/parent-probe-2708-run2708b.txt`: create rc=0, append rc=0, second-append rc=0, size 76 B, md5 `6227d5e16b583e4e62aae386b9c111bc`, tails verified (create + append + second-append lines present).
- Goal hidden_files `parent-bulk-2708-run2708.txt`: 5,500 B, md5 `23350b3ee6f02028c2d68babc7aa78b9`, rc=0.
- No collapse, no flap. Both write paths healthy at land time.

## Upstream re-verification (fresh fetch, this session)

- Script: `fetch_upstream_2708_land.py` (new file this run, in lane home, 2,549 B, md5 `e2c14b5dda147797cc6cbb0329c144e5`; adapted from `fetch_upstream_2707_land_worker.py` in goal hidden_files (2,550 B, md5 `fe198c55b7d1ac79a3a6a9d44d9a4375`) — same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials, api.github.com only, no redirects; docstring says 2708 WALK). No earlier upstream JSON copied back — fresh fetch only; the baseline `wh_batch2707_worker_fresh_upstream.json` was used only as the diff baseline, not as this worker's evidence.
- Fresh JSON written to goal hidden_files: `wh_batch2708_worker_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`.
- Baseline `wh_batch2707_worker_fresh_upstream.json` md5 verified firsthand: `624099ffcbf609e540dd7239aad7c87d` (9,200 B) — matches the fresh md5 exactly; `diff` fresh vs baseline rc=0 (identical).
- Result: **6 dirs, 62 entries, 0 changed, identical to 2707 baseline: True (62/62 = 100% current).** Fresh JSON md5 equals baseline md5 exactly. No new candidate file to pull; no file pulled, no clip wired, no manifest change in this run.
- Per-dir entry counts (fresh): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads observed during the same fetch (both unchanged since the 2707 run):
  - `mhvnsnt/western-heart` main: `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a`, 2026-11-27T22:08:24Z, "Merge pull request #1868 from mhvnsnt/fix/pantera-parity-clips-stances-20261127".
  - `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` main: `2f544714362d992a42947d9c76692859148ce281`, 2026-11-27T16:06:59Z, "Merge pull request #431 from mhvnsnt/grok/pull-in-first-law-20261127".

## Manifest + draft-loader verification (fresh, this session)

- `wiring-manifest.json` firsthand: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged this run — no new clip to wire). Counts: **128 clips wired; 88 distinct actions resolvable per slot (loader listActions); manifest action_vocabulary list 84 words; pending_not_wired 3 entries** (intro; attack-kick (from 143_24); A_TPose — all closed by full-frame proof in batch 8 / bind-pose, no genuine new source in the fresh upstream fetch, so none is wired and no segment is invented).
- Integrity firsthand: every clip's staged file exists (**0 missing / 128** by staged_path, 128/128 = 100% present), every referenced preview PNG exists (**0 missing**, 128/128 = 100% present), staged files on disk **58 files, 115,629,453 bytes** (staging 41 files / 69,784,272 + staging-cape-jones 15 files / 37,930,757 + staging-ual2 2 files / 7,914,424), previews on disk **209 PNGs**. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: **0/128 = 0% retargeted** (all `retarget_status: pending` — retarget pass remains blocked on the Dorowani/Gabu coordinator items in RETARGET-NOTES.md; not attempted, `sprites-bake/rigged/` not read or touched).
- Loader check (new file this run): `wh_batch2708_land_loader_check.mts` (1,070 B, md5 `fb95ebdaffb9d72897e40b6c88d8aa12`, in lane home) run with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2708_land_loader_check.log` in goal hidden_files (4,668 B, md5 `0cee89a6edde451f8557a89048f6e420`), rc=0. Result: **FULL SWEEP PASS — every listed action resolves for both human-player and human-npc (88/88 = 100% per slot)**; spot-checks walk/run/dance/guard/guard-sword/idle/sit/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; `walk` => quat-walk (Walk_Loop, frames 0-32, verified-direct-preview, previews/walk.png); pending intro / attack-kick (from 143_24) / A_TPose each return null with a manifest reason.
- Wiring completeness with counts: pull/wire scope **128 clips wired, 3 pending entries unwired by proof** (intro has no genuine segment in any staged file; 143_24 has no clean kick apex; A_TPose is a bind pose, not a clip) — there is no unwired candidate file left to pull in the 6 watched dirs (62/62 = 100% upstream entries already accounted for). Stage 2 pull/wire is therefore complete except the retarget pass (0/128 = 0%) and a later PR decision, both outside this lane's local-staging limits.

## Eye-check — WALK family frames (firsthand, this session)

All three WALK-family frames below were opened and viewed firsthand in this run:

- Quaternius glTF (verified-direct-preview): `previews/walk.png` (quat-walk, Walk_Loop, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`) — gold mannequin with white joint spheres in three-quarter view, mid-stride: one foot forward and planted flat, the other leg trailing in toe-off with heel raised, arms relaxed at the sides, upright torso. Reads clearly as walking. PASS.
- CMU BVH side view (verified-direct-preview): `previews/b5-walk-0201-173-side.png` (cj-walk-02-01, frame 173, 319,455 B, md5 `c467137825e49f00278b72c3183fd784`) — grey stick figure in strict profile, upright torso, one leg extended forward-down toward the ground, the other bent and trailing behind, arms hanging at the sides. Mid-stride walk. PASS.
- CMU BVH side view (verified-direct-preview): `previews/b5-walk-0701-159-side.png` (cj-walk-07-01, frame 159, 325,027 B, md5 `1f582443b0547a2d1665bd8c46e70c28`) — grey stick figure in profile with staggered legs: forward leg bent at the knee and off the ground in swing phase, trailing leg extended behind. Mid-stride walk. PASS.

No new preview was rendered in this run (no new clip to verify). No Tekken-derived or unclear-origin material was pulled, wired, or staged for any public push; all wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## System state at land time

- Boot btime (read from /proc/stat firsthand): `1795842768` = 2026-11-27 23:12:48 CST (2026-11-28 05:12:48 UTC). Same boot as the 2703/2704/2705/2706/2707 runs. Clearance gate met firsthand by this worker's own probes above (creates + appends rc=0, both paths, plus 5,500 B bulk).
- Disk free: /home/hatch 36G free of 150G (76% used); /tmp 512M, 4% used (496M avail).
- No repo touched, no PR opened, no push, no work-clone git changes, no `src/assets/` changes, no Netlify change, no deletions, no overwrites in this run. Local staging only, per hard limits.

## Lane-home BATCH total after landing

- BATCH-* files in lane home before landing: 2,577 (2,572 BATCH-*-SUMMARY.md + 5 other BATCH-*.md files); this land file makes **2,578** (2,573 BATCH-*-SUMMARY.md).

## Next batch

- **2709 RUN** — next in rotation after this WALK landing. If the fresh upstream fetch again shows 0 changed, land as a verification batch with no manifest change; if a new candidate file appears, pull it (motion/index only, under 30 MB), wire it into the manifest + loader, and eye-check one frame before landing.

## Self-verification (measured after initial write, before this block)

- As first written: 10,975 B, md5 `9ecd91ad396b7ccc615bac382715ec46`. (A file cannot contain its own final md5; this block's own bytes change it — the values above are the verified first-write measurements.)
