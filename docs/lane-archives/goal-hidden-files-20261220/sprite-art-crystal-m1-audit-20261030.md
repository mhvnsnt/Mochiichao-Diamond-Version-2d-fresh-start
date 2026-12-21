# Sprite-lane Crystal m1 audit — 2026-10-30

Authorized by Mars 2026-10-30 ~20:24 CDT ("work needs to start going to m1 and Mochiichao Crystal 100%").
READ-ONLY audit. No pushes, no PRs, no merges, no deletions, no work-clone changes, no src/assets changes.

Method (same as the Black 2 lane's m1 port report): full recursive GitHub tree API for
each target, path + blob-SHA comparison. Code search NOT used (stale for the new repos).
Baseline: fresh-start main. Every claim below is a verified blob SHA, not a path-presence guess.

## Heads verified by API this run

- Fresh-start main: `52ce76b677a2d674dbbb82b8b952b5148980188e`, tree 21,553 entries
- Crystal main: `a7c0f9770eb54948d24956030d57f9dc93a350d0`, tree 26,615 entries
- Crystal feat/m1-playable-start: `bd0fdc8aa30074b7b5c8374ae6c3a5b25e91b840`, tree 26,548 entries
- Crystal feat/m1-dojo1-playthrough: `652408e11d6f9cf82e2da9cc6be26ba05f31c699`, tree 26,559 entries
- Crystal feat/m1-cover: `652408e1` (same head as dojo1), tree 26,559 entries
- Fresh-start feat/m1-playable-start: `1a3b06fd1824d5c0466aa14e0e2e31c960295088` (checked for comparison)
- Fresh-start feat/m1-dojo1-playthrough: `e60576ffb3bd20e53932cdb9282623025bd23a6d` (checked for comparison)

All seven heads match the Black 2 lane's reported heads exactly. No rate-limit hit this run
(14 tree/ref calls + 1 PR call, all 200).

## Per-target results, core sprite-lane scope

Core scope = src/assets/sprites-2d/ + sprite-art/ + src/assets/sprite-atlases/ +
src/assets/sprites/ = 12,344 files on fresh-start main.

| Target | SHA-match | SHA-mismatch | Missing | Match % |
|---|---|---|---|---|
| Crystal main | 12,323/12,344 | 17 | 4 | 99.83% |
| Crystal feat/m1-playable-start | 12,323/12,344 | 17 | 4 | 99.83% |
| Crystal feat/m1-dojo1-playthrough | 12,323/12,344 | 17 | 4 | 99.83% |
| Crystal feat/m1-cover | 12,323/12,344 | 17 | 4 | 99.83% |

All four Crystal targets carry IDENTICAL sprite-lane state. The gap vs fresh-start main is
the same 21 files on every target (17 diffs + 4 missing) — see § Port scope.

### By directory (identical on all four Crystal targets)

- src/assets/sprites-2d/: 177/177 = 100.00% SHA-match, 0 mismatch, 0 missing.
  - Note on the "233" figure: prior lane runs counted 233 TREE ENTRIES under this prefix
    (177 file blobs + 56 directory entries). All 177 files match on every Crystal target.
- sprite-art/ (all lane paths): 11,625/11,625 = 100.00%, 0 mismatch, 0 missing.
  - sprite-art/animation/: 9,078/9,078 = 100.00%.
  - sprite-art/overworld/ (incl. 51/51 walk manifests): 381/381 = 100.00%.
  - sprite-art/icons/ + sprite-art/vfx/ (batch-1 icons + ripple): 21/21 = 100.00%.
- src/assets/sprite-atlases/: 519/534 = 97.19%, 15 mismatch, 0 missing.
  - The 15 mismatches are exactly the 15 locked `*.manifest.locked.json` files (see § Port scope).
- src/assets/sprites/ (runtime manifests + back-cuts): 2/8 = 25.00%, 2 mismatch, 4 missing.
  - Matches: dorowani-player-threequarter-right-cut.png, gabu-threequarter-left-cut.png.
  - Mismatches: dorowani.manifest.json, gabu.manifest.json.
  - Missing: gearkid/mechapion back-cut PNGs + their manifests (see § Port scope).

### Broad filter (any fresh-main path containing "sprite" or "atlas", 12,621 paths)

- Crystal main: 12,588/12,621 = 99.74% match, 18 mismatch, 15 missing.
- Each Crystal m1 branch: 12,583/12,621 = 99.70% match, 18 mismatch, 20 missing.
  - The extra 5 missing on m1 branches vs main are HUMAN-lane files, not creature sprites:
    5 player-boy atlas PNGs under src/assets/human-characters/in-game-sheets/ that ARE on
    Crystal main but NOT on any m1 branch (m1 branches are behind main on those).
  - The other 9 broad-filter missing files on all targets are also human-lane:
    9 aeon/hex/mochiko model-sheet atlas PNGs under show/production/model-sheets/humans/.
  - Remaining broad-filter items are the sprite-lane port scope + src/lib/spriteSheets.ts
    (diff) + 2 test files (missing) — see below.

### Reverse direction (Crystal-only sprite-ish paths)

- Crystal main: 0 paths not on fresh-start main.
- Crystal m1-playable-start: 0.
- Crystal m1-dojo1-playthrough / feat/m1-cover: 2 each, both HUMAN-lane M1 work, not gaps:
  src/assets/human-characters/in-game-sheets/falk-atlas-64x64-CHIBI-2026-10-27.png and
  player-d-atlas-core100-2026-10-26-keyed.png (the M1 Player D work from PR #129's chain).

### Key structural finding

Fresh-start's OWN m1 branches (1a3b06fd / e60576ff) show the EXACT same 18 mismatches
and 15 broad-filter missing files as every Crystal target. The gaps are therefore
fresh-start-main-ahead-of-branches, NOT Crystal-specific loss: the files changed on
fresh-start main after both the Crystal clone and the m1 branch cuts. Crystal did not
lose sprite work; it simply predates the Train PR #16 delta and the PR #2 fix.

## Flag 1 — Dorowani walk/hurt runtime frames (old PR #100 lineage): ON CRYSTAL, SHA-MATCH

All 88 Dorowani walk/hurt-named paths on fresh-start main SHA-match on Crystal main AND
all three m1 branches (88/88 = 100.00%), including the runtime frames:

- src/assets/walk-frames/dorowani/: 8 walk frames (down/left/right/up × 2) + walk manifest — all MATCH.
- sprite-art/walk-frames/dorowani/: same 8 frames + walk webp + manifests — all MATCH.
- Hurt cells: src/assets/sprite-atlases/animation/hurt/dorowani/dorowani_hurt_cell_00.png
  (sha bbd95de0867c) and sprite-art/animation/hurt/dorowani/dorowani_hurt_cell_00.png
  (same blob) — both MATCH, plus hurt JSONs and the hurtfix use-these set — all MATCH.
- Dorowani/Gabu runtime cut PNGs under src/assets/sprites/ — both MATCH
  (dorowani-player-threequarter-right-cut.png eea5fe30f278, gabu-threequarter-left-cut.png 392a52f0e4c6).

Caveat, stated plainly: this proves Crystal carries byte-identical copies of whatever
fresh-start main currently carries. It does NOT settle the open Dorowani walk/hurt VERSION
call (whether the restored frames are the CORRECT versions, open since the PR #16 removal).
That call is still Mars's, unchanged by this audit.

## Flag 2 — Train PR #16 delta: NOT on Crystal (the sprite-lane port scope)

Train PR #16 ("Back-sprites + the gate", merged to fresh-start main 2026-10-30 04:56 CDT)
is the entire creature-sprite gap. 24 files, identical on all four Crystal targets:

Missing (4):
- src/assets/sprites/gearkid/gearkid-back-cut.png (fresh sha cdfe0f1f03a0, 78,763 bytes)
- src/assets/sprites/gearkid/gearkid.manifest.json (fresh sha 58cf93ed3e94, 679 bytes)
- src/assets/sprites/mechapion/mechapion-back-cut.png (fresh sha 59e7e2754edb, 155,124 bytes)
- src/assets/sprites/mechapion/mechapion.manifest.json (fresh sha 0520f9c01e13, 676 bytes)

SHA-mismatch, locked atlas manifests (15) — fresh-start main carries the post-#16 versions
(larger in all 15 cases); Crystal carries the pre-#16 versions:
- chromejaww, cragarm, dorowani, duskfiend, finblade, gabu, gearkid, mechapion,
  quakehound, razorgater, reaperdile, shellguard, sproutle, stormtalon, wispkin
  (each `src/assets/sprite-atlases/<creature>/<creature>.manifest.locked.json`;
  full SHA/size pairs in sprite-crystal-audit-result-20261030.json).

SHA-mismatch, runtime manifests (2):
- src/assets/sprites/dorowani/dorowani.manifest.json: fresh eee838626bc2 (2,440 bytes)
  vs Crystal 17984090b592 (1,932 bytes) on all targets.
- src/assets/sprites/gabu/gabu.manifest.json: fresh b8f4f0d7ce23 (2,370 bytes)
  vs Crystal fa2aabd07b9e (1,884 bytes) on all targets.

Related wiring/test files (same #16 lineage, counted in the broad filter, not the core scope):
- src/lib/spriteSheets.ts: DIFF — fresh 90a1c77fccbb (32,495 bytes) vs Crystal
  7c32b7450830 (28,180 bytes) on all targets.
- src/lib/spriteSheets.test.ts (fresh 5cb82ffa74503d, 4,422 bytes): ABSENT on all targets.
- src/lib/backSpriteGate.test.ts (fresh b0ceb555875a8b, 20,774 bytes): ABSENT on all targets.
- Note: src/lib/backSpriteGate.ts itself is absent on fresh-start main too (and on all
  Crystal targets) — the gate wiring evidently lives inside spriteSheets.ts; no separate
  gate module exists to port.

## Flag 3 — White-box keying fix (pixiSheet.ts): CONFIRMED NOT on Crystal main

- Fresh-start main: src/components/game/pixiSheet.ts sha bfd5fa3c79bcfc3f8295f128828857fccafd1616,
  5,412 bytes (post-PR #2 fix, merged on fresh-start 2026-10-30 ~12:56 CDT run).
- Crystal main: sha 2366884e943fbda130bee2dc693488437fb09280, 2,414 bytes — the PRE-fix
  version. The fix is NOT on Crystal main. Confirmed by SHA, not by PR status alone.
- Crystal m1 branches (all three): sha bc3aee9077c3c3005816db819924689efd677d59,
  3,815 bytes — a THIRD version, m1's own lineage, also NOT the fix.
- Vehicle: Crystal PR #141 ("fix(sprites): corner-guarded edge flood-fill keying for baked
  atlas backgrounds", branch fix/whitebox-sprite-keying-20261029, head 883772e4, base main)
  is still OPEN, mergeable True, unmerged as of this audit. Merging #141 (a lane decision,
  not taken here — this audit is read-only) would land the fix on Crystal main; the m1
  branches would still need their own resolution, since their pixiSheet.ts differs from
  both main versions.

## Port scope summary (what "100% to m1 + Crystal" still needs for the sprite lane)

If the goal is fresh-start-main parity for sprite-lane paths on Crystal:

- 24 Train PR #16 files (4 missing back-cut files + 15 locked manifests + 2 runtime
  manifests + spriteSheets.ts + 2 test files) — port to Crystal main and through the m1
  chain (dojo1 -> playable-start via PR #129, playable-start -> main via PR #126), or to
  main only if the chain is meant to inherit via #126. Chain routing is a lane decision;
  this audit opens nothing.
- 1 white-box fix file (pixiSheet.ts) — already staged as open Crystal PR #141 (mergeable);
  m1 branches need separate handling (their version differs from both mains).
- Everything else in the sprite lane is already on Crystal: 12,323/12,344 = 99.83% of the
  core scope by SHA, and 100% of sprites-2d, sprite-art, overworld, icons/vfx, animation,
  and Dorowani walk/hurt runtime frames.

No other sprite-lane port work was found. No PRs opened by this audit (0), no merges (0),
no deletions (0). Local lane files untouched.

## Evidence files

- This report: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-crystal-m1-audit-20261030.md
- Check script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-crystal-m1-audit-20261030-check.py
- Per-target counts + full missing/mismatch lists: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-crystal-audit-result-20261030.json
- Compact per-directory + flagged-item detail: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-crystal-audit-compact-20261030.txt
- Raw trees (7 refs): ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-crystal-audit-tree-*.json
- Black 2 lane reference: ~/workspace/mochiichao-work/black2-everything-else/m1-crystal-port/m1-crystal-port-report-20261030.md
