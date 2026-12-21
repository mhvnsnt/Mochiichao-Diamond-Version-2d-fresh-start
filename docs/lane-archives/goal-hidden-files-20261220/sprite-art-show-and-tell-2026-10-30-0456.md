# Sprite Art show-and-tell check — 2026-10-30 04:56 CDT

REPORTABLE — main moved again, and a sprite-adjacent PR merged. No new local sprite art, so no art image attached.

## Live repo (GitHub API, mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start)
- Main MOVED: a58bc72d378c0ecd4351f2f0b305b978067b1d23 (04:46 head) → f6c121f588f6fa0cac8c6eb4be3d337007163ada (2026-10-30T09:55:22Z, 04:55:22 CDT), pushed_at 2026-10-30T09:55:22Z.
- Main tree: 21,264 → 21,415 entries (+151). src/assets/sprites-2d/ UNCHANGED at 233/233 = 100% by path, Dorowani 11 paths, sprites-2d dir listing 53. Zero files under src/assets/sprites-2d/ in the a58bc72...f6c121f5 compare (257 files total) — sprites-2d NOT claimed blob-identical, only path-count unchanged.
- Merges in this window: Train PRs 2–12 merged, i.e. closed PRs #15, #16, #18, #19, #20, #21, #22, #23, #24, #25, #26 (11 merges). Final head f6c121f5 is the merge of PR #26 "Train PR 12 — Item-meaning addendum".
- SPRITE-ADJACENT MERGE — PR #16 "Train PR 3 — Back-sprites + the gate (back-choice correction state)", merge commit 58319abe1bbefa072388e4b2bc8572d541170bed, 26 files:
  - NEW back-cut art: src/assets/sprites/gearkid/gearkid-back-cut.png + gearkid.manifest.json; src/assets/sprites/mechapion/mechapion-back-cut.png + mechapion.manifest.json.
  - Modified sprite manifests: 15 locked atlas manifests (chromejaww, cragarm, dorowani, duskfiend, finblade, gabu, gearkid, mechapion, quakehound, razorgater, reaperdile, shellguard, sproutle, stormtalon, wispkin) + src/assets/sprites/dorowani/dorowani.manifest.json and src/assets/sprites/gabu/gabu.manifest.json (72+/57- each).
  - Gate/wiring: src/lib/backSpriteGate.test.ts (new), src/lib/spriteSheets.ts + spriteSheets.test.ts, src/lib/creatureAnimation.ts, src/components/game/CreaturePortrait.tsx.
  - NOTE: these are src/assets/sprites/ and src/assets/sprite-atlases/, NOT src/assets/sprites-2d/ and NOT the local sprite-art lane's bake dirs. The lane's Dorowani/Gabu bake counts below are unchanged, and no Dorowani walk/hurt version call was made by this merge.
- Open PRs: 12 → 13. #1–#12 unchanged (same titles/branches/head SHAs, incl. sprite-adjacent new #2 white-box sprite keying, still unmerged, head ffbf78bf). NEW open #17 "train: stub-kill foundation (honor, living world, drops, encounters, field techniques, greetings, shop pricing)", head train-2026-10-30/pr0-foundation 8c738d42, unmerged. Old PRs #99/#100/#101 still 404; old #4 still resolves to the re-created anime-movement PR.
- Consequence for the sprite lane: the Gabu #150 relabel PR base moved AGAIN (a58bc72 → f6c121f5). Its 10-file diff must be recomputed against f6c121f5 before any PR — and now against manifests that PR #16 itself modified (dorowani/gabu manifests), so the re-diff must also re-check whether #16 already changed any of the 10 staged relabel files' targets. No relabel PR opened in this run.

## Local sprite lane UNCHANGED
- 319 files total, identical to 04:16/04:26/04:36/04:46: sheets-v2 56 + sheets-rigged 136 + rigged/v2-proof 67 + Gabu #150 relabel staging 60.
- Renders: sheets-rigged Dorowani 27/27, Gabu 31/31; renders-v2 22 Dorowani + 22 Gabu PNGs (44 total).
- 0 files newer than 04:46 CDT in sprites-bake/ or sprite-art/.
- Lane log 2026-10-27 14:19, CHECKPOINT-COORDINATOR.md 2026-10-26 08:37, CHECKPOINT-V2-VERIFICATION.md 2026-10-27 06:19 — all unchanged.
- No worker running (subagent list empty); pgrep matched only this check's own shell, no Blender/bake process.

## No continuation spawned
- Owed items remain authorization/Mars-decision-gated: Gabu relabel PR (10-file scope, authorization + re-diff against new main f6c121f5 still owed, now complicated by PR #16's manifest changes), Dorowani walk/hurt version call, #99 stack re-verification on the new main. The 2+-run continuation rule does not fire: these are gated on Mars authorization/decision, not on an idle worker, and pushing a relabel PR against a just-moved base without recomputing the diff would violate the gate.
- No art image attached: no new sprite sheet landed locally; the two new back-cut PNGs are on main (paths above) but were not downloaded/eye-checked by this run — do not present them as lane-verified art.
- Playable NOT claimed: no build/deploy/live-playtest pass by named step in this check.
- Check files: sprite-art-show-and-tell-2026-10-30-0456.json / -check.py / .md in goal hidden_files/.
- Daily log entry appended to ~/memory/2026-10-30.md.
