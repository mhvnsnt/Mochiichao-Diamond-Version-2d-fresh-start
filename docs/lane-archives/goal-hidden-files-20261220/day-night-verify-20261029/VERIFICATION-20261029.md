# Day/night menu variants verification — 2026-10-29 11:30–11:50 CDT

Task: drive-order step (4) day/night menu variants, verification-first, this lane only.
Main head checked: e3fd10159988c02ff296e859266f54addb73b303 (PR #103 merge,
2026-10-29 11:05 CDT, via GitHub API). Tree: 26,274 entries, not truncated;
233/233 src/assets/sprites-2d/ files present — restored tree looks structurally
intact in this scope (no wrong-baseline stop triggered; the standing Mars
decision to formally confirm the restored tree as the correct UI Art baseline
is still open and is NOT settled by this run).

## VERDICT: CORE WIRED ON MAIN — no PR opened

The day/night variant infrastructure is already wired into the live menu path,
not just present as docs. A new "wiring" PR for the core would be redundant,
the same pattern as the Y2K-skins (11:08) and preset-assembly (11:24) workers.
Per-menu completion is PARTIAL (see below): 3 of the spec's 8 menus wired,
4 explicitly deferred by the spec itself, 1 preset-only. The deferred remainder
is reported as still owed, NOT bundled into a guessed PR here — the spec warns
those panels are skin/CSS-defined and must not be repainted by guesswork, and
the pause code itself states the panel background is owned by the skins work.

## Evidence (all read from main e3fd1015 via GitHub API, not local copies)

### Spec + variants data (present, sizes match prior show-and-tell spot-check)
- docs/ui-art/day-night-menu-spec.md — 10,738 bytes, blob 2dd0441da09922b2b92aadcefbba2677a39c3626.
  Header still says "spec only, NOT wired" — DOCS STALENESS: its own
  "Wiring status (stacked wiring PR)" section and the code below show wiring
  landed after that header was written. Do not quote the header as current.
- docs/ui-art/day-night-menu-variants.json — 4,794 bytes, blob
  e285b74ccc1398e49486ff8583b6248497fb3844. 8 menus, 4 palettes
  (MORN/DAY/EVE/NITE), periods MORN 4-9 / DAY 10-17 / EVE 18-20 / NITE 21-23 /
  LATE 0-3 folds to NITE, gradual-transition rule, locked default exempt.
- Palette fidelity: the JSON palettes match src/lib/menuCustom.ts
  DAY_NIGHT_COLOURWAYS (lines 127-132) value-for-value — e.g. DAY accent
  #22d3ee / panel rgba(22, 35, 58, 0.92) / tint rgba(34, 211, 238, 0.06);
  NITE accent #818cf8 / tint rgba(129, 140, 248, 0.14); MORN #fbbf24;
  EVE #f472b6. No invented colours.

### Wiring module
- src/lib/dayNightMenuVariants.ts — 6,144 bytes, blob
  118450c164b5e97d567dc489c564f1eead8247b1, 148 lines. Exports
  getDayNightMenuVariant(), dayNightMenuVariantFor(settings, now),
  dayNightMenuVarStyle(), scaleTintAlpha(). Resolves once per menu render
  from loadMenuCustom() (the SAME Batch B Settings storage key — no new key,
  no new settings row). OFF resolves to DAY; CUSTOM to the stored period;
  AUTO to the device clock with last-hour blending via resolveDayNightPalette.
  Tint strength scales tint alpha only (100 = colourway alpha, 0 = no overlay,
  palettes still change). Header: locked default TITLE and v32 MAIN MENU
  never call this module, logo stays the uploaded PNG, never font text.

### Live-path importers (the wiring proof — grep over all 196 src .ts/.tsx files fetched from main)
- src/components/game/GameShell.tsx — PauseMenu: line 10 imports
  { getDayNightMenuVariant, dayNightMenuVarStyle }; line 33
  `const dnVariant = getDayNightMenuVariant();` (once per render); line ~104
  tint overlay `<div ... style={{ background: dnVariant.tint }} />`; line 105
  panel spreads `...dayNightMenuVarStyle(dnVariant)`. Panel background itself
  is deliberately NOT overridden (comment: Y2K skin class owned by skins work).
- src/components/game/DialogueBox.tsx — line 9 imports getDayNightMenuVariant;
  line 127 resolves it once per render; line 222 passes
  `accent={dnVariant.vars['--menu-daynight-accent']}` to StdWindow (frame
  accent only; Batch A panel background NOT overridden, per spec).
