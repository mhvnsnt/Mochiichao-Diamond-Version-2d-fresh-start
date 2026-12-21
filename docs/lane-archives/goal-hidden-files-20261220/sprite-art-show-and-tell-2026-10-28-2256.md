# Sprite Art show-and-tell — 2026-10-28 22:56 CDT run: NEW — restore PR #99 opened (not merged)

- Live main head UNCHANGED since the 22:46 run: 93114e0dd7729c7032dc0992b44cad6866d6d745
  (orphan root, 2026-10-29T03:35:37Z). Main tree still 2 entries, 0 sprite files under src/assets/sprites-2d/.
- Old pre-reset head b803f13db828 still reachable by SHA.
- NEW since 22:46: open PRs 3 -> 4. New PR #99: "Restore full repo tree on top of current main + staged
  Vocaloid / music-wave stack", created 2026-10-29T03:50:07Z (22:50 CDT), state open, merged False,
  head 220850ee589fd8dee5f787369d477e735157d953, +4,591,272/-0, 23,287 changed files,
  mergeable True but mergeable_state unstable (gate NOT clean, same private-repo check-runs limit noted
  by other runs). PR body says merge is an owner decision — NOT merged by this check.
- PR #99 head-tree verification (this run, recursive tree API, truncated False, 26,222 entries):
  src/assets/sprites-2d/ = 233 files, matching the pre-reset main count; sample includes
  aerobeak main/angles/angles-lighting. docs/sprite-art/ = 3 entries in that tree.
  This is a restore PROPOSAL, not a landing: until #99 merges, current main still has 0 sprite files.
- Survivors unchanged: open PRs #10/#11/#12 (Outro Credit Gag). Sprite-lane PR #4 remains closed
  unmerged from the 22:36 mass closure; no sprite PR merged/opened/closed this interval besides #99.
- Local lane UNCHANGED: 0 files under sprite-art/ or sprites-bake/ newer than 22:46.
  Lane log 2026-10-27 09:19 CDT, CHECKPOINT-COORDINATOR 2026-10-26 03:37 CDT,
  CHECKPOINT-V2-VERIFICATION 2026-10-27 01:19 CDT. Bake/render counts exact match to 22:46:
  sprites-bake total 10,561 files, rigged/v2-proof 67, sheets-rigged 136, renders-v2 dorowani 22 + gabu 22 = 44,
  sheets-rigged renders dorowani 27 + gabu 31. No real Blender/bake process running; no direct subagents.
- No continuation spawned: PR #99 already carries the restore attempt (spawning another would duplicate it),
  and the remaining sprite decisions (restore vs keep new main, PR #4 ungated) are Mars/other-lane decisions.
  No restore, force-push, PR, merge, deletion, or disc cleanup attempted by this check. Bytes cleaned: 0.
- Per the lane's keep-sending rule, PR #99 is a new result batch since the last sprite run, so this run
  reports it (unlike the 22:46 no-change run) even though nothing has landed on main yet.
- Sources: GitHub API checks saved as sprite-art-show-and-tell-2026-10-28-2256-check.out/.err in hidden_files;
  local mtime/count/process checks this run. Run also appended to ~/memory/2026-10-28.md.
