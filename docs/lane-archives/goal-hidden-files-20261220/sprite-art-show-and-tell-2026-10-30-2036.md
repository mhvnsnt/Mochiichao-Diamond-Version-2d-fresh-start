# Sprite Art show-and-tell check — 2026-10-30 20:36 CDT (NEW: Crystal M1 audit + main moved)

## New since the 20:26 run

### 1. Sprite-lane Crystal M1 audit LANDED (20:32–20:35 CDT, read-only, 0 pushes)
- Audit report: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-crystal-m1-audit-20261030.md
- Evidence: sprite-crystal-audit-result-20261030.json, sprite-crystal-audit-compact-20261030.txt, sprite-crystal-audit-tree-*.json (7 refs)
- Baseline: fresh-start main 52ce76b6 (tree 21,553). Crystal main a7c0f977 (26,615), feat/m1-playable-start bd0fdc8a, feat/m1-dojo1-playthrough 652408e1, feat/m1-cover 652408e1 — all four Crystal targets carry IDENTICAL sprite-lane state.
- Core scope (src/assets/sprites-2d/ + sprite-art/ + src/assets/sprite-atlases/ + src/assets/sprites/ = 12,344 files): 12,323/12,344 = 99.83% SHA-match on every Crystal target.
  - sprites-2d: 177/177 = 100% (prior "233" was tree entries incl. 56 dir entries, not files)
  - sprite-art/: 11,625/11,625 = 100%, incl. animation 9,078/9,078, overworld 381/381 (51/51 walk manifests), icons+vfx 21/21
  - sprite-atlases: 519/534 = 97.19% (15 locked-manifest mismatches, see port scope)
  - sprites/: 2/8 match, 2 mismatch, 4 missing
- Dorowani walk/hurt runtime frames: 88/88 = 100% SHA-match on Crystal main AND all m1 branches. Caveat, unchanged: byte-identical copies do NOT settle the open Dorowani walk/hurt VERSION call — still Mars's decision.
- PORT SCOPE STAGED (decision, not done): 24 Train PR #16 files to Crystal main + m1 chain (4 missing back-cut files: gearkid + mechapion back-cut PNGs + manifests; 15 locked atlas manifests post-#16; 2 runtime manifests dorowani/gabu; spriteSheets.ts diff; 2 test files spriteSheets.test.ts + backSpriteGate.test.ts) + 1 white-box fix file pixiSheet.ts. Chain routing is a lane decision; the audit opened nothing.
  - White-box fix: already staged as OPEN Crystal PR #141 (fix/whitebox-sprite-keying-20261029, head 883772e4, mergeable True, unmerged at audit time). Merging #141 lands it on Crystal main only; m1 branches carry a third pixiSheet.ts version and need separate handling.
  - Structural finding: fresh-start's own m1 branches show the exact same gaps, so this is fresh-main-ahead-of-branches, NOT Crystal-specific loss. The gap = Train PR #16 delta + PR #2 fix.
- No PRs opened, no merges, no deletions by this audit. No new sprite art file was created by it.

### 2. Fresh-start main MOVED — PR #66 merged, NOT sprite-lane
- Main: 52ce76b677a2d674dbbb82b8b952b5148980188e → 17e7161f436ca1d29ad158558e43048ade4fb6cf (verified via GitHub API compare this run)
- PR #66 "Gap-fill S7 slice 1: the #80 individual record, rolled at creation", merged 2026-10-31T01:33:14Z (= 2026-10-30 20:33:14 CDT), 4 files: src/lib/engine.ts (modified), src/lib/individual.ts (added), src/lib/individual.test.ts (added), src/lib/types.ts (modified). Zero sprite paths touched, so the Crystal audit's sprite conclusions are unaffected by the move.
- Open PRs at 20:26 were #47–#58 + #6; PR #66 is now the latest merged (PR #65 was previous latest).

## Unchanged since 20:26
- Local: 0 files under sprite-art/ or sprites-bake/ modified since 20:26 (find -newermt). Lane log mtime 2026-10-27, V2 verification checkpoint 2026-10-27, coordinator checkpoint 2026-10-26.
- Bake/render counts unchanged: renders-v2 44 files, sheets-v2 56 files, rigged/v2-proof 67 files.
- No Blender/bake process running (0 matches), no subagents in flight (active [], recent []).
- No continuation spawned: Gabu #150 relabel remains authorization-gated; Dorowani walk/hurt version call remains Mars-only; the new Crystal port scope needs a lane routing decision (main-only vs through the m1 chain via PR #129/#126) before any port PR — the authorization/decision gate overrides the 2+-run continuation rule, same as the 20:26 run.
- Playable NOT claimed. No new sprite image landed this run, so there is no new art image to attach — the audit's deliverable is the report + JSON evidence above, not art.

## Check data
- This file + sprite-art-show-and-tell-20261030-2036-check.json in the same hidden_files dir.
