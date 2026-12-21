# Sprite Art show-and-tell — 2026-10-28 22:36 CDT run: BLOCKER — main head replaced, sprite work off main

- BLOCKER, repo-wide, hit between the 22:26 and 22:36 runs: live main head moved
  b803f13db828a1a7633f21199f65e345a9722c17 -> 93114e0dd7729c7032dc0992b44cad6866d6d745
  ("Restore full FREE-STACK-PRODUCTION-NOTES.md including Vocaloid/Yamaha/Avanna and DSP method references",
  2026-10-29T03:35:37Z, pushed 2026-10-29T03:36:23Z).
- The new main commit is a ROOT commit (0 parents) and its tree has only 2 entries, both under docs/
  (docs/FREE-STACK-PRODUCTION-NOTES.md, +302/-0). Compare b803...93114 returns 404 "No common ancestor".
  Old main b803 tree, by contrast: 26,203 entries, 233 under src/assets/sprites-2d/. New main tree: 0 sprite files.
- This is a main-head replacement (force-push style), NOT a sprite merge: no sprite PR merged this interval.
  At 2026-10-29T03:36:25-26Z a mass closure closed open PRs unmerged, including sprite-lane PR #4
  ("[UNGATED — DO NOT MERGE YET] Docs: sprite lane disc-to-repo audit + Mars-word dossier", closed, merged=False).
  Open PRs fell 28 (22:26 run) -> 3 (this run: #10, #11, #12, all Outro Credit Gag). PR #98
  ("Restore FREE-STACK-PRODUCTION-NOTES.md (wiped on main) + Avanna author") was also closed unmerged at the same second.
- NOT lost from the repo: old commits are still reachable by SHA (b803... and 13212... both return 200),
  and sprite branches survive — 601 branches total, including feature/sprite-art-2d-batch-2 (3064a1c3cc6b)
  and feature/sprite-art-2d-batch-1. Recovery = restoring main from the pre-reset head, which is a
  Mars/other-lane decision; this check did NOT attempt any restore, force-push, PR, or branch change.
- Local sprite lane: NO new progress this interval. Lane log mtime 2026-10-27 09:19 CDT, CHECKPOINT-COORDINATOR
  2026-10-26 03:37 CDT, CHECKPOINT-V2-VERIFICATION 2026-10-27 01:19 CDT, all unchanged.
  0 files under sprite-art/ or sprites-bake/ newer than the 22:26 watermark.
- Bake/render counts unchanged (exact match to 22:26): sprites-bake total 10,561 files, rigged/v2-proof 67 files,
  sheets-rigged 136 files, renders-v2 dorowani 22 + gabu 22 = 44, sheets-rigged renders dorowani 27 + gabu 31.
- No Blender/bake process running; no direct subagents active or recent.
- No continuation spawned: the blocker is a repo-main decision, not an idle owed item; the standing owed items
  (Wispkin V1-as-main restore, Phase A gate definition, Gabu 148->150 relabel) remain Mars-decision-gated or a
  future relabel pass. Bytes cleaned: 0.
- Goal timeline entry recorded for this blocker (not a completion). Per the lane's show-and-tell rule, a blocker
  hit is a reportable result, so this run is NOT stay-silent.
- Sources: GitHub API checks saved as sprite-art-show-and-tell-2026-10-28-2236-check.out/.err in hidden_files;
  local mtime/count/process checks this run. Run also appended to ~/memory/2026-10-28.md.
