# BATCH 2697 RUN — LAND SUMMARY

- **Verdict:** LANDED (RUN slot 2697, animation-wiring lane)
- **Batch:** 2697 RUN
- **Chain:** 2692 WALK -> 2693 RUN -> 2694 DANCE -> 2695 GUARD -> 2696 WALK -> **2697 RUN** -> 2698 DANCE (next)
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating
- **Run time:** 2026-11-27 ~23:47–23:50 CST (2026-11-28 05:47–05:50 UTC)
- **Worker:** animation-wiring LAND worker (firsthand values only)

## RUN mapping

- Slot 2697 RUN follows 2696 WALK in the WALK -> RUN -> DANCE -> GUARD rotation; next slot is 2698 DANCE.
- RUN slot verified against the previous RUN landing (2693 RUN): same rotation position, same land-file form, no re-land of any earlier RUN.
- RUN family in the manifest (verified firsthand this run): `quat-run` (Sprint_Loop, verified-direct-preview, previews/run.png), `cj-run-02-03` (02_03 cape-jones motion, verified-direct-preview, previews/b5-run-0203-88-side.png), plus `quat-jog` (Jog_Fwd_Loop) as the adjacent jog word. Loader resolves `run` => quat-run for human-player (see Loader check).
- Eye-check: no new likeness, no Pokemon/Sonic art or code in this land file; the file is a text-only batch record, same as prior RUN landings. Clip-family eye-checks are recorded separately below.

## Duplicate guard

- Checked lane home `~/workspace/mochiichao-work/western-heart-anims/`, goal hidden_files `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`, `/tmp`, and home root `~/` for `BATCH-2697*` before any write: **none found in any of the four locations**.
- Re-checked immediately before writing this land file: **still none found** (0 BATCH-2697 matches in lane home, hidden_files, /tmp, or home; `BATCH-2697-RUN-LAND-SUMMARY.md` did not exist).

## Previous batch verified

- `BATCH-2696-WALK-LAND-SUMMARY.md` present in lane home, firsthand:
  - size: 6,241 B
  - md5: `23c72d433500624dc543b86fdf89a8f8`
  - mtime: 2026-11-28 05:47:42 UTC
  - Note: the 2696 file's own self-verification block records its first-write measurements (5,959 B); the values above are the current on-disk measurements including that appended block. 2696 WALK is NOT re-landed.
- `BATCH-2693-RUN-LAND-SUMMARY.md` (previous RUN) also verified firsthand: 5,823 B, md5 `c59ef7d5a47ebc8846b4aa949b396e37`, mtime 2026-11-24 22:15:37 UTC.
- Chain confirmed: 2695 GUARD -> 2696 WALK -> **2697 RUN**.

## Parent gate probes — none observed for 2697

