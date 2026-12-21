# BATCH 2709 RUN — LAND SUMMARY

- **Verdict:** LANDED (RUN slot 2709, animation-wiring lane)
- **Batch:** 2709 RUN
- **Chain:** 2703 GUARD -> 2704 WALK -> 2705 RUN -> 2706 DANCE -> 2707 GUARD -> 2708 WALK -> **2709 RUN** -> 2710 DANCE (next)
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating
- **Run time:** 2026-11-28 ~00:41–00:45 CST (2026-11-28 06:41–06:45 UTC), autonomous-continue run scheduled 2026-11-28 00:40:40 CST
- **Worker:** animation-wiring LAND worker (firsthand values only)

## RUN mapping

- Slot 2709 RUN follows 2708 WALK in the WALK -> RUN -> DANCE -> GUARD rotation; next slot is 2710 DANCE.
- RUN slot verified against the previous RUN landing (2705 RUN): same rotation position, same land-file form, no re-land of any earlier RUN.
- RUN family in the manifest (verified firsthand this run, 2 clips with action `run`): `quat-run` (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png), `cj-run-02-03` (02_03 (cape-jones motion), frames 1-174, verified-direct-preview, previews/b5-run-0203-88-side.png), plus `quat-jog` (Jog_Fwd_Loop, frames 0-22, verified-direct-preview, previews/b3-quat-Jog_Fwd_Loop.png) as the adjacent jog word. Loader resolves `run` => quat-run for human-player (see Loader check).
- Eye-check: no new likeness, no Pokemon/Sonic art or code in this land file; the file is a text-only batch record, same as prior RUN landings. Clip-family eye-checks are recorded separately below.
- Upstream showed 0 changed this run (see Upstream re-verification), so this lands as a verification batch with NO manifest change: no file pulled, no clip wired, no new preview rendered.

## Duplicate guard

- Checked lane home `~/workspace/mochiichao-work/western-heart-anims/`, goal hidden_files `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`, `/tmp`, and home root `~/` for `BATCH-2709*` before any write: **none found in any of the four locations**.
- Old probe artifact seen in goal hidden_files (not a land file, left untouched, not deleted): `parent-probe-2709.txt` (63 B, md5 `b999573f9eb1d47a7501a7e7d429fd99`, mtime 2026-11-18 06:24:07 UTC, content "[2709] parent probe 2026-11-18 ~00:24 CST clearance-hold check").
- Re-checked immediately before writing this land file: **still none found** (0 BATCH-2709 matches in lane home, hidden_files, /tmp, or home; `BATCH-2709-RUN-LAND-SUMMARY.md` did not exist).

## Previous batch verified

- `BATCH-2708-WALK-LAND-SUMMARY.md` present in lane home, firsthand:
  - size: 11,258 B
  - md5: `50e7942f78fae1d97625866b4d553c27`
  - mtime: 2026-11-28 06:39:42 UTC
  - Note: the 2708 file's own self-verification block records its first-write measurements (10,975 B); the values above are the current on-disk measurements including that appended block. 2708 WALK is NOT re-landed.
- `BATCH-2705-RUN-LAND-SUMMARY.md` (previous RUN) also verified firsthand: 10,743 B, md5 `c71b7daf8016b4c58f3e75818b038b48`, mtime 2026-11-28 06:18:53 UTC. Its self-verification block records first-write measurements (10,460 B).
- Chain confirmed: 2704 WALK -> 2705 RUN -> 2706 DANCE -> 2707 GUARD -> 2708 WALK -> **2709 RUN**.

## Gate probes (series parent-probe-2709-run2709) — FULL-OK, both paths + bulk

- Goal hidden_files `parent-probe-2709-run2709a.txt`: create rc=0, append rc=0, second-append rc=0, size 52 B, md5 `c44f4eb92a68b8e8721990a5ec98d0fb`, tails verified (create + append-1 + append-2 lines present).
- `/tmp/parent-probe-2709-run2709b.txt`: create rc=0, append rc=0, second-append rc=0, size 52 B, md5 `af49020fe83847ab3351238c4c291664`, tails verified (create + append-1 + append-2 lines present).
- Goal hidden_files `parent-bulk-2709-run2709.txt`: 5,500 B, md5 `aea4136523edd9484b1cd6bf5f95a022`, rc=0.
- No collapse, no flap. Both write paths healthy at land time.

## Upstream re-verification (fresh fetch, this session)

- Script: `fetch_upstream_2709_land.py` (new file this run, in lane home, 2,541 B, md5 `b50e6c033104184834cd349208dab1a6`; adapted from `fetch_upstream_2708_land.py` in lane home (2,549 B, md5 `e2c14b5dda147797cc6cbb0329c144e5`) — same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials, api.github.com only, no redirects; docstring says 2709 RUN). No earlier upstream JSON copied back — fresh fetch only; the baseline `wh_batch2708_worker_fresh_upstream.json` was used only as the diff baseline, not as this worker's evidence.
- Fresh JSON written to goal hidden_files: `wh_batch2709_worker_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`.
- Baseline `wh_batch2708_worker_fresh_upstream.json` md5 verified firsthand: `624099ffcbf609e540dd7239aad7c87d` (9,200 B) — matches the fresh md5 exactly; `diff` fresh vs baseline rc=0 (identical).
- Result: **6 dirs, 62 entries, 0 changed, identical to 2708 baseline: True (62/62 = 100% current).** Fresh JSON md5 equals baseline md5 exactly. No new candidate file to pull; no file pulled, no clip wired, no manifest change in this run.
- Per-dir entry counts (fresh): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads observed during the same fetch (both unchanged since the 2708 run):
  - `mhvnsnt/western-heart` main: `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a`, 2026-11-27T22:08:24Z, "Merge pull request #1868 from mhvnsnt/fix/pantera-parity-clips-stances-20261127".
  - `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` main: `2f544714362d992a42947d9c76692859148ce281`, 2026-11-27T16:06:59Z, "Merge pull request #431 from mhvnsnt/grok/pull-in-first-law-20261127".

