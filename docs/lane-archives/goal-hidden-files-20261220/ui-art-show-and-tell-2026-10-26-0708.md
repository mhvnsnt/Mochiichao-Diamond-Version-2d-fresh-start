# UI Art show-and-tell run — Mon 2026-10-26 ~07:08–07:12 CDT (job mochiichao-ui-art-show-and-tell)

## Headline — NEW since the last UI Art lane state (07:05/07:07 baselines)
- PR #137 MERGED at 07:07:33 CDT (2026-10-26T12:07:33Z), merge commit
  63c956715e53bf47383e92f084ee8aa3f16f0416, now main head.
  https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/137
  "Restore locked default title + main menu (logo PNG, phi title, v32 menu;
  players as presets only)". 7 files, +335/-216, 0 file deletions:
  docs/locked-default-title-menu.md, main-menu-v32-background.png,
  mochiichao-main-logo.png, puffy-cloud.svg, IntroSequence.tsx,
  LockedStage.tsx (new, resize-aware 1200x1500 scaler), StartScreenCreator.tsx.
  Logo is the PNG, never font text. Players live as Menu Creator presets only.
- This run merged/published NOTHING itself (body rule); the merge is the
  07:06–07:07 correction worker's gated action, verified here by fresh API read.

## Verified this run (read-only GitHub API via custom.github-api flow)
- Main head: 63c95671 (#137 merge). Was 99f0ff40 (#138) at 07:05.
- Open PRs: 4, down from 5 — #98 (data core), #96 (music system),
  #92 (pull-and-swap rule doc), #61 (world wiring). Zero open UI Art PRs.
- gh-pages head: UNCHANGED 82456746c6d07d647cd11ccac8026e9a5e51e895 =
  publish14 (main c2e7dc5, PR #134). Pages is now 4 merges behind main
  (#135 NPC movement, #136 boot-menu restore, #138 title action shots,
  #137 locked default) — 0/4 published.
- No new worker spawned by this run: #137 progressed within the last
  minutes, and a publish step is the already-dispatched worker's follow-up;
  spawning a duplicate would violate the body rule. Stall rule (2+ runs)
  does not trigger — this is the first show-and-tell log on file.

## UI Art owed items — percentages with counts
- Locked default title + v32 menu restoration: merged 1/1 = 100%;
  published to Pages 0/1 = 0%; phone 390x844 live check 0/1 = 0%.
- Creator-component wiring (preset plumbing): merged as part of #137
  (StartScreenCreator preset-only comments) 1/1 = 100% for that slice.
- Intro/title research: #138 merged 1/1 = 100%; local
  intro-title-scene-art-research-100pct.md on file (unchanged this run).
- Font files: logo PNG on main via #137 1/1 = 100%; local fonts/ dir +
  fonts-settings-list.md unchanged this run; font never replaces logo.
- Per-menu Y2K skins: local assets on file (y2k-theme.md, 4 panel-frame
  Y2K PNGs) — no new PR this run; per-menu repo wiring NOT re-verified
  this run, reported as unchanged, not as done.
- Day/night menu spec: no new change this run (menu-background-animation-spec.md
  local, unchanged); not re-audited.
- Creator Phase 2 export: no new evidence this run — unchanged, still owed.
- Painted menu backgrounds (show-first only): no new PR this run — nothing
  shown, nothing wired; title-bg files belong to the Title Backgrounds lane,
  named only, not touched.
- Interchangeable title-screen preset assembly: 0/1 = 0% (local
  menu-elements-interchangeable-index.md exists; a cross-lane assembled
  variant set is still owed).
- Lock-sync (npm ci) PR: 0/1 = 0%, pre-existing, untouched here.

## Decisions needing Mars (not decided here)
- Title creature figure placement on the default title: 0/1 = 0% — the phi
  spec has no figure slot; Title Creatures lane's piece, needs Mars's
  placement call before anyone invents a slot.
- Nothing else new needs Mars this run; the #137 merge used his 06:35
  restoration yes as already recorded by the UI Art lane.

## Other lanes — named only, not touched
- Title Backgrounds: painted title backgrounds / drift / animated action
  versions (shown-first, wiring after his okay).
- Title Creatures: cutouts/figures, staged StartScreenPlayer shadow (held,
  preset-only path).
- Title Music: composition (only #104 wiring kept in the default path).
- Sprite Art: sprite sheets/animation.
- Netlify site endearing-scone-b3d816 NOT touched.

## Method note
- Read-only check script saved for reuse:
  hidden_files/gh_pr_check.py (same surrogate flow as
  custom.github-api/bin/github_api.py; the helper itself only exposes
  me/list-repos, so PR/branch reads go through this script on the same
  registered host). No token, key, or secret appears in it or this log.
