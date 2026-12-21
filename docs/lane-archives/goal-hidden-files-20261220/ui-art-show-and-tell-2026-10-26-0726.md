# UI Art show-and-tell run — Mon 2026-10-26 ~07:26 CDT (job mochiichao-ui-art-show-and-tell)

## Headline — NEW since the last UI Art lane log (07:08)
- PUBLISH16 IS LIVE (the change this run reports): the locked default title +
  v32 main menu restoration (PR #137) is now on GitHub Pages, verified fresh
  this run by curl — NOT just merged. At 07:08 Pages was still publish14,
  0/4 merges published; now 1/1 = 100% of the #137 slice is published.
  - gh-pages head: dccb5007f845d55dfb69898cb033bb6a091d4989, unchanged
    since the publish16 push (~07:21 CDT).
  - Live index 200 references assets/index-C3LM_F40.js; that JS 200,
    1,256,897 bytes (exact match to the publish16 build); CSS
    index-Bea6Gd-_.css; boot-sound B
    boot-sounds/boot-sound-option-b-rising-arpeggio.wav 200, 172,028
    bytes, RIFF.
  - Live: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/
  - PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/137
- PUBLISH15 ABORTED (Title Creatures lane, ~07:22 CDT, recorded in MEMORY):
  the pre-#137 snapshot build (main 99f0ff40, JS index-C6Rw0LNW.js) did NOT
  publish — its race gate aborted because gh-pages had moved to dccb5007.
  Verified this run: publish15 JS returns 404 on live, so the older build
  never overwrote publish16. Nothing to re-publish from this lane; any next
  rebuild comes from 63c95671 or later, never from 99f0ff40.
- This run merged/published NOTHING itself (body rule); both events above
  are other workers' gated actions, verified here by fresh API + curl reads.
- No new UI Art PR opened or merged since 07:08. Open PRs still 4, zero
  UI Art: #98 (data core), #96 (music system), #92 (pull-and-swap rule
  doc), #61 (world wiring). Main head unchanged: 63c95671 (#137 merge).

## Verified this run (read-only GitHub API + live curl)
- Main: 63c956715e53bf47383e92f084ee8aa3f16f0416, protected.
- PR #137: closed/merged, merge 63c95671, merged 2026-10-26T12:07:33Z,
  7 files, +335/-216, 0 deletions. Logo is the PNG, never font text.
- PR #138: closed/merged (99f0ff40) — unchanged, already reported.
- Old live JS Bj8GUqTw: 404 (correct — superseded by C3LM_F40).
- No worker spawned by this run: the publish16/publish15 race resolved
  within the last minutes, and the stall rule (2+ runs with no worker)
  does not trigger — this is only the second show-and-tell log on file,
  and the owed items below have not yet sat 2+ show-and-tell runs
  untouched. Spawning now would duplicate lane workers.

## UI Art owed items — percentages with counts
- Locked default title + v32 menu restoration: merged 1/1 = 100%;
  published to Pages 1/1 = 100% (NEW — was 0/1 at 07:08); phone 390x844
  live check 0/1 = 0% (still owed — Mars's phone test, not claimed fixed).
- Creator-component wiring (preset plumbing): merged as part of #137 1/1
  = 100% for that slice (unchanged).
- Intro/title research: #138 merged 1/1 = 100% (unchanged).
- Font files: logo PNG on main via #137 1/1 = 100%; font never replaces
  logo (unchanged).
- Per-menu Y2K skins: no new PR this run; local assets on file, repo
  wiring NOT re-verified this run — unchanged, not claimed done.
- Day/night menu spec: no new change this run — unchanged.
- Creator Phase 2 export: no new evidence this run — unchanged, still owed.
- Painted menu backgrounds (show-first only): no new PR this run —
  nothing shown, nothing wired; title-bg files belong to the Title
  Backgrounds lane, named only, not touched.
- Interchangeable title-screen preset assembly: 0/1 = 0% (local index
  exists; an assembled cross-lane variant set is still owed).
- Lock-sync (npm ci) PR: 0/1 = 0%, pre-existing, untouched here.

## Decisions needing Mars (not decided here)
- Title creature figure placement on the default title: 0/1 = 0% — the phi
  spec has no figure slot; Title Creatures lane's piece, needs Mars's
  placement call before anyone invents a slot.
- Nothing else new needs Mars this run; the #137 merge used his 06:35
  restoration yes, and publish16 used that same approval chain.

## Other lanes — named only, not touched
- Title Backgrounds: painted title backgrounds / drift / animated action
  versions (shown-first, wiring after his okay).
- Title Creatures: cutouts/figures; live title-shadow browser check
  dispatched ~07:22 (public site task, no game start, no saves/settings
  changed) — results pending from that lane, not duplicated here.
- Title Music: composition (only #104 wiring kept in the default path).
- Sprite Art: sprite sheets/animation (finish segments reported in their
  own lane; not re-verified here).
- Netlify site endearing-scone-b3d816 NOT touched.

## Method note
- Read-only check script reused: hidden_files/gh_pr_check.py (same
  surrogate flow as custom.github-api). No token, key, or secret appears
  in it or this log. One guessed boot-sound URL 404'd mid-run; the exact
  path from the publish15 log verified 200 — the guess is not a regression.
