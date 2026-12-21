# Sprite Art show-and-tell check — 2026-10-30 04:26 CDT

ALERT — REPO SWAP #2 IN PROGRESS, not a sprite-lane merge. Reportable result this check.

## Live main REPLACED (verified via GitHub API, repo mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start)
- Previous main (04:16 run): 7769803b72326b8c5dae73b21777c0270600902c (committed 2026-10-30T05:06:30Z).
- Current main: b0de24933abacabd93f785c66cfe39e90b658d0a, commit 2026-10-30T09:16:59Z (04:16:59 CDT),
  message "Delta top-up to source main 7769803b72326b8c5dae73b21777c0270600902c (pre-swap completeness gate)",
  +968/−0, parent a26e494e1bc35743eaaf624155963d994782f6a4 (parent carries the same message).
- Repo object itself is new: created_at 2026-10-30T02:56:19Z, private=False, fork=False.
  The old canonical repo was private standalone since the 2026-10-28 swap; this object reads public, non-fork.
- Old main SHA now returns 422 from this repo object; old→new compare returns 404 "no common ancestor"
  from this object — the old lineage is NOT reachable here, same pattern as the 2026-10-28 22:35 reset.
- Main tree: 21,205 entries (was 26,558 on the old main) — 5,353 fewer entries, NOT a byte-identical copy.
- Sprite files on new main: src/assets/sprites-2d/ still 233/233 = 100% by path count, Dorowani still 11 paths
  (same 11 paths as before), sprites-2d dir listing still 53 entries. Path-count intact does NOT prove
  blob-identical content: no sprite blob SHAs were recorded on the old main by prior runs, so a SHA-level
  sprite comparison old-vs-new is impossible from this repo object. Do NOT claim sprites verified identical.
- Repo still being pushed to DURING this check: pushed_at advanced 09:27:28Z → 09:28:49Z across this run;
  main head itself stayed b0de2493 through the recheck, but the state is in flux and the next run must re-verify.

## Open PRs renumbered, not merged (verified)
- Was 15 open (old #143…#102). At first read: 10 open, numbered #1–#10. By recheck minutes later: 12 open (#1–#12).
- All re-created under the same branch names/titles as old PRs, but with DIFFERENT head SHAs
  (e.g. white-box sprite keying: old #141 head 883772e4 → new #2 head ffbf78bf; Iwao ruling: old #122 head 366… → new #10 head d5d7bf9c).
  Re-pushed branches, not the old PRs — content equality NOT verified, do not treat as identical.
- New #1–#12 map to old #143, #141, #140, #130, #128, #126, #125, #124, #123, #122, #121, #129.
  NOT yet re-created: old #127 (show pipeline spec, base grok/clipgen-2026-10-28) and old #108/#102 (clipgen accel)
  — the grok/clipgen lineage is the gap, consistent with a swap still in progress.
- Old PR numbers now resolve differently or not at all: old #99/#100/#101 return 404 on this repo object;
  old #4 now resolves to the re-created anime-movement PR (new #4), NOT the sprite-lane audit PR.
  Every old PR number cited by this lane is now stale — cite branch names + SHAs instead until re-verified.
- No sprite-lane PR merged, opened, or closed in this check. No Gabu #150 relabel PR opened.
  Sprite-adjacent open item: new #2 "fix(sprites): corner-guarded edge flood-fill keying for baked atlas
  backgrounds (white-box fix)" (old #141) — re-created, unmerged, head SHA changed, content unverified.
- Closed-PR list on the new repo object returned empty: 0 merged PRs recorded here yet.

## Local sprite-lane counts UNCHANGED (verified)
- sheets-v2 56 + sheets-rigged 136 + rigged/v2-proof 67 + Gabu #150 relabel staging 60 = 319 files, identical to 04:16.
- renders-v2: 22 Dorowani + 22 Gabu PNGs, unchanged.
- 0 files newer than 2026-10-30 04:16 CDT in sprites-bake/ or sprite-art/.
- Lane log (2026-10-27 14:19), CHECKPOINT-COORDINATOR.md (2026-10-26 08:37),
  CHECKPOINT-V2-VERIFICATION.md (2026-10-27 06:19) — all unchanged.
- No worker running (subagent list empty, no Blender/bake process).

## No continuation spawned — and the owed list itself changed
- Owed items remain authorization/Mars-decision-gated (Gabu relabel PR authorization, 10-file scope;
  Dorowani walk/hurt version call; #99 Vocaloid/music-wave stack audit).
- The swap ADDS a precondition before any relabel PR: the 10-file relabel diff was computed against the
  restored old main and must be recomputed against new main b0de2493 first — the old diff is not valid
  evidence for a PR on this lineage. Spawning a PR worker now would push against an unverified base.
- The #99 stack-audit reference is stale (old #99 is 404); the new main's top-up commit does add
  show/production/rigs/ files, but whether that equals the old #99 stack is unverified — audit item carries over
  as "re-verify stack contents on new main", not as done.
- No art image attached: no new sprite sheet landed locally or on main.
- Playable NOT claimed: no build/deploy/live-playtest pass by named step in this check.
- Check files: sprite-art-show-and-tell-2026-10-30-0426.json / -check.py / .md in goal hidden_files/.
- Daily log entry appended to ~/memory/2026-10-30.md.
