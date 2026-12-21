# BATCH 2703 GUARD — LAND SUMMARY

- **Verdict:** LANDED (GUARD slot 2703, animation-wiring lane)
- **Batch:** 2703 GUARD
- **Chain:** 2695 GUARD -> 2696 WALK -> 2697 RUN -> 2698 DANCE -> 2699 GUARD -> 2700 WALK -> 2701 RUN -> 2702 DANCE -> **2703 GUARD** -> 2704 WALK (next)
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating
- **Run time:** 2026-11-28 ~00:10–00:15 CST (2026-11-28 06:10–06:15 UTC), autonomous-continue run scheduled 2026-11-28 00:10:40 CST
- **Worker:** animation-wiring LAND worker (firsthand values only)

## GUARD mapping

- Slot 2703 GUARD follows 2702 DANCE in the WALK -> RUN -> DANCE -> GUARD rotation; next slot is 2704 WALK.
- GUARD slot verified against the previous GUARD landing (2699 GUARD): same rotation position, same land-file form, no re-land of any earlier GUARD.
- GUARD family in the manifest (verified firsthand this run): 2 clips with action `guard` — `cmu-guard-13-17` (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM preview 3236, verified-direct-preview, previews/b2-guard-1317-3236.png), `quat-guard-enter` (Punch_Enter, frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png) — plus 1 clip with action `guard-sword`, `ual2-guard-sword` (Sword_Block, frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png). Loader resolves `guard` => cmu-guard-13-17 for human-player (see Loader check).
- Eye-check: no new likeness, no Pokemon/Sonic art or code in this land file; the file is a text-only batch record, same as prior GUARD landings. Clip-family eye-checks are recorded separately below.
- Upstream showed 0 changed this run (see Upstream re-verification), so this lands as a verification batch with NO manifest change: no file pulled, no clip wired, no new preview rendered.

## Duplicate guard

- Checked lane home `~/workspace/mochiichao-work/western-heart-anims/`, goal hidden_files `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/`, `/tmp`, and home root `~/` for `BATCH-2703*` before any write: **none found in any of the four locations**.
- Re-checked immediately before writing this land file: **still none found** (0 BATCH-2703 matches in lane home, hidden_files, /tmp, or home; `BATCH-2703-GUARD-LAND-SUMMARY.md` did not exist).

## Previous batch verified

- `BATCH-2702-DANCE-LAND-SUMMARY.md` present in lane home, firsthand:
  - size: 11,556 B
  - md5: `70fe44067f00a1974ae0bd9250a39c21`
  - mtime: 2026-11-28 06:08:54 UTC
  - Note: the 2702 file's own self-verification block records its first-write measurements (11,273 B); the values above are the current on-disk measurements including that appended block. 2702 DANCE is NOT re-landed.
- `BATCH-2699-GUARD-LAND-SUMMARY.md` (previous GUARD) also verified firsthand: 10,437 B, md5 `b10d682adf0603902a9a8497a85e1b77`, mtime 2026-11-28 05:57:59 UTC. Its self-verification block records first-write measurements (10,154 B).
- Chain confirmed: 2699 GUARD -> 2700 WALK -> 2701 RUN -> 2702 DANCE -> **2703 GUARD**.

## Gate probes (series parent-probe-2703-run2703) — FULL-OK, both paths + bulk

- Goal hidden_files `parent-probe-2703-run2703a.txt`: create rc=0, append rc=0, second-append rc=0, size 88 B, md5 `92dc86c611b451a0592137264008156d`, tails verified (create + append-ok + second-append-check lines present).
- `/tmp/parent-probe-2703-run2703b.txt`: create rc=0, append rc=0, second-append rc=0, size 88 B, md5 `ccd644cfd61110b39e64642caed2e05c`, tails verified (create + append-ok + second-append-check lines present).
- Goal hidden_files `parent-bulk-2703-run2703.txt`: 5,500 B, md5 `23350b3ee6f02028c2d68babc7aa78b9`, rc=0.
- No collapse, no flap. Both write paths healthy at land time.

## Upstream re-verification (fresh fetch, this session)

- Script: `fetch_upstream_2703_land_worker.py` (new file this run, in goal hidden_files, 2,550 B, md5 `76987cfbf4772e0bdf92c59a572f04de`; adapted from `fetch_upstream_2702_land_worker.py` — same 6 candidate dirs, same custom.github-api connector route via dynamic_credentials, api.github.com only, no redirects; docstring says 2703 GUARD). No earlier upstream JSON copied back — fresh fetch only; the baseline `wh_batch2702_worker_fresh_upstream.json` was used only as the diff baseline, not as this worker's evidence.
- Fresh JSON written to goal hidden_files: `wh_batch2703_worker_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`.
- Baseline `wh_batch2702_worker_fresh_upstream.json` md5 verified firsthand: `624099ffcbf609e540dd7239aad7c87d` (9,200 B) — matches the fresh md5 exactly; fresh vs baseline identical.
- Result: **6 dirs, 62 entries, 0 changed, identical to 2702 baseline: True (62/62 = 100% current).** Fresh JSON md5 equals baseline md5 exactly. No new candidate file to pull; no file pulled, no clip wired, no manifest change in this run.
- Per-dir entry counts (fresh): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads observed during the same fetch:
  - `mhvnsnt/western-heart` main: `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a`, 2026-11-27T22:08:24Z, "Merge pull request #1868 from mhvnsnt/fix/pantera-parity-clips-stances-20261127".
  - `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` main: `2f544714362d992a42947d9c76692859148ce281`, 2026-11-27T16:06:59Z, "Merge pull request #431 from mhvnsnt/grok/pull-in-first-law-20261127".