## Manifest + draft-loader verification (fresh, this session)

- `wiring-manifest.json` firsthand: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged this run — no new clip to wire). Counts: **128 clips wired; 88 distinct actions resolvable per slot (loader listActions); manifest action_vocabulary list 84 words; pending_not_wired 3 entries** (intro; attack-kick (from 143_24); A_TPose — all closed by full-frame proof in batch 8 / bind-pose, no genuine new source in the fresh upstream fetch, so none is wired and no segment is invented).
- Integrity firsthand: every clip's staged file exists (**0 missing / 128** by staged_path, 128/128 = 100% present), every referenced preview PNG exists (**0 missing**, 128/128 = 100% present), staged files on disk **58 files, 115,629,453 bytes** (staging 41 files / 69,784,272 + staging-cape-jones 15 files / 37,930,757 + staging-ual2 2 files / 7,914,424), previews on disk **209 PNGs**. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: **0/128 = 0% retargeted** (all `retarget_status: pending` — retarget pass remains blocked on the Dorowani/Gabu coordinator items in RETARGET-NOTES.md; not attempted, `sprites-bake/rigged/` not read or touched).
- Loader check (new file this run): `wh_batch2709_land_loader_check.mts` (1,069 B, md5 `8095b58580460bc6745c793745a41cd4`, in lane home) run with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2709_land_loader_check.log` in goal hidden_files (4,668 B, md5 `b7c3e99540de193fae2a6abcb0b24530`), rc=0. Result: **FULL SWEEP PASS — every listed action resolves for both human-player and human-npc (88/88 = 100% per slot)**; spot-checks run/walk/dance/guard/guard-sword/idle/sit/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; `run` => quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png); pending intro / attack-kick (from 143_24) / A_TPose each return null with a manifest reason.
- Wiring completeness with counts: pull/wire scope **128 clips wired, 3 pending entries unwired by proof** (intro has no genuine segment in any staged file; 143_24 has no clean kick apex; A_TPose is a bind pose, not a clip) — there is no unwired candidate file left to pull in the 6 watched dirs (62/62 = 100% upstream entries already accounted for). Stage 2 pull/wire is therefore complete except the retarget pass (0/128 = 0%) and a later PR decision, both outside this lane's local-staging limits.

## Eye-check — RUN family frames (firsthand, this session)

All RUN-family frames below were opened and viewed firsthand in this run:

- Quaternius glTF (verified-direct-preview): `previews/run.png` (quat-run, Sprint_Loop, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`) — gold mannequin with white joint spheres in three-quarter view, forward-leaning sprint stride: one leg forward and planted, the other trailing bent behind with toe-off, arms bent and pumping at the sides, torso leaning into the run. Reads clearly as running/sprinting. PASS.
- CMU BVH side view (verified-direct-preview): `previews/b5-run-0203-88-side.png` (cj-run-02-03, frame 88, 332,679 B, md5 `f181f997392b69949674b4c00ca00eec`) — grey stick figure in strict profile, legs split in a wide run stride (front leg extended forward-down, rear leg trailing extended behind), arms bent in a pumping pose, torso upright-to-leaning. Mid-stride run. PASS.
- Adjacent jog word (verified-direct-preview): `previews/b3-quat-Jog_Fwd_Loop.png` (quat-jog, Jog_Fwd_Loop, 375,217 B, md5 `21f7f64b657adb00ff037103f3517723`) — gold mannequin in three-quarter view, jogging stride with forward lean, one leg forward planted, the other trailing bent behind, arms bent and pumping. Distinct jog read, adjacent to run. PASS.

No new preview was rendered in this run (no new clip to verify). No Tekken-derived or unclear-origin material was pulled, wired, or staged for any public push; all wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## System state at land time

- Boot btime (read from /proc/stat firsthand): `1795842768` = 2026-11-27 23:12:48 CST (2026-11-28 05:12:48 UTC). Same boot as the 2704/2705/2706/2707/2708 runs. Clearance gate met firsthand by this worker's own probes above (creates + appends rc=0, both paths, plus 5,500 B bulk).
- Disk free: /home/hatch 36G free of 150G (76% used); /tmp 512M, 4% used (495M avail).
- No repo touched, no PR opened, no push, no work-clone git changes, no `src/assets/` changes, no Netlify change, no deletions, no overwrites in this run. Local staging only, per hard limits.

## Lane-home BATCH total after landing

- BATCH-* files in lane home before landing: 2,578 (2,573 BATCH-*-SUMMARY.md + 5 other BATCH-*.md files); this land file makes **2,579** (2,574 BATCH-*-SUMMARY.md).

## Next batch

- **2710 DANCE** — next in rotation after this RUN landing. If the fresh upstream fetch again shows 0 changed, land as a verification batch with no manifest change; if a new candidate file appears, pull it (motion/index only, under 30 MB), wire it into the manifest + loader, and eye-check one frame before landing.

## Self-verification (measured after initial write, before this block)

- As first written: 11,038 B, md5 `c7bccd6aa68f036ce088983394490ca3`. (A file cannot contain its own final md5; this block's own bytes change it — the values above are the verified first-write measurements.)
