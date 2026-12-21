# Sprite Art show-and-tell — 2026-10-28 23:16 CDT run: NEW — PR #100 opened (Dorowani walk + hurt frames, stacked on PR #99)

- NEW since the 23:06 run: open PRs 4 → 5. New PR #100, "Restore fork-only Dorowani runtime frames (walk + hurt) onto restore line",
  https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/100
  Created 2026-10-29T04:13:09Z (23:13 CDT), state open, merged False, mergeable True but mergeable_state unstable (gate NOT clean).
  Head ba0e84e851dd191252026a0b2def98a7c42050ee, branch feature/fork-dorowani-frames-restore-20261028.
  Base is NOT main: it is the PR #99 branch feature/restore-full-tree-from-orphan-20261028 (head 220850ee589fd8dee5f787369d477e735157d953).
  So PR #100 stacks on the restore line and does NOT by itself put anything back on main.
- PR #100 contents, verified via the PR files API: 21 files, +33/−0, 0 deletions.
  20 Dorowani files + 1 restore note (docs/fork-restore-dorowani-20261028.md):
  8 walk frames (down/up/left/right × _0/_1) at BOTH sprite-art/walk-frames/dorowani/ and src/assets/walk-frames/dorowani/,
  plus media-generation-dorowani-walk-v1 webp, plus hurt cell dorowani_hurt_cell_00.png at sprite-art/animation/hurt/dorowani/
  and src/assets/sprite-atlases/animation/hurt/dorowani/, plus its media-generation hurt v1 png.
  Per the PR body, these were the ONLY fork-exclusive game content (fork main 2adedde8 vs fresh-start restore tree cf9a971e,
  compared by path + blob SHA); the 21st fork-only file (MOVED-TO-PRIVATE-REPO.md notice) was deliberately left out.
  80 same-path differing files were NOT overwritten (fresh-start versions newer, Oct 28 vs fork Oct 27).
  Play-verify (Dorowani overworld walk all 4 directions + hurt frame, phone portrait) is explicitly still owed in the PR body — NOT claimed.
- Live main UNCHANGED: 93114e0dd7729c7032dc0992b44cad6866d6d745 (orphan root, 2026-10-29T03:35:37Z).
  Main tree still 2 entries, 0 sprite files under src/assets/sprites-2d/. Old pre-reset head b803f13db828 still reachable by SHA.
- PR #99 UNCHANGED: state open, merged False, head 220850ee589fd8dee5f787369d477e735157d953, +4,591,272/−0, 23,287 changed files,
  mergeable True but mergeable_state unstable. NOT merged by this check. Sprite-lane PR #4 remains closed unmerged.
- Local lane UNCHANGED: 0 files under sprite-art/ or sprites-bake/ newer than 23:06.
  Lane log 2026-10-27 09:19 CDT, CHECKPOINT-COORDINATOR 2026-10-26 03:37 CDT, CHECKPOINT-V2-VERIFICATION 2026-10-27 01:19 CDT.
  Bake/render counts exact match to 23:06: sprites-bake total 10,561 files, rigged/v2-proof 67, sheets-rigged 136,
  renders-v2 dorowani 22 + gabu 22 = 44, sheets-rigged renders dorowani 27 + gabu 31. No Blender process running; no direct subagents.
- No continuation spawned: PR #100 is itself the new progress (another lane's restore work, not a duplicate to re-do),
  PR #99 already carries the restore attempt, and the restore-vs-keep-main decision plus PR #100's own merge
  are Mars/other-lane decisions — PR #100's body itself says it is NOT merged until everything is done and clean.
  No restore, force-push, PR, merge, deletion, or disc cleanup attempted by this check. Bytes cleaned: 0.
- Art note for the show-and-tell batch: PR #100's files are runtime PNG frames (walk/hurt), not new drawn sheets;
  no new sheet image was produced locally this interval, so there is no new local art image to attach — the PR's
  20 Dorowani frames are the art, viewable on the PR branch, and they land on main only if PR #99 then PR #100 merge.
- Sources: GitHub API checks saved as sprite-art-show-and-tell-2026-10-28-2316-check.out/.err in hidden_files;
  PR #100 detail check run separately this run (files list + body + head commit verified). Run also appended to ~/memory/2026-10-28.md.
