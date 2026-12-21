# BATCH 2631 GUARD — LAND SUMMARY

- Run: animation-wiring worker, batch 2631 GUARD, 2026-11-23 ~04:47 CST autonomous-continue run (worker series animw-2631guard-land-0447).
- Rotation: 2630 DANCE -> 2631 GUARD -> 2632 WALK.
- Verdict: **LAND PASS** — all gates verified firsthand in this session; nothing adopted from any other session's claims.
- Prior batch: 2630 DANCE landed immediately before this dispatch — BATCH-2630-DANCE-LAND-SUMMARY.md, 11,805 B, md5 eaacd5ff (per the 2630 summary's own record; file read firsthand this session). Precedent 2626 GUARD: BATCH-2626-GUARD-LAND-SUMMARY.md, read firsthand this session.
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~84 minutes before this run started — the SAME boot as the 2616 through 2630 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2631 GUARD (… 2629 ATTACK-PUNCH -> 2630 DANCE -> 2631 GUARD, named as next by the 2630 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630 summaries, unchanged.)

## 1. Duplicate guard (firsthand, start of run + re-checked immediately before landing)

- Searched for any BATCH-2631* or *2631* file in the lane home, /tmp, home root, and goal hidden_files: NONE found in any of the four locations at run start.
- No 2631 land worker visibly in flight (ps check: no matching process).
- Re-checked immediately before landing: no 2631 land file existed — only this run's own fetch_upstream_2631_land.py and wh_batch2631_land_loader_check.mts/.log, probe files, and the Pages curl output.
- Result: NOT a duplicate. Proceeded to land.

## 2. Gate probes (worker series animw-2631guard-land-0447, firsthand)

- Probe (a) goal hidden_files `parent-probe-2631guard-land-a.txt`: create rc=0, append rc=0, tail verified by read-back ("animw-2631guard-land-0447a append verified").
- Probe (b) /tmp `parent-probe-2631guard-land-b.txt`: create rc=0, append rc=0, tail verified by read-back ("animw-2631guard-land-0447b append verified").
- Bulk write: exactly 5,500 B of 'x' in hidden_files `parent-bulk-2631guard-land.txt`, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same md5 as prior bulk writes — identical content, expected).
- Probe md5s at start: (a) 6ee574f6aaf49200da7edeb5c59c4b96, (b) 2ed3eb2613426acb74ae997eb95e4ec3.
- Gate result: **FULL-OK** both paths. No EDQUOT, no write failure anywhere in this run.

## 3. Upstream re-verification (firsthand, via custom.github-api connector route)

- Script: `fetch_upstream_2631_land.py` in the lane home, adapted from `fetch_upstream_2630_land.py` by sed 2630->2631, then 2629->2630, then DANCE->GUARD (safe order — the 2629-run collision order was avoided).
- Pre-run grep check: BASELINE is `wh_batch2630_land_fresh_upstream.json`, OUT is `wh_batch2631_land_fresh_upstream.json` in goal hidden_files — correct, no collision; the 3 remaining "2630" strings in the script are the intended baseline references (docstring + print label + BASELINE path).
- Ran via `python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py` (read subcommand), exit rc=0.
- Fresh fetch: 6 dirs, 62 entries total (AshLane-prototype/public/motion/ual 5, cape-jones/mocap-cmu 15, cape-jones/mocap-sit 2, western-heart/anims/show/cape-jones 13, western-heart/cmu-mocap/fighting 16, western-heart/game/assets/anim/oss/community 11).
- Entry-level comparison (name/sha/size/type, normalized) vs the 2630 baseline: **ALL entries identical, 62/62, 0 changed**. Fresh file md5 624099ffcbf609e540dd7239aad7c87d — identical to the 2630 baseline md5 624099ff.
- Main heads (via the same connector route): western-heart 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa (2026-11-23T07:07:02Z, "Merge pull request #1848 ... Canon sync 20"), fresh-start 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (2026-11-22T15:53:40Z, "Merge pull request #430 ... HANDOFF.md: repo pickup d") — both UNCHANGED from the 2626/2630 precedent.

## 4. Loader check (firsthand, bun)

- Script: `wh_batch2631_land_loader_check.mts` in the lane home, adapted from the 2630 loader check (header updated to batch 2631 GUARD; same settled spot-check set). Log: `wh_batch2631_land_loader_check.log`.
- bun exit 0. Log diff vs `wh_batch2630_land_loader_check.log`: IDENTICAL.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh | pendingReason: null — CONFIRMED.
- Spot-checks (all match 2630/2626): run quat-run 0-16, walk quat-walk 0-32, idle quat-idle 0-60, sit quat-sit 0-40, dance cmu-dance-lambada frames 1-72 (preview 36), attack-punch quat-attack-punch 0-20, sit-enter 0-31, sit-exit 0-24, talk quat-talk 0-70 — all verified-direct-preview, pendingReason null. intro => null with the standing pendingReason (no bow/walk-in/taunt segment exists; no segment invented). attack-kick => null, pendingReason null (unwired, standing).
- Manifest counts from loader: clips 127, actions human-player 87 — unchanged.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- GUARD family in the manifest: 3 clips (cmu-guard-13-17, quat-guard-enter, ual2-guard-sword). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches (CMU 13_17 BVH + Quaternius glTF + UAL2 GLB).
- Batch clip sources on disk (sizes + md5s match the 2626 GUARD precedent exactly):
  - staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 808fb346d6bdf8bc2f29394283519d45.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.

## 6. Eye-check — GUARD family, 3 preview files viewed firsthand

The manifest registers 3 GUARD-family clips with 3 preview files. All 3 previews viewed firsthand in this session, all PASS.

1. previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure, staggered stance, both arms raised with fists up in front of face/chest, torso upright — reads as a held guard (frame 3236 of the 3176-3296 trim).
2. previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised at face, stepping forward — reads as a guard entry, distinct from the held guard above.
3. previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin, knees bent, one arm forward-down, other arm back — sword block stance (prop absent; guard arm pose only), per the manifest note.
- Eye-check: 3/3 viewed firsthand, all PASS. All 3 md5s/sizes match the 2626 GUARD precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): every guard frame shows fists raised at face/chest or a block stance, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), dance (raised arm / stepping split / crouched dip), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2631" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2631 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.28s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2631-pages-animw-0447.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,495 (was 2,494 before this land — matching the 2630 summary's "2,494 after").
- LAND-only (BATCH-*-LAND-SUMMARY.md): 84 (was 83 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616 through 2630 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2630 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; log identical to 2630.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2626 sizes/md5s.
- Eye-check: 3/3 viewed firsthand, all PASS, md5s/sizes match the 2626 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,494 before this land — matching the 2630 summary's "2,494 after" — and is 2,495 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2631guard-land-0447, ~10:49 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 2938d8a9f7cf68e58e8cf2af8e631fcf, /tmp 8baa1ca9dc46c08b642c36ac918c2a17).
- Boot btime at end: 1795425796 — unchanged. Disk at end: 76% used / 37G free (/home/hatch), /tmp 493M free.
- This land file: BATCH-2631-GUARD-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2630/2626 precedent).

## 11. Next batch

- Next: 2632 WALK (rotation 2630 DANCE -> 2631 GUARD -> 2632 WALK).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs.