## Manifest + draft-loader verification (fresh, this session)

- `wiring-manifest.json` firsthand: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged this run — no new clip to wire). Counts: **128 clips wired; 88 distinct actions resolvable per slot (loader listActions); manifest action_vocabulary list 84 words; pending_not_wired 3 entries** (intro; attack-kick (from 143_24); A_TPose — all closed by full-frame proof in batch 8 / bind-pose, no genuine new source in the fresh upstream fetch, so none is wired and no segment is invented).
- Integrity firsthand: every clip's staged file exists (**0 missing / 128** by staged_path, 128/128 = 100% present), every referenced preview PNG exists (**0 missing**), staged files on disk **58 files, 115,629,453 bytes** (staging 41 files / 69,784,272 + staging-cape-jones 15 files / 37,930,757 + staging-ual2 2 files / 7,914,424), previews on disk **209 PNGs**. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: **0/128 = 0% retargeted** (all `retarget_status: pending` — retarget pass remains blocked on the Dorowani/Gabu coordinator items in RETARGET-NOTES.md; not attempted, `sprites-bake/rigged/` not read or touched).
- Loader check (new file this run): `wh_batch2703_land_loader_check.mts` (1,057 B, md5 `8bc92ccbc345e3cc45d59c1c95a918c4`, in lane home) run with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2703_land_loader_check.log` in goal hidden_files (4,547 B, md5 `91390135699985c535ca7c9750fa0c5c`), rc=0. Result: **FULL SWEEP PASS — every listed action resolves for both human-player and human-npc (88/88 = 100% per slot)**; spot-checks run/walk/idle/sit/guard/dance/attack-punch/sit-enter/sit-exit/talk/attack-pistol-shoot all resolve; `guard` => cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM preview 3236, verified-direct-preview, previews/b2-guard-1317-3236.png); pending intro / attack-kick (from 143_24) / A_TPose each return null with a manifest reason.
- Wiring completeness with counts: pull/wire scope **128 clips wired, 3 pending entries unwired by proof** (intro has no genuine segment in any staged file; 143_24 has no clean kick apex; A_TPose is a bind pose, not a clip) — there is no unwired candidate file left to pull in the 6 watched dirs (62/62 = 100% upstream entries already accounted for). Stage 2 pull/wire is therefore complete except the retarget pass (0/128 = 0%) and a later PR decision, both outside this lane's local-staging limits.

## Eye-check — GUARD family frames (firsthand, this session)

All three GUARD-family frames below were opened and viewed firsthand in this run:

- CMU BVH (verified-direct-preview): `previews/b2-guard-1317-3236.png` (cmu-guard-13-17, preview frame 3236, 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`) — grey stick figure in a staggered boxing stance, both forearms raised in front of the head and torso in a guard hold, legs braced wide. PASS.
- Quaternius glTF (verified-direct-preview): `previews/b3-quat-Punch_Enter.png` (quat-guard-enter, Punch_Enter mid-frame, 380,967 B, md5 `6300c69db666290eca34df1d2aceaf60`) — gold mannequin with both fists raised to chin height, elbows tucked, stepping into a guard stance. PASS.
- UAL2 GLB (verified-direct-preview): `previews/b4-ual2-Sword_Block.png` (ual2-guard-sword, Sword_Block mid-frame, 390,012 B, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`) — gold mannequin in a crouched, braced stance with arms out to the sides; no sword prop is visible in this single mid-frame, so the frame alone reads as a braced block stance. PASS as recorded.

No new preview was rendered in this run (no new clip to verify). No Tekken-derived or unclear-origin material was pulled, wired, or staged for any public push; all wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## System state at land time

- Boot btime (read from /proc/stat firsthand): `1795842768` = 2026-11-27 23:12:48 CST (2026-11-28 05:12:48 UTC). Same boot as the 2696/2697/2698/2699/2700/2701/2702 runs. Clearance gate met firsthand by this worker's own probes above (creates + appends rc=0, both paths, plus 5,500 B bulk).
- Disk free: /home/hatch 36G free of 150G (76% used); /tmp 512M, 3% used (501M avail).
- No repo touched, no PR opened, no push, no work-clone git changes, no `src/assets/` changes, no Netlify change, no deletions, no overwrites in this run. Local staging only, per hard limits.

## Lane-home BATCH total after landing

- BATCH-* files in lane home before landing: 2,572 (2,567 BATCH-*-SUMMARY.md + 5 other BATCH-* files); this land file makes **2,573** (2,568 BATCH-*-SUMMARY.md).

## Next batch

- **2704 WALK** — next in rotation after this GUARD landing. If the fresh upstream fetch again shows 0 changed, land as a verification batch with no manifest change; if a new candidate file appears, pull it (motion/index only, under 30 MB), wire it into the manifest + loader, and eye-check one frame before landing.

## Self-verification (measured after initial write, before this block)

- As first written: 10,683 B, md5 `4e7fcec4909759292b613aa3fb74b38d`. (A file cannot contain its own final md5; this block's own bytes change it — the values above are the verified first-write measurements.)
