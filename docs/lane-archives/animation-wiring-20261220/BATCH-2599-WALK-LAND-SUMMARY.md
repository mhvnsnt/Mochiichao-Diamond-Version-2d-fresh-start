# BATCH 2599 — WALK — LAND SUMMARY

- Batch: 2599 WALK (settled rotation: 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD -> 2598 SIT -> 2599 WALK -> 2600 RUN next).
- Run: LAND run. This file is the land record for batch 2599 WALK.
- Run start: 2026-11-22 15:02 CST / 21:02 UTC. Run end: 2026-11-22 ~15:07 CST / ~21:07 UTC.
- Verdict: **LAND PASS — batch 2599 WALK landed.**
- Next batch: 2600 RUN (settled rotation).
- Collapse context: post-reboot run. The VM rebooted at btime 1795381262 (2026-11-22 21:01:02 UTC / 15:01:02 CST), ~1 minute before this run started. Boot btime 1795381262 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 15:01 CST reboot (only parent-probe files remain there); this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2598 SIT LANDED immediately before this dispatch — BATCH-2598-SIT-LAND-SUMMARY.md, 14,856 B, md5 90e0910ee75836707ce456e149bf0382, verified firsthand by this run. Home BATCH-*-SUMMARY.md count 2,462 before this land, 2,463 after.
- WALK precedent: batch 2593 WALK landed 2026-11-22 12:07 UTC — BATCH-2593-WALK-LAND-SUMMARY.md; all 7 preview md5s/sizes in §5 match the 2593 values exactly (0 changes).
- 2599 check-only run (recorded, not re-run as check-only): a 2599 WALK check-only run started ~19:57 UTC (probe worker-probe-2599walk-1357a.txt, fetch script fetch_upstream_2599.py, fresh upstream JSON wh_batch2599_checkonly_fresh_upstream.json md5 624099ff, bulk worker-bulk-2599walk-1357.txt). Its fetch and probes completed, but NO BATCH-2599 check-only summary file exists anywhere (lane home, /tmp, home root, goal hidden_files — checked this run). The VM rebooted at 21:01 UTC, after that run's last timestamped file (19:59 UTC); whether its summary was in progress at reboot or never written is not knowable from the files. This land run re-verified everything fresh from sources and does not rely on that run's records.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2599-WALK-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~21:02 UTC) or at the re-check immediately before writing this file (~21:07 UTC, 0 matches).
- No other 2599 land worker running: no 2599 land worker exists for this batch; the 2598 land worker is done. The only 2599-named files before this land were the earlier check-only run's files (fetch script, probe, bulk, fresh upstream JSON) and this run's own probe files.
- Result: CLEAR — first and only 2599 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2599walk-land-1503, firsthand, ~21:02 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2599walk-land-1503a.txt — rc=0 / rc=0, md5 d9e9818892dbddc9d96ee55f8050cb5b at create+append (02ab8c3311f48dc9165fda7c12ddf778 after the end-append in §8), tails verified ("[WORKER PROBE animw-2599walk-land-1503a] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end-append line 3 — lane-home end OK").
- /tmp create + append: /tmp/worker-probe-2599walk-land-1503b.txt — rc=0 / rc=0, md5 810a2e42dcc3ea57b9f2ac3621676264 at create+append (270a36530642f5edffd37bbaca4c40ce after the end-append in §8), tails verified ("[WORKER PROBE animw-2599walk-land-1503b] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end-append line 3 — /tmp end OK").
- Bulk write: hidden_files/animw-bulk-2599walk-land-1503.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2593/2597/2598 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795381262. Boot at gate probes: btime 1795381262 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~21:03 UTC)

