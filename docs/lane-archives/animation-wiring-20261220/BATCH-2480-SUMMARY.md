# BATCH 2480 — IDLE RE-RUN (home re-land after collapse event 34)

- Date: 2026-11-19 ~06:38 CST
- Type: check-only re-run. Batch 2480 passed check-only /tmp-only during collapse event 34 (onset ~04:48 CST, home create+append EDQUOT); its /tmp records were wiped by the VM reboot #30 /tmp clear. This run re-verified firsthand and landed on home.
- Collapse event 34 CLEARED via VM reboot #30 (boot Nov 19 12:30 UTC). Parent gate probe 3231 (~06:37 CST) FULL-OK. /home 37G free / 76%.
- Result: PASS — IDLE check, 453rd consecutive / 424th home-landed.

## Upstream (GitHub API, 6 dirs)
- mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
- mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
- mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- ALL 6 DIRS IDENTICAL vs previous fresh upstream JSON (wh_batch2478_fresh_upstream.json), name/sha/size/type.
- Upstream md5: 81dbbd3cfd32687a2368223b52f7932b (unchanged since batch 2238).
- Fresh upstream JSON landed: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2480_fresh_upstream.json

## Local verification (base: ~/workspace/mochiichao-work/western-heart-anims)
- Manifest md5: a0ae2efdfd3e18ffa7ce28066f7a1baf (wiring-manifest.json)
- Clips wired: 127
- Staging totals: 58 files / 115,629,453 B (staging + staging-cape-jones + staging-ual2)
- Previews: 205 files
- Missing staged_path: 0; missing preview: 0
- pending_not_wired: 4 (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose)
- batch4_not_wired: 1 (A_TPose (UAL2) — bind pose, not a clip)
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_verified_fk_stick_render 1, clips_not_visually_verified 0.

## Loader check
- bun wh_batch2480_loader_check.mts — EXIT 0
- Vocab size: 83 (human-player)
- intro: null; attack-kick: null
- Pistol_Shoot / A_TPose pending reasons unchanged.

## Eye-check: IDLE (previews/idle.png)
- md5: 7805f8f2dfd9ce1098ca8c436e633457
- Size: 379,394 B
- Firsthand read: a 3D mannequin figure (amber/orange body, purple joint accents, white-grey joint spheres) standing in a relaxed idle pose — head slightly bowed, arms hanging relaxed at the sides with elbows slightly bent, feet planted on a light-grey ground plane against a dark-grey background. Readable idle pose. PASS.

## Landing
- This summary landed on home at ~/workspace/mochiichao-work/western-heart-anims/BATCH-2480-SUMMARY.md (verified by read-back, size + md5 below).
- Worker probe: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2480a.txt (create + append, tail-verified).

## Next step
- Batch 2481 RUN — eye-check file: previews/run.png. Scripts pre-authored on home (wh_batch2481_check_run.py, wh_batch2481_loader_check.mts).

No push, no PR, no merge, no Pages rebuild, no reboot. Check-only except this home landing.
