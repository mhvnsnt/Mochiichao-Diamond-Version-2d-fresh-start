# BATCH 9 — Pistol_Shoot — LAND SUMMARY

- Batch: 9 Pistol_Shoot (wiring batch — the 128th clip; NOT a rotation land).
- Run: LAND run. This file is the land record for batch 9 Pistol_Shoot.
- Run start: 2026-11-23 ~23:57 CST / 2026-11-24 ~05:57 UTC. Run end: 2026-11-24 ~00:15 CST / 2026-11-24 ~06:15 UTC.
- Verdict: **LAND PASS — batch 9 Pistol_Shoot landed.**
- Next batch: rotation continues 2663 GUARD (already in flight by a parallel worker — NOT dispatched by this run). Next unwired batch: none in this inventory — the 6 candidate dirs re-listed 62/62 identical, no new upstream file; the remaining pendings are intro, attack-kick (143_24), A_TPose, all closed at full-frame level in earlier batches. The next genuine work is the retarget pass or a NEW source repo/file, not another re-scan of this inventory.
- Parent adjudication (firsthand, this run's dispatch): the parent's delivered order was "Batch 9 lands after clearance, after 2660 WALK". 2660 WALK landed 05:53 UTC; clearance held all run (boot 1795499365). This run lands Pistol_Shoot. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: this run arrived AFTER clearance. The EDQUOT collapse (onset bracket (03:11:07, 03:48:57] UTC) was cleared by the VM reboot at 05:49:25 UTC (btime 1795499365). Home-disk writes were FULL-OK at every probe from the first gate probes (~06:02 UTC) through the end probes (~06:15 UTC). The Nov 23 check-only staging for this batch (/tmp/b9/wiring-manifest-batch9.json + /tmp/b9/wiring-loader.ts + /tmp/BATCH-9-CHECKONLY.md) was destroyed by that reboot — this run re-derived EVERYTHING fresh from the staged source (sampler proof, renders, manifest/loader edits); nothing was copied back from the destroyed /tmp record. The destroyed record's claims (16-keyframe recoil, peak t=0.042) were used only as a hypothesis and were confirmed independently below. No collapse event number is claimed by this run; the parent numbers the event.
- Prior batches: 2660 WALK LANDED before this dispatch (14,373 B, md5 e796f385091784af28dfa5bfbeaaa596, mtime 2026-11-24 05:53 UTC); 2661 RUN LANDED during this run (12,783 B, md5 ba2d8ec6a61760d3a7fc31bfc0ea6203, 06:02 UTC); 2662 DANCE LANDED during this run (13,412 B, md5 f097bc6e7872381cc0455e660a11cfcd, 06:08 UTC). All three verified firsthand by read-back in this run. The 2661/2662 workers verified against the pre-Batch-9 manifest (127 clips); their land files predate this run's manifest edit (~06:12 UTC).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2662 DANCE. No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626–2662 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-9*LAND* file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~06:02 UTC) or at the re-check immediately before writing this file (~06:13 UTC). The only 9-named land-adjacent file anywhere is the Oct 26 check-only BATCH-9-SUMMARY.md (wired nothing, staged nothing — not a land file). This run's own working files: fetch_upstream_b9_land.py, wh_batch9_land_loader_check.mts/.log, b9_gltf_probe.py/.log, b9_fk_render.py, update_manifest_batch9.py, animw-b9-pistol-land-gate-a.txt, /tmp/animw-b9-pistol-land-gate-b.txt, goal hidden_files wh_batch9_land_fresh_upstream.json + animw-b9-pistol-land-gate-bulk.txt + b9-pages-animw.txt.
- Result: CLEAR — first and only Batch 9 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-b9-pistol-land-gate, firsthand)

- Gate probes (~06:02 UTC, boot 1795499365): goal hidden_files create + append (animw-b9-pistol-land-gate-a.txt): rc=0 / rc=0, tails verified; lane-home create (.probe-animw-b9a): rc=0; home-root create: rc=0 (2661 worker's parallel probes also FULL-OK on the same boot); /tmp create + append (animw-b9-pistol-land-gate-b.txt): rc=0 / rc=0, tails verified.
- Bulk write: hidden_files/animw-b9-pistol-land-gate-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2662 runs), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795499365. Boot at gate probes: btime 1795499365. Boot at end: btime 1795499365 — unchanged throughout the run.
- Result: FULL-OK. No EDQUOT anywhere. Writes healthy on boot 1795499365.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~06:06 UTC)

