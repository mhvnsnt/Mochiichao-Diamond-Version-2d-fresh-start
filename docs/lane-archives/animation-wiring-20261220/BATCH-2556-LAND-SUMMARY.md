# BATCH 2556 — RUN — LAND SUMMARY

- Batch: 2556 RUN
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 05:28–05:29 CST / 11:28–11:29 UTC
- Rotation (parent dispatch): 2552 ATTACK-PUNCH -> 2553 DANCE -> 2554 GUARD -> 2555 SIT -> 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE (settled labels)
- Label: RUN under the SETTLED labels. The workers' offset-cycle label WALK for 2556 is WRONG (adjudicated 2026-11-20 ~23:49 CST: the offset cycle predicts 2568 GUARD, contradicted by the landed BATCH-2568-SUMMARY.md WALK; rotation-frame records under the wrong numbers are NOT passes for slots 2556/2557/2558). This run lands 2556 RUN only — no WALK clip verified as the batch clip, no WALK landing claimed.
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 500th home-landed / 529th consecutive on the parent batch-number basis (2555 SIT landed 499th/528th; +1 batch = 500th/529th). Known +1 basis dispute (2533-derived 501st/530th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently — frames preserved, not merged.
- Landing filename: BATCH-2556-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2556-SUMMARY.md exists on home — the event-54/event-55 check-only records for 2556 were /tmp-only and were destroyed by reboots #49/#50. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 55 CLEARED via VM reboot #50 (boot Nov 21 11:08 UTC; prior boot Nov 21 05:47 UTC, reboot #49). No new collapse. /tmp was wiped by reboot #50 — all event-54/event-55 check-only records destroyed, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2556a/b FULL-OK ~05:28 CST: home-root create rc=0, home-root append rc=0 (probe file ~/probe-2556a-home.txt, tail verified); lane-home create rc=0, lane-home append rc=0 (probe file western-heart-anims/probe-2556a-lane.txt, tail verified); goal hidden_files create rc=0, hidden_files append rc=0 (probe file hidden_files/probe-2556a-hidden.txt, tail verified); 5,500 B bulk write hidden_files/worker-bulk-2556.txt rc=0, 5,500 B exact, md5 `73ecdebbcb83e59af456ece2d027a6d4`. Parent's own gate probes 0527a/b FULL-OK ~05:27 CST + parent 5,500 B bulk write hidden_files/parent-bulk-0527.txt rc=0, md5 `23350b3e` — verified present on disk by this worker. Disk 76% / 37G free.
- No EDQUOT anywhere; boot unchanged at run start (Nov 21 11:08 UTC, reboot #50).
- Prior 2555 SIT landed before this run started (BATCH-2555-LAND-SUMMARY.md present, 14,823 B, md5 `ca9ef8965673741d0c415ee484c31011` per parent dispatch); no parallel worker in flight for 2556.

## Duplicate check

- Before start: BATCH-2556-LAND-SUMMARY.md absent; BATCH-2556-SUMMARY.md absent (no check-only file on home for 2556 at all).
- Re-checked immediately before landing (~11:29 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2419. No parallel worker in flight for 2556. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/fetch_wh2556.py, rc=0 (exit 0). Uses the connector helper's `read` subcommand (authenticated GitHub API, surrogate credential mechanism). No credentials in commands/logs.
- Western-heart main head UNCHANGED since the 2555 run: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1 (2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 43 — [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803] — same set as 2555 (API returns newest-first; 2555 listed ascending). No PR merged since 2555.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2556_land_fresh_upstream.json, 65,644 B, md5 `523f92dab8756b751bea87fd6da5fa6e`. Normalized comparison (name/sha/size/type per entry) vs the 2555 baseline: ALL 6 DIRS IDENTICAL. No upstream animation change.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548/2555. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## RUN clips (settled: loader resolves to the Quaternius Sprint_Loop)

- 2 run clips in the manifest:
  - quat-run (settled, loader-resolved) — action `run`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Sprint_Loop", frames 0-16. Verification: verified-direct-preview. Preview: `previews/run.png`, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`.
  - cj-run-02-03 — 02_03 (cape-jones motion), frames 1-? (manifest: clip_name "02_03 (cape-jones motion)"), staged 135,012 B on disk (matches manifest bytes), md5 `9b8f22e8` (first 8), preview `previews/b5-run-0203-88-side.png` (332,679 B, md5 `f181f997392b69949674b4c00ca00eec`), verified-direct-preview. CMU motion only; baked run.glb never pulled (RESTRICTED).
- Both RUN staged files and both RUN preview md5s reproduce the 2551 RUN landed record's values exactly (full preview md5s match).

## Loader check (firsthand)

- Script: /tmp/wh_batch2556_land_loader_check.mts (2555 script recreated — /tmp was wiped by reboot #50 — plus pendingReason run), run with bun 1.4.4, EXIT 0. Log: /tmp/wh_batch2556_land_loader_check.log.
- `playClip(m, "human-player", "run")` => clip quat-run, clip_name Sprint_Loop, frames 0-16, verification verified-direct-preview, preview previews/run.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "run")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header and the 2555 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548/2555.
- Spot checks match 2555 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, both RUN previews viewed)

- `previews/run.png` (375,270 B, md5 `448f38ba530accb837cbf80d920beece`) — REPRODUCED exactly from the 2551 RUN landed record (eye `448f38ba`, not copied). Seen: orange mannequin in a full sprint — body leaned sharply forward, one leg extended back off the ground (airborne phase), arms bent and pumping in running position, head bowed forward. Unambiguously a run — not walk (airborne, no foot planted, forward lean of travel), not idle (dynamic stride), not sit (standing, airborne), not attack-punch (no arm extended as a strike), not guard (no fists raised defensively), not dance (no posed gesture). PASS.
- `previews/b5-run-0203-88-side.png` (332,679 B, md5 `f181f997392b69949674b4c00ca00eec`) — REPRODUCED exactly. Seen: grey FK stick figure, side view, mid-stride at frame 88 of CMU 02_03 — legs in a running stride (one forward, one back), arms bent in a running pump. Unambiguously a run. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2556-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2556-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2556-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2419 (2408 plain SUMMARY + 11 LAND) -> AFTER 2420 (2408 plain SUMMARY + 12 LAND). Net +1 = this landing only; no concurrent landing during the run.
- No check-only BATCH-2556-SUMMARY.md exists on home (event-54/event-55 records were /tmp-only, destroyed by reboots #49/#50) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2557-2567 (11 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. RUN (quat-run / Sprint_Loop, frames 0-16) verified firsthand end to end: upstream animation dirs identical (normalized vs 2555 baseline) with the western-heart head unchanged at e82d76bf (no PR merged since the 2555 run; open PRs 43, same set), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with run resolving to the correct clip, pendingReason null, both RUN previews eye-checked PASS with md5s reproduced exactly from the 2551 RUN landed record. Event-55 clearance verified firsthand (this run's probes 2556 FULL-OK, 5,500 B bulk rc=0); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2556-LAND-SUMMARY.md (this file, staging copy)
- /tmp/fetch_wh2556.py
- /tmp/wh_batch2556_land_loader_check.mts + /tmp/wh_batch2556_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2556_land_fresh_upstream.json (65,644 B, md5 523f92dab8756b751bea87fd6da5fa6e)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2556-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: ~/probe-2556a-home.txt, western-heart-anims/probe-2556a-lane.txt, hidden_files/probe-2556a-hidden.txt, hidden_files/worker-bulk-2556.txt

## Next

- Next batch: 2557 ATTACK-PUNCH (501st home-landed / 530th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2557-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
