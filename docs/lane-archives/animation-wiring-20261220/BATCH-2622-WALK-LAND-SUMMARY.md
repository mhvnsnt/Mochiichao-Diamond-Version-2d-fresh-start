# BATCH 2622 — WALK — LAND SUMMARY

- Batch: 2622 WALK (settled rotation: 2621 GUARD -> 2622 WALK -> 2623 RUN).
- Run: LAND run. This file is the land record for batch 2622 WALK.
- Run start: 2026-11-23 03:58 CST / 09:58 UTC. Run end: 2026-11-23 ~04:00 CST / ~10:00 UTC.
- Verdict: **LAND PASS — batch 2622 WALK landed.**
- Next batch: 2623 RUN (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~35 minutes before this run started — the SAME boot as the 2616, 2617, 2618, 2619, 2620, and 2621 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2621 GUARD LANDED immediately before this dispatch — BATCH-2621-GUARD-LAND-SUMMARY.md, md5 bacc093bad505c8149a2aa770bf8d399, 17,120 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,485 before this land, 2,486 after (lane-home maxdepth-1 find).
- WALK precedent: batch 2617 WALK landed 2026-11-23 03:30 CST; batch 2611 WALK landed 2026-11-22 22:09 CST; batch 2605 WALK landed 2026-11-22 17:27 CST — all 7 eye-check md5s/sizes in §6 match the 2605/2611/2617 values exactly (0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2622 WALK (… 2620 DANCE -> 2621 GUARD -> 2622 WALK, named as next by the 2621 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619/2620/2621 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2622-WALK-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~09:58 UTC) or at the re-check immediately before writing this file (~10:00 UTC, `ls BATCH-2622*` = No such file or directory in all four locations). The only 2622-named files at the re-check are this run's own working files (fetch_upstream_2622_land.py, wh_batch2622_land_loader_check.mts/.log, worker-probe-2622walk-land-0357a.txt, /tmp/worker-probe-2622walk-land-0357b.txt, /tmp/2622-pages-animw-0357.html, goal hidden_files wh_batch2622_land_fresh_upstream.json + animw-bulk-2622walk-land-0357.txt), not a land attempt.
- No other 2622 land worker running: the 2621 land worker is done.
- Result: CLEAR — first and only 2622 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2622walk-land-0357, firsthand, ~09:58 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2622walk-land-0357a.txt — rc=0 / rc=0, md5 d36925c0846a48d4829cf572a6235c57 at create+append, md5 fceef297c535e258b6dc97c4094b41ac after the end append; tails verified ("[WORKER PROBE animw-2622walk-land-0357] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2622walk-land-0357b.txt — rc=0 / rc=0, md5 8f0c58cfa5f97135a83547421acee1e0 at create+append, md5 e45ff8d2c6324789205c3cad2e3b0fa3 after the end append; tails verified ("[WORKER PROBE animw-2622walk-land-0357] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2622walk-land-0357.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2617/2621 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~09:58 UTC)

- Fresh fetch script: fetch_upstream_2622_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2621_land.py by sed (2621->2622 / GUARD->WALK / 2620->2621); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2621_land_fresh_upstream.json, OUT wh_batch2622_land_fresh_upstream.json, label "identical to 2621 baseline") — no sed bug this run, no stale 2620/GUARD refs (grep -c GUARD = 0; the 3 remaining "2621" hits are the baseline path/label, correct).
- Fresh upstream JSON saved to hidden_files/wh_batch2622_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2621 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2621 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2621 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2621 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream candidate dirs are identical to the 2621 baseline that landed cleanly; the WALK source set is unchanged since the 2605/2611/2617 WALK lands.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2622_land_loader_check.mts (adapted from the 2621 script by sed on the header comment only — "Batch 2622 WALK land run"; the check list is the settled set, walk present exactly once, no blanket s/sit/walk/g applied, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2622_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- Cross-check vs the 2621 run: `diff` of the first 11 lines of the 2621 log (wh_batch2621_land_loader_check.log) vs this run's log — IDENTICAL.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2605/2611/2617/2621 exactly):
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
- WALK family in the manifest: 7 clips, all staged, all with previews on disk:
  - quat-walk — Quaternius Walk_Loop, frames 0-32, verified-direct-preview.
  - quat-crouch-walk — Quaternius Crouch_Fwd_Loop, frames 0-48, verified-direct-preview.
  - quat-walk-formal — Quaternius Walk_Formal_Loop, frames 0-32, verified-direct-preview.
  - ual2-walk-carry — UAL2 Walk_Carry_Loop, frames 0-48, verified-direct-preview.
  - ual2-walk-zombie — UAL2 Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview.
  - cj-walk-02-01 — CMU 02_01 (cape-jones motion), frames 1-344, verified-direct-preview.
  - cj-walk-07-01 — CMU 07_01 (cape-jones motion), frames 1-317, verified-direct-preview.
- WALK family source sizes/md5s match the 2605/2611/2617 precedent exactly:
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh, 260,091 B, md5 a2fddb86bce1e71481346240c8a8077c.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh, 241,649 B, md5 c3a7d2ff2f802caa4cc26605070ec7fc.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK family sources are already staged from earlier batches.

## 6. Eye-check — WALK family, 7 preview files viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 7 md5s/sizes match the 2605/2611/2617 cross-check values exactly (0 changes):
1. previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso. Unmistakably a walk.
2. previews/b3-quat-Crouch_Fwd_Loop.png — md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 384,484 B — PASS. Orange mannequin deeply crouched, torso leaning forward, knees bent, one foot forward — a crouched forward-moving pose, distinct from the upright walk and from a static crouch idle.
3. previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS with honest note (same as 2581/2587/2593/2599/2605/2611/2617). Orange mannequin upright, stiff, arms at sides, one leg forward — a walk. At this single frame it is near-identical to the plain Walk_Loop; the formal-vs-relaxed distinction is in the clip (Walk_Formal_Loop vs Walk_Loop, both frames 0-32), not obvious in the still. Still a walk read.
4. previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin mid-stride, both hands forward cupped as if carrying — a distinct carry walk.
5. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin hunched, head bowed forward/down, arms forward-down, one leg forward — a shambling zombie walk, distinct from the upright walk.
6. previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey FK stick figure, side view: mid-stride, one leg forward, one leg back trailing, torso upright. Clearly a walk stride.
7. previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS with honest note (same as 2581/2587/2593/2599/2605/2611/2617). Grey FK stick figure, side view: mid-stride, one leg forward / one back, arms swinging — a walk. The two CMU stick renders (02_01 and 07_01) are visually near-identical at these frames; the clip distinction is in the source take (02_01 frames 1-344 vs 07_01 frames 1-317), not obvious in the still.
- Eye-check: 7/7 PASS. No new render was needed: all verification frames are the staged previews, re-read firsthand this run.
- Contrast check (firsthand, via the loader spot-checks in §4): the walk frames show upright mid-stride poses with legs split forward/back, clearly distinct from idle (standing upright, feet planted, arms down), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°), guard (fists raised, staggered stance), dance (raised arm / stepping split), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2622" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2622 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.21s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2622-pages-animw-0357.html (this run's own curl output).

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616, 2617, 2618, 2619, 2620, and 2621 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2621 baseline (byte-identical, md5-confirmed); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; all 10 spot-checks match 2605/2611/2617/2621; log head identical to 2621.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2605/2611/2617 sizes/md5s.
- Eye-check: 7/7 viewed firsthand, all PASS, md5s/sizes match the 2605/2611/2617 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,485 before this land — matching the 2621 summary's "2,485 after" — and is 2,486 after this land. The count frame is consistent in the lane home.

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2622walk-land-0357, ~10:00 UTC): lane-home and /tmp appends rc=0, tails verified (post-append md5s: lane-home fceef297c535e258b6dc97c4094b41ac, /tmp e45ff8d2c6324789205c3cad2e3b0fa3).
- Boot: btime 1795425796 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2622-WALK-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,485 -> 2,486 (lane home).

## 10. Next batch

- Next batch: 2623 RUN (settled rotation: 2622 WALK -> 2623 RUN -> 2624 ATTACK-PUNCH). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- BATCH-2622-WALK-LAND-SUMMARY.md (this file — landed)
- fetch_upstream_2622_land.py (new, adapted from 2621 script; paths grep-verified, no sed bug)
- wh_batch2622_land_loader_check.mts (new, adapted from 2621 script; header-only diff)
- wh_batch2622_land_loader_check.log (new, bun exit 0)
- Goal hidden_files/wh_batch2622_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2622walk-land-0357.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2622walk-land-0357a.txt, /tmp/worker-probe-2622walk-land-0357b.txt
- /tmp/2622-pages-animw-0357.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
