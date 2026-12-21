# BATCH 2701 RUN — LAND SUMMARY

- **Verdict:** LANDED (RUN slot 2701, animation-wiring lane)
- **Batch:** 2701 RUN
- **Chain:** 2693 RUN -> 2694 DANCE -> 2695 GUARD -> 2696 WALK -> 2697 RUN -> 2698 DANCE -> 2699 GUARD -> 2700 WALK -> **2701 RUN** -> 2702 DANCE (next)
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating
- **Run time:** 2026-11-28 ~00:05–00:07 CST (2026-11-28 06:05–06:07 UTC), autonomous-continue run scheduled 2026-11-28 00:05 CST
- **Worker:** animation-wiring LAND worker (firsthand values only)

## RUN mapping

- Slot 2701 RUN follows 2700 WALK in the WALK -> RUN -> DANCE -> GUARD rotation; next slot is 2702 DANCE.
- RUN slot verified against the previous RUN landing (2697 RUN): same rotation position, same land-file form, no re-land of any earlier RUN.
- RUN family in the manifest (verified firsthand this run, 2 clips with action `run`): `quat-run` (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png), `cj-run-02-03` (02_03 (cape-jones motion), frames 1-174, verified-direct-preview, previews/b5-run-0203-88-side.png), plus `quat-jog` (Jog_Fwd_Loop, frames 0-22, verified-direct-preview, previews/b3-quat-Jog_Fwd_Loop.png) as the adjacent jog word. Loader resolves `run` => quat-run for human-player (see Loader check).
- Eye-check: no new likeness, no Pokemon/Sonic art or code in this land file; the file is a text-only batch record, same as prior RUN landings. Clip-family eye-checks are recorded separately below.

## Duplicate guard

- Checked lane home `~/workspace/mochiichao-work/western-heart-anims/`, goal hidden_files `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`, `/tmp`, and home root `~/` for `BATCH-2701*` before any write: **none found in any of the four locations** (only unrelated Nov 23 parent-probe-2701 files, which are not BATCH files).
- Re-checked immediately before writing this land file: **still none found** (0 BATCH-2701 matches in lane home, hidden_files, /tmp, or home; `BATCH-2701-RUN-LAND-SUMMARY.md` did not exist).

## Previous batch verified

- `BATCH-2700-WALK-LAND-SUMMARY.md` present in lane home, firsthand:
  - size: 10,922 B
  - md5: `ece473a308352f35ccdf87bdfc1ee4c0`
  - mtime: 2026-11-28 06:02:59 UTC
  - Note: the 2700 file's own self-verification block records its first-write measurements (10,640 B); the values above are the current on-disk measurements including that appended block. 2700 WALK is NOT re-landed.
- `BATCH-2697-RUN-LAND-SUMMARY.md` (previous RUN) also verified firsthand: 10,773 B, md5 `5f89f86886da3132d8d06459a6938571`, mtime 2026-11-28 05:50:26 UTC.
- Chain confirmed: 2697 RUN -> 2698 DANCE -> 2699 GUARD -> 2700 WALK -> **2701 RUN**.

## Parent gate probes — observed firsthand for run 0005

- Goal hidden_files `parent-probe-0005a.txt`: present, 59 B, md5 `0a0d3a7e3e151b1ea53868b88440a1af`, tails verified firsthand (create + append lines present).
- Home root `~/parent-probe-0005b.txt`: present, 59 B, md5 `fc4e50d39bc39c15691746fafe25570f`, tails verified firsthand (create + append lines present).
- Goal hidden_files `parent-bulk-0005.txt`: present, 5,500 B, md5 `23350b3ee6f02028c2d68babc7aa78b9`.
- Parent boot btime claim 1795842768 verified firsthand from /proc/stat (see System state). All parent claims for this run match firsthand observation; no mismatch found.

## Gate probes (series parent-probe-2701-run2701) — FULL-OK, both paths + bulk

- Goal hidden_files `parent-probe-2701-run2701a.txt`: create rc=0, append rc=0, size 86 B, md5 `eb4af96058282e3195dc2ee4e1635710`, tails verified (create + append-ok + second-append-check lines present, 06:06 UTC).
- `/tmp/parent-probe-2701-run2701b.txt`: create rc=0, append rc=0, size 86 B, md5 `876db9e564b134ed04049a1cf3cf9937`, tails verified (create + append-ok + second-append-check lines present, 06:06 UTC).
- Goal hidden_files `parent-bulk-2701-run2701.txt`: 5,500 B, md5 `23350b3ee6f02028c2d68babc7aa78b9`, rc=0.
- No collapse, no flap. Both write paths healthy at land time.

## Upstream re-verification (fresh fetch, this session)

- Script: `fetch_upstream_2701_land_worker.py` (new file this run, in goal hidden_files, 2,541 B, md5 `328bbf7da347cffd14faf858036a8e16`; adapted from `fetch_upstream_2700_land_worker.py` — same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials, api.github.com only, no redirects; docstring says 2701 RUN). No earlier upstream JSON copied back — fresh fetch only; the parent's baseline `wh_batch2700_land_fresh_upstream.json` was used only as the diff baseline, not as this worker's evidence.
- Fresh JSON written to goal hidden_files: `wh_batch2701_worker_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`.
- Baseline `wh_batch2700_land_fresh_upstream.json` md5 verified firsthand: `624099ffcbf609e540dd7239aad7c87d` (9,200 B) — matches the fresh md5 exactly; `diff` fresh vs baseline rc=0 (identical).
- Result: **6 dirs, 62 entries, 0 changed, identical to 2700 baseline: True (62/62 = 100% current).** Fresh JSON md5 equals baseline md5 exactly. No new candidate file to pull; no file pulled, no clip wired, no manifest change in this run.
- Per-dir entry counts (fresh): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads observed during the same fetch (both unchanged since the 2700 run):
  - `mhvnsnt/western-heart` main: `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a`, 2026-11-27T22:08:24Z, "Merge pull request #1868 from mhvnsnt/fix/pantera-parity-clips-stances-20261127".
  - `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` main: `2f544714362d992a42947d9c76692859148ce281`, 2026-11-27T16:06:59Z, "Merge pull request #431 from mhvnsnt/grok/pull-in-first-law-20261127".

