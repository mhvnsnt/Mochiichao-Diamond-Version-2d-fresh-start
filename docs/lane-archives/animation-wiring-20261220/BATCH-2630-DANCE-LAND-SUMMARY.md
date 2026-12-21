# BATCH 2630 DANCE — LAND SUMMARY

- Run: animation-wiring worker, batch 2630 DANCE, 2026-11-23 ~04:40 CST autonomous-continue run (worker series animw-2630dance-land-0440).
- Rotation: 2629 ATTACK-PUNCH -> 2630 DANCE -> 2631 GUARD.
- Verdict: **LAND PASS** — all gates verified firsthand in this session; nothing adopted from any other session's claims.
- Prior batch: 2629 ATTACK-PUNCH landed immediately before this dispatch — BATCH-2629-ATTACK-PUNCH-LAND-SUMMARY.md, 9,735 B, md5 09492583953b0a5260b9e1d9e6011aba, verified firsthand this session. Precedent 2625 DANCE: BATCH-2625-DANCE-LAND-SUMMARY.md, 15,771 B, md5 de6ede8d68fc5454c178d56f2b3659d4, verified firsthand this session.
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~79 minutes before this run started — the SAME boot as the 2616 through 2629 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.

## 1. Duplicate guard (firsthand, start of run + re-checked immediately before landing)

- Searched for any BATCH-2630* or *2630* file in the lane home, /tmp, home root, and goal hidden_files: NONE found in any of the four locations at run start.
- No 2630 land worker visibly in flight (ps check: no matching process).
- Re-checked immediately before landing: no 2630 land file existed — only this run's own fetch_upstream_2630_land.py and wh_batch2630_land_loader_check.mts/.log.
- Result: NOT a duplicate. Proceeded to land.

## 2. Gate probes (worker series animw-2630dance-land-0440, firsthand)

- Probe (a) goal hidden_files `parent-probe-2630dance-land-a.txt`: create rc=0, append rc=0, tail verified by read-back ("animw-2630dance-land-0440a append verified").
- Probe (b) /tmp `parent-probe-2630dance-land-b.txt`: create rc=0, append rc=0, tail verified by read-back ("animw-2630dance-land-0440b append verified").
- Bulk write: exactly 5,500 B of 'x' in hidden_files `parent-bulk-2630dance-land.txt`, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same md5 as prior bulk writes — identical content, expected).
- Probe md5s at start: (a) b8d8b4f48f94bf5a45be19d3d0b248dd, (b) ef915827c54d1b44c1d6b69976eb6f87.
- Gate result: **FULL-OK** both paths. No EDQUOT, no write failure anywhere in this run.

## 3. Upstream re-verification (firsthand, via custom.github-api connector route)

- Script: `fetch_upstream_2630_land.py` in the lane home, adapted from `fetch_upstream_2629_land.py` by sed 2629->2630, then 2628->2629, then ATTACK-PUNCH->DANCE (safe order — the 2629-run collision order was avoided).
- Pre-run grep check: BASELINE is `wh_batch2629_land_fresh_upstream.json`, OUT is `wh_batch2630_land_fresh_upstream.json` in goal hidden_files — correct, no collision; no direct edit needed.
- Ran via `python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py` (read subcommand), exit rc=0.
- Fresh fetch: 6 dirs, 62 entries total (AshLane-prototype/public/motion/ual 5, cape-jones/mocap-cmu 15, cape-jones/mocap-sit 2, western-heart/anims/show/cape-jones 13, western-heart/cmu-mocap/fighting 16, western-heart/game/assets/anim/oss/community 11).
- Entry-level comparison (name/sha/size/type, normalized) vs the 2629 baseline: **ALL entries identical, 62/62, 0 changed**. Fresh file md5 624099ffcbf609e540dd7239aad7c87d — identical to the 2629 baseline md5 624099ff.
- Main heads (via the same connector route): western-heart 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa (2026-11-23T07:07:02Z, "Merge pull request #1848 ... Canon sync 20"), fresh-start 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (2026-11-22T15:53:40Z, "Merge pull request #430 ... HANDOFF.md: repo pickup d") — both UNCHANGED from the 2625/2629 precedent.

## 4. Loader check (firsthand, bun)

- Script: `wh_batch2630_land_loader_check.mts` in the lane home, adapted from the 2629 loader check (header updated to batch 2630 DANCE; same settled spot-check set). Log: `wh_batch2630_land_loader_check.log`.
- bun exit 0. Log diff vs `wh_batch2629_land_loader_check.log`: IDENTICAL.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null — CONFIRMED.
- Spot-checks (all match 2629/2625): run quat-run 0-16, walk quat-walk 0-32, idle quat-idle 0-60, sit quat-sit 0-40, guard cmu-guard-13-17 3176-3296 TRIM, attack-punch quat-attack-punch 0-20, sit-enter 0-31, sit-exit 0-24, talk quat-talk 0-70 — all verified-direct-preview, pendingReason null. intro => null with the standing pendingReason (no bow/walk-in/taunt segment exists; no segment invented). attack-kick => null, pendingReason null (unwired, standing).
- Manifest counts from loader: clips 127, actions human-player 87 — unchanged.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- DANCE family in the manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches (CMU lambada BVH + Quaternius glTF + cape-jones 15_04 BVH).
- Batch clip sources on disk (sizes + md5s match the 2620/2625 precedent exactly):
  - staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh, 17,068,089 B, md5 e93dd8957e288edb156041208f80288e.

## 6. Eye-check — DANCE family, 5 preview files viewed firsthand

The manifest registers 3 DANCE-family clips with 5 preview files (quat-dance carries 3 frames per its manifest note). All 5 previews viewed firsthand in this session, all PASS.

1. previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure, one arm raised high, other arm out to the side, legs in a stepping split — reads as a dance step (frame 36 of the 72-frame lambada loop).
2. previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS. Orange mannequin, mid-frame standing step, arms slightly out — per the manifest's own note the mid-frame alone reads as a standing step, which is why the 0.25/0.75 frames below carry the dance read.
3. previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, stepping with arms swinging out.
4. previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, opposite step, arms out — the 0.25/0.75 pair shows the alternating dance steps.
5. previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. FK stick render (front + side), source frame 12800 of the 15_04 dance window: crouched wide-stance dance dip, hips low (~12.3), one hand above head (~22.3), feet near ground — matches the batch-1073 record exactly.
- Eye-check: 5/5 viewed firsthand, all PASS. All 5 md5s/sizes match the 2625/2620 precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): every dance frame shows a raised arm / stepping split / crouched dip, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2630" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2630 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.47s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2630-pages-animw-0440.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,494 (was 2,493 before this land — matching the 2629 summary's "2,493 after").
- LAND-only (BATCH-*-LAND-SUMMARY.md): 83 (was 82 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616 through 2629 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2629 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; log identical to 2629.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2620/2625 sizes/md5s.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2625/2620 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,493 before this land — matching the 2629 summary's "2,493 after" — and is 2,494 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2630dance-land-0440, ~10:43 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files b54393c24c95e888c94874b0559e0c20, /tmp dff4badac51273c4ecd2434f487022e2). Note: the appended label text reads "10:45UTC" while the run clock read ~10:43 UTC at append time; the md5s above are the verified post-append values.
- Boot btime at end: 1795425796 — unchanged. Disk at end: 76% used / 37G free (/home/hatch), /tmp 493M free.
- This land file: BATCH-2630-DANCE-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2625/2629 precedent).

## 11. Next batch

- Next: 2631 GUARD (rotation 2629 ATTACK-PUNCH -> 2630 DANCE -> 2631 GUARD).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs.
