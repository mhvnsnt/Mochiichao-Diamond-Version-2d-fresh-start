# Sprite Art show-and-tell run — 2026-10-27 ~10:00 CDT (scheduled 09:46 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-0856.md (main ae1d97e33eb2020e0e490d744f2572e6ed75ae64, PR #291 merged, PR #290 open).

## NEW since the 08:56 run — main head jumped, 13 PRs merged, PR #296 OPENED (sprite-lane, ungated)
- Live main verified via GitHub API (JSON saved alongside this file).
- New main head: 53b98cd399ae0cecdeb10b5e4356a990c34093b8, 2026-10-27T14:59:13Z (09:59 CDT), merge of PR #297.
- Merges in this interval (all API-verified, merge SHA + files + additions/deletions):
  - #294 MERGED 14:40:24Z: "Pull-everything-then-swap rule doc (rebased on current main, no file deletions)", 2 files, +38/−0, merge SHA 54b5e21c957d6ab9533818184177579cef6c5692.
  - #290 MERGED 14:48:46Z (was OPEN at 08:56): "UI Art: Day/Night Activation overlay spec + wiring plan (Mars verdict 2026-10-27, docs only)", 2 files, +845/−0, merge SHA 983d7e748d0bd5c72cc5144ab72aa6e9d871ec7a.
  - #295 MERGED 14:48:34Z: "All-sources wiring docs: cross-gen mapping + coordinator reports (docs only)", 11 files, +3,357/−0, merge SHA f1b598afef18d4a59f3b2ea4ba29c6bc4fd18e34.
  - #154 MERGED 14:48:56Z: "docs: UI lane research finish — Yellow intro + Diamond title logic + color lab studies", 3 files, +462/−0, merge SHA 53067b6b25fba77bf0a69557ae1f55f09fd5fb14.
  - #153 MERGED 14:49:06Z: "UI Art: day/night menu spec + variants sketch (spec only, not wired)", 2 files, +169/−0, merge SHA 17e6c29a6544d2e474339a9bb4176eea6e00fe16.
  - #157 MERGED 14:49:17Z: "UI Art: interchangeable title-screen preset assembly (definitions only, 10 presets)", 3 files, +639/−0, merge SHA dde37f675ead292923504aecbd53f58034c468ef.
  - #98 MERGED 14:49:28Z: "Data-driven JSON core: species/moves/learnsets/evolutions/trainers/encounters + schemas (additions only)", 17 files, +4,781/−0, merge SHA 2e9a6178b70189390b75cd259da09af8c96d7781.
  - #96 MERGED 14:49:39Z: "Add music system + 35-45-track soundtrack plan (plan section 5)", 4 files, +1,912/−0, merge SHA 1c9b347d34491c4ce9f650d23089e5e09d53dc77.
  - #249 MERGED 14:49:50Z: "Phase 4: every other system + workspace mods (additions only, not merged)" [title is stale — API says merged], 7 files, +814/−0, merge SHA bb9f289865e75ee0cedb34c4e01dea9f3b0e915e09d53dc77.
  - #155 MERGED 14:50:11Z: "Creator Phase 2: video export + open-source asset wiring for intro/start creators", 8 files, +1,164/−106, merge SHA 9f44c6ceaff3832a39afa0151e8fbf8a64f95094.
  - #233 MERGED 14:50:22Z: "Cloud shape fix: calibrated frame lands original puffy cloud on locked box (transform only)", 2 files, +50/−14, merge SHA 8c4b648b10007b89d233f1a8c882bf9baf23c273.
  - #206 MERGED 14:51:08Z: "UI Art: panel text exact — left margins, measured sizes, derived spacing", 2 files, +30/−13, merge SHA 3060806459f2c78288a4e62f5862ab6b3f026f5c.
  - #214 MERGED 14:51:18Z: "Formula symbols v2 + logo emblems (Mars: stop cheating, follow the formula)", 4 files, +578/−330, merge SHA 71584176af10ec3127054bd7ae937539c54a9589.
  - #297 MERGED 14:59:14Z: "Trainer teams data: all 265 rows", 2 files (src/lib/trainerTeams.ts +4889, tests/trainer-teams.test.ts +27), +4,916/−0, merge SHA 53b98cd399ae0cecdeb10b5e4356a990c34093b8 (= new main head).