- src/components/game/SettingsScreen.tsx — the selection control itself:
  lines 492-495 DAY/NIGHT MODE / PERIOD / GRADUAL TRANSITION / DAY/NIGHT TINT
  rows; lines 243/296 applyMenuCustom(c) on save/back ("live on return");
  lines 630/677-678 its own equivalent tint div (renderPalette.tint,
  opacity = tint/100). Its line 496 note ("tint while pausing/playing is
  NEED — PauseMenu has no Settings entry yet") is now STALE: PauseMenu IS
  wired (GameShell above). Docs/comment staleness only.
- src/lib/menuCustom.ts — 21,207 bytes, blob e5a3589f7dd2f5a2723404c80774d3ea154a54f5.
  applyMenuCustom() lines 431-448 sets all 7 vars on :root, including the
  two the spec said were missing before: --menu-daynight-panel (441) and
  --menu-daynight-muted (444), plus accent/text/sky-top/sky-bottom/tint.
  resolveDayNightPalette lines 197-207: OFF -> DAY (203), CUSTOM -> stored,
  AUTO -> clock/blend. TIME_OF_DAY_BY_HOUR lines 88-98 (HeartGold gf_rtc).
- src/main.tsx — 1,109 bytes, blob 44dc7626a41039e5916062e01f83e0ed1312ebdc.
  Line 7 imports loadMenuCustom/applyMenuCustom; line 16
  `applyMenuCustom(loadMenuCustom());` at boot, before first paint.
- Code-search API returned total_count 0 for dayNightMenuVariants (indexing
  quirk, not evidence of absence) — the grep above over the full fetched src
  tree is the authoritative check and finds exactly the 2 component importers.

### Exemption honoured (grep: 0 hits)
- TitleStartScreen.tsx, TitleScene.tsx, LockedStage.tsx: 0 dayNight /
  menu-daynight hits. Locked default title + v32 main menu untouched by
  day/night wiring, as the spec requires.

## Per-menu score vs the spec's 8 menus
- Settings — WIRED (Batch B tint + rows, above).
- Pause — WIRED (vars + scaled tint overlay, above).
- Dialogue — WIRED, accent only (panel background intentionally not overridden).
- Bag, Shop, Battle, Save-slots — NOT WIRED: 0 dayNight/menu-daynight hits in
  components/views/BagView.tsx, ShopView.tsx, BattleView.tsx, components/SaveMenu.tsx.
  This is the spec's own "NOT WIRED HERE (still owed, not guessed)" list:
  their panels are skin/CSS-defined and were to wait for the skins work
  (PR #151, now wired per the 11:08 worker) rather than be repainted by guess.
- Main-menu — preset ONLY, NOT wired: title files have 0 hits, so even
  non-locked presets do not yet receive a day/night variant. Locked v32
  correctly receives none.
- Roster/party + PC — NOT specified in this spec (no skin preset when the
  spec was written) and NOT wired: 0 hits in RosterView.tsx / PcView.tsx.
  Separate scope; the skins worker has since wired their skins, but their
  day/night rows were never specced — do not guess them here.
- Score: 3/8 spec menus wired = 37.5%; core infrastructure (module, palettes,
  selection rows, boot application, root vars) 100% on main.

## Why no PR was opened (explicit)
1. The task's PR trigger is "if NOT wired" — the core wiring IS on main, so a
   core-wiring PR would duplicate landed work.
2. The remainder (bag/shop/battle/save panel+accent, preset-menu application,
   roster/PC rows) is not a single mechanical wiring step: each view's accent
   hook differs, skin panels own the backgrounds, and the spec explicitly
   deferred these rather than guessing. A PR here would be guesswork that
   risks clobbering skins wiring.
3. The standing Mars decision (confirm restored tree as the correct UI Art
   baseline before new wiring PRs stack) is still open; stacking a 4-view
   wiring PR ahead of it would violate the caution carried from the 11:18 run.
4. Nothing about this remainder needs Mars's default-change yes (default stays
   exempt in every path above), but the scope decision — vars+tint-only vs
   panel recolour for skin-owned panels, and preset-menu application — is a
   Mars/lane decision, not something to guess in a PR.

## Still owed for day/night variants (not claimed, not bundled)
- Bag / shop / battle / save-slots panel + accent recolours (4 menus).
- Main-menu preset-only day/night application (preset path has no dayNight import).
- Roster/party + PC day/night rows (unspecced; needs a spec row first, not a guess).
- Live device playtest of pause/dialogue variants across periods (OFF=DAY,
  midnight no-jump) — code paths exist, no playtest verified by this run.
- Docs-only cleanups (no code): spec header "NOT wired" vs landed wiring;
  SettingsScreen line 496 NEED note vs wired PauseMenu.

## Guards honoured
- 0 files changed in the repo, 0 deletions, no push, no PR opened, no merge,
  no publish/deploy, no Netlify touch, default title/menu untouched, logo
  untouched. Open PRs #105 / #116 and the other 14 "Land:" PRs from 11:21-11:22
  CDT were not touched, rebased, reviewed, merged, or bundled. No other lane's
  pieces touched (backgrounds, cutouts, music, sprites named only as owed by
  their lanes where the spec names them). No publish, merge, or playtest claimed
  that was not verified. All reads were GitHub API GETs against main e3fd1015.
- Fetch artefacts for this run (read-only copies, NOT repo changes):
  hidden_files/day-night-verify-20261029/ (fetch_main.py, fetch2.py,
  fetch_src.py, tree.json, main.json, spec, variants JSON, dayNightMenuVariants.ts,
  timeOfDay.ts, src-main/ = all 196 src files as fetched from main).