- Fresh fetch script: fetch_upstream_b9_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2661_land.py (2661->b9, baseline 2660->2661; the first run used the 2660 baseline file by a sed miss — fixed to the 2661 file and re-run; both baselines are byte-identical md5 624099ff, so both runs agree).
- Fresh upstream JSON saved to hidden_files/wh_batch9_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2661 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2661 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No new file pulled this run (source glTF already staged).
- Western-heart main head MOVED during this run: ebfd81e13f86915aad6e350e87965520868ee59a (2026-11-23T22:41:26Z, PR #1854) -> a130bdf46024db09de7057777c755584cad6463a (2026-11-24T06:05:12Z, 'Merge pull request #1855 from mhvnsnt/muse/land-urban-reign-r3 — Land Urban Reign'). The merge touched a non-candidate dir (Urban Reign teardown, RESTRICTED, out of scope); all 6 candidate dirs are 0-changed, so the head move has zero impact on this batch.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — unchanged.

## 4. Sampler proof — Pistol_Shoot is a genuine recoil beat (batch-7 pending reason OVERTURNED)

- Tool: b9_gltf_probe.py (pure Python + numpy; reads the staged glTF + .bin directly; log b9_gltf_probe.log). Source: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, 46 animations).
- Pistol_Shoot: 159 channels, 159 samplers, time range 0.0000–0.6250s, 430 total keys. 151 channels are 2-key; 8 rotation channels carry 16 keys at 24 fps (t = 0, 0.0417, ..., 0.625): nodes DEF-head (0), DEF-hand.L (17), DEF-forearm.L (18), DEF-upper_arm.L (19), DEF-hand.R (36), DEF-forearm.R (37), DEF-upper_arm.R (38), DEF-shoulder.R (39).
- Pistol_Aim_Neutral: 159 channels, 2-key, t = 0–0.1667s; both keys identical on every sampled channel — a static hold (confirmed: node-0 quats byte-identical at t=0 and t=0.1667).
- Pistol_Shoot vs Pistol_Aim_Neutral, per node/path (quaternion angle for rotations): ONLY the 8 rotation channels above differ — every other channel (all translations, scales, all other rotations) is max-diff 0.0000.
  - DEF-forearm.R: max 21.15 deg at t=0.0417, mean 7.07.
  - DEF-forearm.L: max 17.33 deg at t=0.0417, mean 5.75.
  - DEF-hand.R: max 12.24 deg at t=0.2083, mean 6.04.
  - DEF-upper_arm.R: max 11.29 deg at t=0.0417, mean 4.67.
  - DEF-shoulder.R: max 10.71 deg at t=0.0417, mean 5.03.
  - DEF-upper_arm.L: max 10.46 deg at t=0.0417, mean 3.44.
  - DEF-hand.L: max 10.00 deg at t=0.0417, mean 3.27.
  - DEF-head: max 6.38 deg at t=0.1250, mean 2.73.
- Joint world positions (b9_fk_render.py FK): hands pull back ~5 cm at the peak (R Z 0.374 -> 0.322, L Z 0.333 -> 0.281) and return exactly to the aim pose by t=0.625 (R/L Z 0.374/0.333, identical to t=0 and to Aim_Neutral). Shoot starts from the aim pose at t=0 and returns to it at t=0.625.
- What the batch-7 read missed: it compared endpoints only (t=0 vs t=0.625 are near-identical) and summarized the clip as a "2-keyframe drift". The 16-key mid-clip excursion on the arm/head rotation channels is the recoil beat. The Nov 23 check-only claim (16-keyframe 0–0.625s recoil impulse, peak t=0.042, back to aim by 0.625s) is CONFIRMED firsthand by this run's independent re-derivation.
- Decision: WIRE Pistol_Shoot as the 128th clip. It has a beginning (aim), a beat (recoil snap 1 frame in), and a return (aim) — distinct from Aim_Neutral's static hold.

## 5. Eye-check — Pistol_Shoot, 4 renders viewed firsthand (pure-Python FK stick, no Blender)