- NOT new this interval: #293 (Sound Creator + Music Creator, merged 14:14:33Z) was already on main at the 08:56 run's head — do not re-report it as new.
- PR #296 OPENED, NOT merged — SPRITE LANE, DO NOT MERGE YET: "[UNGATED — DO NOT MERGE YET] Docs: sprite lane disc-to-repo audit + Mars-word dossier 2026-10-27", 2 files, +727/−0, head 114a6d0ef96cf3a4af941f6054d34e72cbb87976. Files: sprite-art/MARS-WORD-DOSSIER-20261027.md (+585) and sprite-art/PUSH-THEN-CLEAN-AUDIT-2026-10-27.md (+142). Present as staged/audit docs only, never as shipped.
- Open PR count: 21 → 11. Still open, unchanged: #282 (CI + test budgets), #261, #260, #256, #215, #212, #199, #186 (HELD), #167, #92, plus new #296. #92 (pull-everything rule) remains open even though #294 merged a rebased doc version — do not conflate them.
- Merged ≠ live until Pages rebuild + playtest — do NOT claim playable from any of these alone. No build/deploy/playtest was run or verified by this check.

## UNCHANGED since the 08:56 run — lane files, bake counts, Gabu hand fix
- Lane log: last content entry still 2026-10-27 ~09:16 CDT (push-then-clean rule); mtime 09:19 CDT is a metadata touch with no new content entry found by grep. CHECKPOINT-V2-VERIFICATION.md unchanged (2026-10-27 01:19 CDT), CHECKPOINT-COORDINATOR.md unchanged (2026-10-26 03:37 CDT).
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27 files, sheets-rigged/gabu/renders/ 31 files, rigged/v2-proof/ 67 files.
- Gabu hand fix: NO progress, second consecutive no-progress run (08:56 run was the first). Correct path is ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/ (not rigged/gabu-handfix-20261027/). bake_run.log still ends at glTF import finished 13:14:49Z (08:17 CDT), renders-fixed/ still EMPTY (0 files), diff npz unchanged (08:06 CDT, 64,579 changed verts), no Blender process running. Hand-moving GIF re-send still owed.
- Disk: 5.3 GB free / 95% used at this run (was 2.8 GB free / 98% at 08:56) — easing, not cleared. Do not quote the old 30 MB / 58 MB figures as current.

## Spawn decision — ONE checkpointed continuation spawned for the Gabu hand fix
- Condition met: no worker + no progress for 2 consecutive runs (08:56 + this run), disk improved to 5.3 GB free. First spawn attempt failed on a transient DB pool timeout; retry succeeded (agent dispatched, pending init at write time — no result yet, no ETA promised).
- Brief: single Blender only, gated on no other Blender running + ≥2 GB free, apply existing diff to a NEW local GLB only, first-render-on-disk proof required, checkpoint to sprites-bake/gabu-handfix-20261027/continuation-20261027-0949.md, NO PR, NO git ops, NO GLB upload, NO deletions, NO second Blender, NO relaunch loops.
- No other worker spawned this run. The hand-fix bake result is NOT claimed here — it arrives via the dispatched agent.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. Main head moved ae1d97e3 → 53b98cd3 (09:59 CDT) with 13 merges in the interval — list them with file counts above; the sprite-lane-adjacent ones are #294 (rule doc), #295 (all-sources wiring docs), #297 (trainer teams data, 265 rows), plus the UI Art spec/docs merges (#290, #153, #154, #157, #206, #214, #233) and data/music/creator merges (#98, #96, #155, #249). Merged ≠ live until Pages rebuild + playtest.
  2. PR #296 OPENED, DO NOT MERGE YET — sprite lane disc-to-repo audit + Mars-word dossier, 2 files, +727/−0. Show the dossier/audit files; present as staged, not shipped.
  3. Gabu hand fix: still STALLED (0 fixed frames, log frozen 08:17 CDT) — one checkpointed continuation has been dispatched this run; do NOT present the hand fix as done, and do NOT re-report #291/#288/#292 as new.
- Do NOT re-report #293 as new (already on main at 08:56). Do NOT claim playable from any merge in this run.
- Still owed, not new: #282 open; #296 ungated; pass1-vs-2c re-bake decision; back view absent; Dorowani hurt FIXED-variant packaging + player 30° ship (workers elsewhere); Gabu hand/finger fix application + bake + hand-moving GIF re-send (continuation dispatched this run).
- Not proven by this run: build + deploy + live playtest for any merge listed — do not claim playable from any of them alone.
