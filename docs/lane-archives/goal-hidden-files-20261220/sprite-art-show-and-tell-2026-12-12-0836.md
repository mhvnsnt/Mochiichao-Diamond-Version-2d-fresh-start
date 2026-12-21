# Sprite Art show-and-tell — 2026-12-12 08:36 CST

New since last sprite run (07:46 CST): no new PR, no new sprite/bake files. New sprite-relevant measurement staged by the 08:30 autonomous run.

- Live GitHub API (authenticated, rc=0): main 7c422540a83fd6438797d2a142fd8b6fd731cd32 (PR #454 merge, 2026-12-12T13:04:01Z / 07:04 CST), repo private=false, open PRs 14 [429,428,312,58,57,56,55,54,53,52,51,49,48,47], PR #455/#456 = 404 (not opened yet). PR #454: 1 file src/components/game/PixiWorldCanvas.tsx, +11/-4, 0 sprite art files, 0 file deletions.
- Sprite lane/bake unchanged: 0 files newer than 07:46 CST in sprite-art/ + sprites-bake/; recursive PNG counts renders-v2 44, sheets-v2 54, sheets-rigged 127, rigged 206. Lane files unchanged (sprite-art-lane-log.md 2026-11-17, CHECKPOINT-V2-VERIFICATION.md 2026-10-27, CHECKPOINT-COORDINATOR.md 2026-10-26).
- Running workers: 0 active (subagent.list).
- NEW measurement (autonomous 08:30 log, hidden_files/autonomous-continue-run-20261212-0830.md): human NPC scale — player A cell 29x62 at 1.3 tile = 0.59w x 1.26h tile; player D 31x63 = 0.63 x 1.28; Hex 39x59 at 1.25 = 0.76 x 1.15; Aeon 64x64 at 1.25 = 1.25 x 1.25 (figure fills cell). Heights already match player; Aeon width is cell-content proportions, shrinking to match width would dwarf height. No code change — atlas cell-content decision for Mars, 0/1 = 0% decided. Aeon sheet: ~/workspace/mochiichao-work/human-characters/in-game-sheets/aeon-atlas-64x64.png
- Follower name/sprite mismatch re-checked in code: sprite speciesId and talk name both from same followerLead object — no code mismatch found.
- Phase A still gated on Mars gate-definition decision (32/46 = 69% per 05:56 run). No worker spawned: owed items are Mars-decision-gated / already in autonomous lane queue; spawning would duplicate.
- No playable claim: phone-size playtest still 0/1 = 0%.
