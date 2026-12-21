# Sprite Art show-and-tell check — 2026-10-30 12:56 CDT

NEW SPRITE-ART PROGRESS since the 12:46 run — reportable batch (see caveat on PR #12).

## Sprite-adjacent PR #2 MERGED AND ON MAIN
- PR #2 "fix(sprites): corner-guarded edge flood-fill keying for baked atlas backgrounds (white-box fix)" — merged 2026-10-30T17:51:27Z, merge SHA e6635555.
- 3 files, +82/−23: src/App.tsx, src/components/game/GameShell.tsx, src/components/game/pixiSheet.ts.
- Verified on current main: merge commit e6635555 is an ancestor of main head 923f237f (main history: 923f237f → d5b89cff → 495debe6 → d6d46398 → 6e19b0ae → 851d7535 → e6635555 → d86c58b2).
- This was the open sprite-adjacent PR the lane was watching (head ffbf78bf at 12:46); it is now closed/merged, not just open.

## PR #12 merged per API but NOT on current main — flagged, not claimed
- PR #12 "M1: Gen-3 battle scene, Player D boy sprite, keyboard YES/NO (toward Dojo 1 playthrough)" — merged 2026-10-30T17:54:13Z, merge SHA 1a3b06fd, 19 files, +826/−432.
- Its 2 atlas PNGs: src/assets/human-characters/in-game-sheets/player-d-atlas-core100-2026-10-26-keyed.png and src/assets/human-characters/in-game-sheets/falk-atlas-64x64-CHIBI-2026-10-27.png.
- VERIFIED ABSENT from current main tree (head 923f237f, checked ~17:59Z): compare main→1a3b06fd = diverged (ahead 3, behind 79). The #12 merge commit lives on a side lineage, and open PR #6's branch head is exactly 1a3b06fd — so #12's content currently rides on PR #6, still open/unmerged.
- Do NOT report #12's atlases as "on main" until #6 (or a re-land) merges and the files verify on the main tree. No new art image is shown from main this run because no new art landed on main.

## Live repo (GitHub API, mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start)
- Main moved TWICE during this check: d86c58b2 (12:46 head) → 495debe6 (mid-check snapshot, = PR #11 merge) → 923f237f (final verified head, = PR #46 merge, 17:58:23Z).
- Main tree: 21,515 → 21,530 (snapshot) → 21,538 entries (final). src/assets/sprites-2d/ unchanged 233/233 = 100% by path at every head. Path-count only; sprites NOT claimed blob-identical.
- Other merges in the window: #7 (CI budgets, 14 files, merge 851d7535), #8 (PROGRESSION-PLAN docs, 1 file, 6e19b0ae), #9 (board thread 11, 1 file, d6d46398), #11 (UNIVERSE-CONVERGENCE docs, 4 files, 495debe6), #46 "Land local-only piles" (8 files, +4769/−0, 0 sprite files, opened and merged 17:58:23Z — it appeared open in the mid-check snapshot and merged before the detail fetch).
- Open PRs now 6, down from 12: #1, #3, #4, #5, #6 (head now 1a3b06fd, = #12's merge commit), #10.
- Playable NOT claimed: no build/deploy/live-playtest pass by named step in this check.

## Local sprite lane UNCHANGED
- renders-v2 44 files, sheets-v2 56 files, Gabu #150 relabel staging 60 files recursive — identical to 12:46.
- 0 files newer than 12:46 CDT in sprite-art/ or sprites-bake/ (excluding __pycache__).
- Lane log 2026-10-27 14:19 UTC, CHECKPOINT-COORDINATOR.md 2026-10-26 08:37 UTC, CHECKPOINT-V2-VERIFICATION.md 2026-10-27 06:19 UTC — all unchanged. MEMORY.md mtime 2026-10-30 17:08 UTC (12:08 CDT) predates the 12:46 run.
- No worker running (subagent list empty); no Blender/bake process running.

## No continuation spawned
- Owed items remain authorization/Mars-decision-gated, unchanged in substance: Gabu relabel PR (10-file scope, authorization still owed; re-diff base is now 923f237f, not d86c58b2); Dorowani walk/hurt version call. Opening a relabel PR without authorization would violate that gate, so no PR/worker was spawned this run.
- Check files: sprite-art-show-and-tell-2026-10-30-1256.md / sprite-art-show-and-tell-20261030-1256-check.json (mid-check snapshot) / sprite-art-show-and-tell-20261030-1256-verified.json (final verified state) (+ check.py) in goal hidden_files/.
- Daily log entry appended to ~/memory/2026-10-30.md. Goal timeline entry recorded (sprite fix #2 landed on main; #12 atlas caveat flagged).