- Tool: b9_fk_render.py (samples the glTF animation, walks the node hierarchy to joint world positions, draws front X-Y + side Z-Y stick figures; blue sticks, gold head). No Blender binary exists on this VM, so verification is verified-fk-stick-render (batch-1073 precedent, ranked lowest in the draft loader).
- previews/b9-quat-Pistol_Shoot-0042.png — md5 3321249a3ac1d6b3baf8d5eb7bffac38, 52,863 B — PASS (peak frame). Two-handed forward aim with the arms snapped back/up from the aim: hands drawn ~5 cm back, forearms rotated up, elbows flared — reads as a recoil kickback in the side view, distinct from the aim frames.
- previews/b9-quat-Pistol_Shoot-0000.png — md5 e1c48e40c94d0a5faa9f58e30c523c63, 50,962 B — PASS. Two-handed forward aim at chest height, head up, feet planted — the aim start.
- previews/b9-quat-Pistol_Shoot-0625.png — md5 7dc01bbaa02cee3d0c71f17d0563cb06, 51,645 B — PASS. Identical read to t=0.0 — returned to aim.
- previews/b9-quat-Pistol_Aim_Neutral-0000.png — md5 4cf6960444a3b0c9f8be04b8cbdbdf87, 51,215 B — PASS (control). Identical read to Shoot t=0.0 and t=0.625 — the static aim hold.
- Contrast check: the peak frame is the only one of the four with the arms drawn back and elbows up; the other three are the same aim. The recoil is arms+head only — torso, hips and legs are static in all four frames, and the pistol prop is not in the staging render (honest limit, recorded in the clip notes).
- Eye-check: 4/4 viewed firsthand, PASS. Previews on disk: 209 PNGs, matching counts.previews_rendered.

## 6. Manifest + loader (the landing edit)

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf -> 5fea771be977af36996052af5091355d (edit by update_manifest_batch9.py, assertions passed before write: 127 clips, 4 pending, counts as expected, no existing quat-attack-pistol-shoot).
- New clip (appended last, id quat-attack-pistol-shoot): characters human-player/human-npc; action attack-pistol-shoot (new vocabulary word, 83 -> 84); source/staged the already-staged Godot glTF; bytes 2,459,987; format glTF; license CC0 1.0 (Quaternius UAL, free standard set); clip_name Pistol_Shoot; verification verified-fk-stick-render; preview previews/b9-quat-Pistol_Shoot-0042.png; retarget_status pending; retarget_target WH-Canonical-22; frames "0-15" (0.625s @ 24fps). fbx_frames omitted — the FBX twin's frame range was not measured this run, and 91/127 clips omit it (precedent: quat-idle/walk/run).
- Pistol_Shoot REMOVED from pending_not_wired. Pending drops 4 -> 3: intro; attack-kick (from 143_24); A_TPose.
- Manifest counts (verified firsthand after the edit): files_pulled 58 (unchanged — no new file pulled), total_bytes 115,629,453 (unchanged), clips_wired 127 -> 128, clips_verified_direct_preview 111 (unchanged), clips_verified_joint_render 10 (unchanged), clips_partial_direct_preview 5 (unchanged), clips_not_visually_verified 0, pending_actions 4 -> 3, previews_rendered 205 -> 209, clips_verified_fk_stick_render 1 -> 2. New batch9 key records the upstream re-list, the pending correction, and the guardrails.
- wiring-loader.ts md5 -> e0f9940cc2ec8c0958dcc8f4378d37a9 (header only: Batch 9 paragraph added after the batch-1073 paragraph; historical paragraphs untouched; no functional code changed — playClip resolves the new action generically).
- Staged source on disk re-verified: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B (matches the manifest `bytes` field).