- Fresh fetch script: fetch_upstream_2599_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2599.py by sed (check-only -> land in the docstring + OUT/BASELINE paths); OUT and BASELINE paths verified by grep after adapting — no sed miss.
- Fresh upstream JSON saved to hidden_files/wh_batch2599_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2598 land baseline (md5 624099ff). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2598 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: CHANGED vs the 2598 land run — b2a52a70f0db0dbfa05d852011da66f30ac20b5c, 2026-11-22T20:48:37Z, "Merge pull request #1844 from mhvnsnt/lane/scimitar-pose-safe-20261122" (was 985cd6ed70616948f916ba3897f1db8e0308df2d, 2026-11-22T19:22:16Z, PR #1841). No candidate-dir file changed, so no pull from any new upstream content; the new merge is outside the 6 candidate dirs.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2598 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2598 baseline that landed cleanly; the WALK source set is unchanged since the 2593 WALK land. Land condition met.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2599_land_loader_check.mts (adapted from the 2598 script by sed on the header comment only — "Batch 2599 WALK land run", walk as the REQUIRED resolution; the check list is the settled set, walk already present exactly once, no blanket s/sit/walk/g applied, so no sed artifact). Log: wh_batch2599_land_loader_check.log, bun exit 0.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2593/2598 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- WALK family in the manifest: 7 clips (quat-walk, quat-crouch-walk, quat-walk-formal, ual2-walk-carry, ual2-walk-zombie, cj-walk-02-01, cj-walk-07-01). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK family sources are already staged from earlier batches (Quaternius glTF + UAL2 GLB + cape-jones CMU BVHs 02_01 / 07_01).
- Batch clip sources on disk (sizes match the 2593 run exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh, 260,091 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh, 241,649 B.

## 6. Eye-check — WALK family, 7 preview files viewed firsthand

The manifest registers 7 WALK-family clips (actions walk / crouch-walk / walk-formal / walk-carry / walk-zombie, incl. both CMU walk sources 02_01 / 07_01). All 7 md5s/sizes match the 2593 cross-check values exactly (0 changes):
1. previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso. Unmistakably a walk.
2. previews/b3-quat-Crouch_Fwd_Loop.png — md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 384,484 B — PASS. Orange mannequin deeply crouched, torso leaning forward, knees bent, one foot forward — a crouched forward-moving pose, distinct from the upright walk and from a static crouch idle.
3. previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS with honest note (same as 2581/2587/2593). Orange mannequin upright, stiff, arms at sides, one leg forward — a walk. At this single frame it is near-identical to the plain Walk_Loop; the formal-vs-relaxed distinction is in the clip (Walk_Formal_Loop vs Walk_Loop, both frames 0-32), not obvious in the still. Still a walk read.
4. previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin mid-stride, both hands forward cupped as if carrying — a distinct carry walk.
5. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin hunched, head bowed forward/down, arms forward-down, one leg forward — a shambling zombie walk, distinct from the upright walk.
6. previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey FK stick figure, side view: mid-stride, one leg forward, one leg back trailing, torso upright. Clearly a walk stride.
7. previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS with honest note (same as 2581/2587/2593). Grey FK stick figure, side view: mid-stride, one leg forward / one back, arms swinging — a walk. The two CMU stick renders (02_01 and 07_01) are visually near-identical at these frames; the clip distinction is in the source take (02_01 frames 1-344 vs 07_01 frames 1-317), not obvious in the still.
- Eye-check: 7/7 viewed firsthand, all PASS.

## 7. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2599 WALK (… 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE -> 2597 GUARD -> 2598 SIT -> 2599 WALK next by settled rotation, named in the 2598 summary's header).
- No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2599" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2599 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 9. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged (1795381262). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2598 baseline; western-heart head moved to b2a52a70 (PR #1844, outside candidate dirs); fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; all 10 spot-checks match 2593/2598.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2593 sizes.
- Eye-check: 7/7 viewed firsthand, all PASS, md5s/sizes match the 2593 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2599walk-land-1503, ~21:07 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795381262 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2599-WALK-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,462 -> 2,463.

## 11. Next batch

- Next batch: 2600 RUN (settled rotation: 2599 WALK -> 2600 RUN -> 2601 ATTACK-PUNCH). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2599_land.py (new, adapted from fetch_upstream_2599.py)
- wh_batch2599_land_loader_check.mts (new, adapted from 2598 script)
- wh_batch2599_land_loader_check.log (new, bun exit 0)
- BATCH-2599-WALK-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2599_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2599walk-land-1503.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2599walk-land-1503a.txt, /tmp/worker-probe-2599walk-land-1503b.txt

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