- No `parent-probe-*2697*` files from a parent were present in goal hidden_files, lane home, or `/tmp` at land time (only this worker's own 2347-run2697 probes below, plus the earlier 2345-series probes for the 2696 run). Recorded as observed firsthand; no parent probe is claimed.

## Gate probes (series parent-probe-2347-run2697) — FULL-OK, both paths + bulk

- Goal hidden_files `parent-probe-2347-run2697a.txt`: create rc=0, append rc=0, size 108 B, md5 `9a1ff8f9f22c9d15eb3200560415f8da`, tails verified (create + append lines present, 05:48 UTC).
- `/tmp/parent-probe-2347-run2697b.txt`: create rc=0, append rc=0, size 108 B, md5 `9a1ff8f9f22c9d15eb3200560415f8da` (same md5 as the a-probe, same content), tails verified (05:48 UTC).
- Goal hidden_files `parent-bulk-2697.txt`: 5,500 B, md5 `aea4136523edd9484b1cd6bf5f95a022`, rc=0.
- No collapse, no flap. Both write paths healthy at land time.

## Upstream re-verification (fresh fetch, this session)

- Script: `fetch_upstream_2697_land.py` (new file this run, in goal hidden_files; adapted from `fetch_upstream_2696_land.py` — same 6 candidate dirs, same custom.github-api connector route, api.github.com only, no redirects). No earlier upstream JSON copied back — fresh fetch only. GitHub helper identity re-proved firsthand this run: `mhvnsnt`.
- Fresh JSON written to goal hidden_files: `wh_batch2697_land_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`.
- Baseline `wh_batch2696_land_fresh_upstream.json` md5 verified firsthand: `624099ffcbf609e540dd7239aad7c87d` (9,200 B) — matches the fresh md5 exactly.
- Result: **6 dirs, 62 entries, 0 changed, identical to 2696 baseline: True (62/62 = 100% current).** Fresh JSON md5 equals baseline md5 exactly. No new candidate file to pull; no file pulled, no clip wired, no manifest change in this run.
- Per-dir entry counts (fresh): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads observed during the same fetch (both unchanged since the 2696 run):
  - `mhvnsnt/western-heart` main: `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a`, 2026-11-27T22:08:24Z, "Merge pull request #1868 from mhvnsnt/fix/pantera-parity-clips-stances-20261127".
  - `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` main: `2f544714362d992a42947d9c76692859148ce281`, 2026-11-27T16:06:59Z, "Merge pull request #431 from mhvnsnt/grok/pull-in-first-law-20261127".

## Manifest + draft-loader verification (fresh, this session)

- `wiring-manifest.json` firsthand: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged this run — no new clip to wire). Counts: **128 clips wired; 88 distinct actions resolvable per slot (loader listActions); manifest action_vocabulary list 84 words; pending_not_wired 3 entries** (intro; attack-kick (from 143_24); A_TPose — all closed by full-frame proof in batch 8 / bind-pose, no genuine new source in the fresh upstream fetch, so none is wired and no segment is invented).
- Integrity firsthand: every clip's staged file exists (**0 missing / 128**), every referenced preview PNG exists (**0 missing**), staged files on disk **58 files, 115,629,453 bytes**, previews on disk **209 PNGs**. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: **0/128 = 0% retargeted** (all `retarget_status: pending` — retarget pass remains blocked on the Dorowani/Gabu coordinator items in RETARGET-NOTES.md; not attempted, `sprites-bake/rigged/` not read or touched).
- Loader check (new file this run): `wh_batch2697_land_loader_check.mts` run with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2697_land_loader_check.log` (4,568 B, md5 `e935e4616d5e739758accbea396c3f8a`). Result: **FULL SWEEP PASS — every listed action resolves for both human-player and human-npc (88/88 = 100% per slot)**; spot-checks run/walk/idle/sit/guard/dance/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; `run` => quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png); pending intro / attack-kick (from 143_24) / A_TPose each return null with a manifest reason.
- Wiring completeness with counts: pull/wire scope **128 clips wired, 3 pending entries unwired by proof** (intro has no genuine segment in any staged file; 143_24 has no clean kick apex; A_TPose is a bind pose, not a clip) — there is no unwired candidate file left to pull in the 6 watched dirs (62/62 upstream entries already accounted for). Stage 2 pull/wire is therefore complete except the retarget pass (0/128) and a later PR decision, both outside this lane's local-staging limits.

## Eye-check — one frame per clip family (firsthand, this session)

All eight frames below were opened and viewed firsthand in this run; each reads as its wired action (pose-only where no prop/mesh exists in the staging render, as noted in the manifest):

- Quaternius glTF (verified-direct-preview): `previews/run.png` (quat-run, Sprint_Loop) — forward-leaning sprint stride, arms pumping. PASS.
- Cape-jones BVH motion (verified-direct-preview): `previews/b5-run-0203-88-side.png` (cj-run-02-03) — side-view run stride, legs split, arms bent. PASS.
- CMU fighting BVH (verified-direct-preview): `previews/b2-guard-1317-3236.png` (cmu-guard-13-17 trim) — fists up in front of face/chest, wide stance. PASS.
- Community FBX (verified-joint-render): `previews/b2-fbxjoint-14405-146-side.png` (fbx-attack-front-kick-144-05) — leg extended up-forward, standing leg planted. PASS.
- Quaternius UAL2 GLB (verified-direct-preview): `previews/b4-ual2-Walk_Carry_Loop.png` — walking with both hands forward in a carry pose. PASS.
- Cape-jones FBX sit (verified-joint-render): `previews/b6-sitcouch-11315-106-side.png` (cj-sit-couch-113-15) — seated hold, thighs horizontal, shins vertical, feet flat. PASS.
- FK stick render, glTF (verified-fk-stick-render, lowest rank): `previews/b9-quat-Pistol_Shoot-0042.png` (quat-attack-pistol-shoot, t=0.0417 peak recoil) — standing aim pose, arms raised forward; pistol prop absent in render, recoil rests on the batch-9 sampler proof in the manifest. PASS as FK-stick class.
- FK stick render, BVH (verified-fk-stick-render, lowest rank): `previews/b1073-dance-1504-12800.png` (cj-dance-15-04, source frame 12800) — arms raised/wide, stepping legs. PASS as FK-stick class.

No new preview was rendered in this run (no new clip to verify; Blender 4.2.3 and numpy/matplotlib were confirmed present firsthand but not needed). No Tekken-derived or unclear-origin material was pulled, wired, or staged for any public push; all wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## System state at land time

- Boot btime (read from /proc/stat firsthand): `1795842768` = 2026-11-27 23:12:48 CST (2026-11-28 05:12:48 UTC). Same boot as the 2696 run. Clearance gate met firsthand by this worker's own probes above (creates + appends rc=0, both paths, plus 5,500 B bulk).
- Disk free: /home/hatch 36G free of 150G (76% used); /tmp 512M, 1% used.
- No repo touched, no PR opened, no push, no work-clone git changes, no `src/assets/` changes, no Netlify change, no deletions, no overwrites in this run. Local staging only, per hard limits.

## Lane-home BATCH total after landing

- BATCH-* files in lane home before landing: 2,566 (2,561 BATCH-*-SUMMARY.md + 5 other BATCH-* files); this land file makes **2,567** (2,562 BATCH-*-SUMMARY.md).

## Next batch

- **2698 DANCE** — next in rotation after this RUN landing. If the fresh upstream fetch again shows 0 changed, land as a verification batch with no manifest change; if a new candidate file appears, pull it (motion/index only, under 30 MB), wire it into the manifest + loader, and eye-check one frame before landing.

## Self-verification (measured after initial write, before this block)

- As first written: 10,562 B, md5 `0c96828ea44b231df4cda540a57748e5`. (A file cannot contain its own final md5; this block's own bytes change it — the values above are the verified first-write measurements.)
