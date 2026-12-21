# BATCH 2618 — RUN — LAND SUMMARY

- Batch: 2618 RUN (settled rotation: 2617 WALK -> 2618 RUN -> 2619 ATTACK-PUNCH).
- Run: LAND run. This file is the land record for batch 2618 RUN.
- Run start: 2026-11-23 03:37 CST / 09:37 UTC. Run end: 2026-11-23 ~03:39 CST / ~09:39 UTC.
- Verdict: **LAND PASS — batch 2618 RUN landed.**
- Next batch: 2619 ATTACK-PUNCH (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~14 minutes before this run started — the SAME boot as the 2616 and 2617 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2617 WALK LANDED immediately before this dispatch — BATCH-2617-WALK-LAND-SUMMARY.md, md5 2f896a5aff3a739b0406e2de652a16a6, 16,036 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,481 before this land, 2,482 after.
- RUN precedent: batch 2612 RUN landed 2026-11-22 22:17 CST — BATCH-2612-RUN-LAND-SUMMARY.md; batch 2606 RUN landed 2026-11-22 17:37 CST; both preview md5s/sizes in §6 match the 2612 values (which match the 2606 values) exactly (0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2618 RUN (… 2616 GUARD -> 2617 WALK -> 2618 RUN, named as next by the 2617 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2618-RUN-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~09:37 UTC) or at the re-check immediately before writing this file (~09:38 UTC, 0 matches printed). No 2618-named files existed at all in the lane home or goal hidden_files before this run. One pre-existing /tmp file, /tmp/2618-pages.html (9,115 B, 09:36 UTC), is a Pages 404 curl record from before this run, not a 2618 land attempt — noted, not overwritten; this run's own Pages record is /tmp/2618-pages-animw-0337.html.
- No other 2618 land worker running: the 2617 land worker is done.
- Result: CLEAR — first and only 2618 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2618run-land-0337, firsthand, ~09:37 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2618run-land-0337a.txt — rc=0 / rc=0, md5 712a256e7a49c2dbcb1a38c8a0fd72bb at create+append, md5 60445907b21ae9ec67df53621e3730eb after the end append; tails verified ("[WORKER PROBE animw-2618run-land-0337] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2618run-land-0337b.txt — rc=0 / rc=0, md5 f1bc3ba6f525bbf56d5706bd28475e05 at create+append, md5 0590b74f8393034e34eb7e1cbda7f2cd after the end append; tails verified ("[WORKER PROBE animw-2618run-land-0337] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2618run-land-0337.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2606/2612/2616/2617 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Parent gate probes this run (separate series, firsthand): parent-probe-4931a.txt (~/) + parent-probe-4931b.txt (hidden_files) FULL-OK, per the dispatch.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~09:37 UTC)

- Fresh fetch script: fetch_upstream_2618_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2617_land.py by sed (2617->2618 / WALK->RUN / 2616->2617); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2617_land_fresh_upstream.json, OUT wh_batch2618_land_fresh_upstream.json, label "identical to 2617 baseline") — no sed bug this run.
- Fresh upstream JSON saved to hidden_files/wh_batch2618_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2617 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2617 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2617 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2617 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream candidate dirs are identical to the 2617 baseline that landed cleanly; the RUN source set is unchanged since the 2606/2612 RUN lands.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2618_land_loader_check.mts (adapted from the 2617 script by sed on the header comment only — "Batch 2618 RUN land run"; the check list is the settled set, run already present exactly once, no blanket s/sit/walk/g applied, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2618_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- Cross-check vs the 2617 run: `diff` of the first 11 lines of the 2617 log (wh_batch2617_land_loader_check.log) vs this run's log — IDENTICAL.
- clips: 127, actions human-player: 87.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png — REQUIRED resolution, CONFIRMED.
- pendingReason run => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2606/2612/2617 exactly):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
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
- RUN family in the manifest: 2 clips, all staged (quat-run, cj-run-02-03). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the RUN family sources are already staged from earlier batches (Quaternius glTF + UAL2 GLB + cape-jones CMU BVH 02_03).
- Batch clip sources on disk (sizes + md5s match the 2606/2612 runs exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh, 135,012 B, md5 9b8f22e855e652df5a05779329c6cb96.

## 6. Eye-check — RUN family, 2 preview files viewed firsthand

The manifest registers 2 RUN-family clips (quat-run, cj-run-02-03). Both md5s/sizes match the 2612 cross-check values exactly (0 changes):
1. previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin forward-leaning sprint stride — torso pitched forward, one leg driving forward with knee up, the other trailing back, arms pumping in opposition. Reads as a run, distinct from the walk stride.
2. previews/b5-run-0203-88-side.png — md5 f181f997392b69949674b4c00ca00eec, 332,679 B — PASS. Grey FK stick figure, side view at frame 88 — long split stride, one leg forward / one back, arms bent and pumping, torso leaning forward. Reads as a run stride with longer stride than the walk takes.
- Eye-check: 2/2 viewed firsthand, all PASS.
- Contrast check (firsthand, via the loader spot-checks in §4): the run frames show forward-leaning sprint strides with legs split wide, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride, shorter split), sit (hips low, knees bent ~90°), guard (fists raised, staggered stance), dance (raised arm / stepping split), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2618" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2618 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.42s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2618-pages-animw-0337.html (this run's own curl output; the pre-existing /tmp/2618-pages.html from 09:36 UTC was left untouched).

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk; parent probes 4931a/b also FULL-OK. Boot unchanged during this run (1795425796 — same boot as the 2616 and 2617 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2617 baseline (byte-identical, md5-confirmed); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; all 10 spot-checks match 2606/2612/2617; log head identical to 2617.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2606/2612 sizes/md5s.
- Eye-check: 2/2 viewed firsthand, all PASS, md5s/sizes match the 2612 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2618run-land-0337, ~09:38 UTC): lane-home and /tmp appends rc=0, tails verified (post-append md5s: lane-home 60445907b21ae9ec67df53621e3730eb, /tmp 0590b74f8393034e34eb7e1cbda7f2cd).
- Boot: btime 1795425796 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2618-RUN-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,481 -> 2,482.

## 10. Next batch

- Next batch: 2619 ATTACK-PUNCH (settled rotation: 2618 RUN -> 2619 ATTACK-PUNCH -> 2620 DANCE). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2618_land.py (new, adapted from 2617 script; paths grep-verified, no sed bug)
- wh_batch2618_land_loader_check.mts (new, adapted from 2617 script; header-only diff)
- wh_batch2618_land_loader_check.log (new, bun exit 0)
- BATCH-2618-RUN-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2618_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2618run-land-0337.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2618run-land-0337a.txt, /tmp/worker-probe-2618run-land-0337b.txt
- /tmp/2618-pages-animw-0337.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