## 7. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch9_land_loader_check.mts (created this run by adapting wh_batch2661_land_loader_check.mts; header names Batch 9; "attack-pistol-shoot" added to the check list).
- Run: `bun wh_batch9_land_loader_check.mts > wh_batch9_land_loader_check.log 2>&1`, rc=0.
- Diff vs the 2661 fresh log (wh_batch2661_land_loader_check.log): EXACTLY the 2 expected changes — `clips: 127 actions human-player: 87` -> `clips: 128 actions human-player: 88`, plus the one added line `attack-pistol-shoot => quat-attack-pistol-shoot | Pistol_Shoot | frames 0-15 | verified-fk-stick-render | previews/b9-quat-Pistol_Shoot-0042.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null`. Every other line byte-identical.
- Spot-checks unchanged: run => quat-run | Sprint_Loop | frames 0-16; walk => quat-walk | Walk_Loop | frames 0-32; idle => quat-idle | Idle_Loop | frames 0-60; sit => quat-sit | Sitting_Idle_Loop | frames 0-40; guard => cmu-guard-13-17 | frames 3176-3296 TRIM; dance => cmu-dance-lambada | frames 1-72; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20; sit-enter / sit-exit / talk as before; intro => null with the standing pendingReason; attack-kick => null, pendingReason null (same as the 2660/2661 logs — the pending action name is "attack-kick (from 143_24)").

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "Pistol_Shoot" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 4 — all four are Oct 25 HISTORY (batch-3 wiring notes listing Pistol_Shoot as NOT wired / pending, and the Oct 25 retarget-pass note). No sprite-run record of a Batch 9 Pistol_Shoot wiring exists; no conflict. Absence of a new record inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.28s. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/b9-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 9. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,526 before this land (snapshot ~06:13 UTC; 2662 DANCE landed during this run, after 2661's "2,525 after"), 2,528 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 115 before this land (snapshot ~06:13 UTC), 117 after this land.
- CORRECTION to the snapshot arithmetic (firsthand, added after the file first landed): 2663 GUARD landed 06:13–06:16 UTC (13,018 B, md5 8530f5448000ed25336b0ec7fb5d5b6c, mtime 2026-11-24 06:16:15 UTC) between this run's §9 snapshot and this file's write completing (mtime 2026-11-24 06:16:58 UTC). So the true sequence is 2,526/115 -> 2663 GUARD -> 2,527/116 -> this file -> 2,528/117. The 2663 worker correctly attributed the manifest change to this run's Batch 9 wiring in its own §51. This file is the 117th LAND summary in the lane home (not the 116th as the pre-correction snapshot arithmetic said).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run (see the correction above for the intervening 2663 land). This file is the 117th LAND summary in the lane home.

## 10. Verification

- Gate probes: FULL-OK (both paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk). Boot 1795499365 unchanged throughout the run. Clearance via the 05:49:25 UTC reboot, holding since ~05:50 UTC.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2661 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head moved ebfd81e1 -> a130bdf4 (PR #1855, Urban Reign) with zero candidate-dir changes.
- Sampler proof: Pistol_Shoot 16-keyframe recoil impulse confirmed firsthand (peak forearm.R 21.15 deg at t=0.0417; hands back ~5 cm; return to aim by t=0.625); batch-7 pending reason overturned on an endpoint-only comparison error.
- Loader: bun exit 0; attack-pistol-shoot => quat-attack-pistol-shoot | Pistol_Shoot | frames 0-15 | verified-fk-stick-render | previews/b9-quat-Pistol_Shoot-0042.png CONFIRMED; pendingReason null; log diff vs 2661 shows only the 2 expected changes.
- Manifest: md5 5fea771be977af36996052af5091355d; clips 128; pending 3; previews 209 on disk.
- Eye-check: 4/4 renders viewed firsthand, PASS (peak + aim + return + Aim_Neutral control).
- Live Pages: HTTP 404, 9,115 B (standing blocker; no republish — not this run's job).
- Sprite-run record: 4 historical Pistol_Shoot mentions only (Oct 25); no new sprite-run record.
- Sequencing note for the parent: the 2663 GUARD worker is in flight (dispatched ~06:13 UTC by a parallel run); its loader check log (06:14:00 UTC) already reads "clips: 128 actions human-player: 88" — it ran after this run's manifest edit (~06:12 UTC) and sees the Batch 9 manifest. Its verification is consistent with the new manifest; nothing of this run's landing conflicts with it.

## 11. End probes (firsthand, ~06:15 UTC)

- Goal hidden_files append: animw-b9-pistol-land-gate-a.txt — rc=0, tail verified.
- /tmp append: animw-b9-pistol-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795499365 — unchanged. Disk 76% used / 37G free at end.

## 12. Next step

- Next batch: 2663 GUARD (settled rotation; already in flight by a parallel worker — NOT dispatched by this run). Next unwired batch: none in this inventory (see header). The retarget pass (all 128 clips pending) remains the next genuine work, still blocked on the coordinator items in STAGE-2-SUMMARY.md / RETARGET-NOTES.md.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0). Nothing overwritten from another session.