## Manifest + draft-loader verification (fresh, this session)

- `wiring-manifest.json` firsthand: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged this run — no new clip to wire). Counts: **128 clips wired; 88 distinct actions resolvable per slot (loader listActions); manifest action_vocabulary list 84 words; pending_not_wired 3 entries** (intro; attack-kick (from 143_24); A_TPose — all closed by full-frame proof in batch 8 / bind-pose, no genuine new source in the fresh upstream fetch, so none is wired and no segment is invented).
- Integrity firsthand: every clip's staged file exists (**0 missing / 128** by staged_path, 128/128 = 100% present), every referenced preview PNG exists (**0 missing**), staged files on disk **58 files, 115,629,453 bytes** (staging 69,784,272 + staging-cape-jones 37,930,757 + staging-ual2 7,914,424), previews on disk **209 PNGs**. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: **0/128 = 0% retargeted** (all `retarget_status: pending` — retarget pass remains blocked on the Dorowani/Gabu coordinator items in RETARGET-NOTES.md; not attempted, `sprites-bake/rigged/` not read or touched).
- Loader check (new file this run): `wh_batch2701_land_loader_check.mts` (1,055 B, md5 `ca20f4ddf45b5bda291030b86f49a5f3`, in lane home) run with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2701_land_loader_check.log` in goal hidden_files (4,547 B, md5 `91390135699985c535ca7c9750fa0c5c`), rc=0. Result: **FULL SWEEP PASS — every listed action resolves for both human-player and human-npc (88/88 = 100% per slot)**; spot-checks run/walk/idle/sit/guard/dance/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; `run` => quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png); pending intro / attack-kick (from 143_24) / A_TPose each return null with a manifest reason.
- Wiring completeness with counts: pull/wire scope **128 clips wired, 3 pending entries unwired by proof** (intro has no genuine segment in any staged file; 143_24 has no clean kick apex; A_TPose is a bind pose, not a clip) — there is no unwired candidate file left to pull in the 6 watched dirs (62/62 = 100% upstream entries already accounted for). Stage 2 pull/wire is therefore complete except the retarget pass (0/128 = 0%) and a later PR decision, both outside this lane's local-staging limits.

## Eye-check — RUN family frames (firsthand, this session)

All RUN-family frames below were opened and viewed firsthand in this run:

- Quaternius glTF (verified-direct-preview): `previews/run.png` (quat-run, Sprint_Loop, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`) — gold mannequin in a forward-leaning sprint stride, one leg forward and planted, the other trailing bent behind, arms bent and pumping. Reads clearly as running/sprinting. PASS.
- CMU BVH side view (verified-direct-preview): `previews/b5-run-0203-88-side.png` (cj-run-02-03, frame 88, 332,679 B, md5 `f181f997392b69949674b4c00ca00eec`) — grey stick figure in profile, legs split in a wide run stride, arms bent in a pumping pose, upright-to-leaning torso. Mid-stride run. PASS.
- Adjacent jog word (verified-direct-preview): `previews/b3-quat-Jog_Fwd_Loop.png` (quat-jog, Jog_Fwd_Loop, 375,217 B, md5 `21f7f64b657adb00ff037103f3517723`) — gold mannequin jogging stride, forward lean, one leg back, arms pumping. Distinct jog read, adjacent to run. PASS.

No new preview was rendered in this run (no new clip to verify). No Tekken-derived or unclear-origin material was pulled, wired, or staged for any public push; all wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## System state at land time

- Boot btime (read from /proc/stat firsthand): `1795842768` = 2026-11-27 23:12:48 CST (2026-11-28 05:12:48 UTC). Same boot as the 2696/2697/2698/2699/2700 runs. Clearance gate met firsthand by this worker's own probes above (creates + appends rc=0, both paths, plus 5,500 B bulk).
- Disk free: /home/hatch 36G free of 150G (76% used); /tmp 512M, 2% used.
- No repo touched, no PR opened, no push, no work-clone git changes, no `src/assets/` changes, no Netlify change, no deletions, no overwrites in this run. Local staging only, per hard limits.

## Lane-home BATCH total after landing

- BATCH-* files in lane home before landing: 2,570 (2,565 BATCH-*-SUMMARY.md + 5 other BATCH-* files); this land file makes **2,571** (2,566 BATCH-*-SUMMARY.md).

## Next batch

- **2702 DANCE** — next in rotation after this RUN landing. If the fresh upstream fetch again shows 0 changed, land as a verification batch with no manifest change; if a new candidate file appears, pull it (motion/index only, under 30 MB), wire it into the manifest + loader, and eye-check one frame before landing.

## Self-verification (measured after initial write, before this block)

- As first written: 10,869 B, md5 `5c31b807efa64a8f26d63f39d47e2d86`. (A file cannot contain its own final md5; this block's own bytes change it — the values above are the verified first-write measurements.)
