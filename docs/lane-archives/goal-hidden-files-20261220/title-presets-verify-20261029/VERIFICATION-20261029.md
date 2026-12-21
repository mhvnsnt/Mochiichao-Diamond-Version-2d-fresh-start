# Title-screen preset assembly — verification on canonical main, 2026-10-29

## Verdict: VERIFIED DONE — already wired on main. NO PR opened, NOTHING changed.

- Canonical repo: `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`
- Main head verified via GitHub API: `e3fd10159988c02ff296e859266f54addb73b303`
  ("Merge pull request #103 … Sequence build 1 — resolved onto restored main").
  Matches the expected `e3fd1015` head. Authenticated as `mhvnsnt`.
- Method: read-only GitHub Contents API reads at `ref=main` (surrogate-credential
  pattern from `custom.github-api`); no token in any command, file, or log.
  Code-search API returned 0 for "preset" (index gap), so every claim below
  rests on the full file contents fetched from main, not on search.

## Question answered

Can a non-default title preset actually be selected/applied without changing
the default, and does the default stay untouched? **Yes — both, on main.**

## The live selection path (all on main, all line numbers from main contents)

### 1. Preset registry — 10/10 presets defined

- `src/lib/titleStartScreens.ts` (11,991 bytes, 232 lines): `TITLE_START_SCREENS`
  lists all 10 ids, identical to the seam spec's table:
  `title-snow-yogiferno`, `title-grass-sproutle`, `title-water-dorowani`,
  `title-sand-tyrage`, `title-stone-razorgater`, `title-forest-gabu`,
  `title-rain-mochii`, `title-night-wispkin`, `title-mythar-mythar`,
  `title-lantern-kittember`. Each carries biome + creature + figure cutout +
  video slug. `validateTitleStartScreens()` reports gaps, never substitutes.
- `src/lib/titleScreenPresets.ts` (22,031 bytes, 352 lines) — the seam's own
  registry — is also on main, with the same 10 ids
  (`TITLE_SCREEN_PRESET_IDS`, line 195), `validateTitleScreenPresets()`
  (line 258), `toTitleSceneProps()` (line 299).
- `docs/ui-art/title-screen-presets-seam.md` on main: 10,044 bytes (matches
  the expected size). `docs/ui-art/menu-skins/` holds 13 files (README +
  11 skin JSONs + CSS + skins.json).

### 2. Selection UI — Settings TITLE SCREEN row (selectable, persisted)

`src/components/game/SettingsScreen.tsx` (78,902 bytes, 772 lines):

- Line 22: imports `TITLE_START_SCREEN_CYCLE, getSelectedTitleStartScreenId,
  setSelectedTitleStartScreenId` from `../../lib/titleStartScreens`.
- Line 213: `titleChoice` state initialises from the stored pick, so the
  choice persists across sessions.
- Lines 214–216: `cycleTitleChoice` walks `TITLE_START_SCREEN_CYCLE`
  (= `[null, ...10 ids]`, null first = Locked Default) and saves immediately
  via `setSelectedTitleStartScreenId(next)`.
- Line 341: row `{ label: 'TITLE SCREEN', … }` — LEFT/RIGHT cycles; its note
  states "Locked Default = the locked phi title, unchanged" and "RESET TO
  LOCKED DEFAULT clears it".
- Line 342: `RESET TITLE SCREEN` row clears only the pick, back to Locked
  Default. Lines 270–275 and 297: full RESET TO LOCKED DEFAULT (v32) also
  clears the title pick.
- Lines 668–670: Settings preview strip renders the picked preset
  (`resolveTitleStartScreen(titleChoice)` → biome/figure/creature props,
  `startPrompt: false`); Locked Default shows no strip.

### 3. Application — IntroSequence TITLE phase renders the pick, default untouched

`src/components/IntroSequence.tsx` (64,736 bytes, 1,130 lines):

- Lines 27–30: imports `TitleStartScreen`, `PresetTitleErrorBoundary`,
  `getSelectedTitleStartScreenId / resolveTitleStartScreen /
  setSelectedTitleStartScreenId`.
- Line 130: `titlePreset = resolveTitleStartScreen(getSelectedTitleStartScreenId())`.
- Lines 409–510 (TITLE phase): if `titlePreset` is set, renders
  `<TitleStartScreen preset={titlePreset} … />` inside
  `<PresetTitleErrorBoundary>`; the boundary fallback shows the preset's
  painted background + locked overlay + a working RESET button, never a
  black screen. Comment at lines 411–421 states: "With no pick (null), this
  branch is skipped and the locked default below renders exactly as before
  — the default title code is untouched, not moved behind a flag."
- Press behaviour reused, not redefined: M3 chirp + white fade 350ms →
  MAIN_MENU (same existing `advanceIntro` path).

### 4. Preset scene + failure shell

- `src/components/game/TitleStartScreen.tsx` (12,228 bytes, 268 lines):
  renders the selected preset's lazy video + `TitleScene` + locked logo
  PNG / subtitle / press overlay; R resets to the locked default; a failed
  video falls back to the same preset's painted background, never another
  preset's art.
- `src/components/game/PresetTitleErrorBoundary.tsx` (3,475 bytes, 80 lines):
  on error, clears the stored preset back to the locked default so the game
  is never trapped by a preset; "The locked default never mounts this
  [boundary]" (line 32).
- `src/components/game/TitleScene.tsx` (48,705 bytes, 956 lines): additive
  `fullHeight` prop only — default `false` (line 88), so every other caller
  keeps the 180px preview strip exactly as before (line 939).

### 5. Storage safety + default-untouched guards

- Storage key `mochiichao_player_title_screen_preset` (player-scoped, in
  both `titleStartScreens.ts` and `titleScreenPresetSelection.ts`).
  Unknown / stale ids read back as `null` = locked default, never a broken
  scene; storage errors (private mode) also fall back to the locked default.
- Logo is PNG imports (`mochiichao-main-logo.png`,
  `m-heavensent-studios-logo.png` in TitleStartScreen), never font text.
- No preset is the default; no selection path writes over the locked
  default; clearing the pick restores the phi stage.

## Honest nuance (not a gap in the functional requirement)

The seam doc's own selection module, `src/lib/titleScreenPresetSelection.ts`
(4,067 bytes, 88 lines: `TITLE_SCREEN_PRESET_CYCLE = [null, ...ids]`,
same storage key, same null-fallback rules), IS on main — but none of the
live-path files fetched import it. The live UI path uses
`titleStartScreens.ts`, whose header explains it was deliberately built
with ids and storage key identical to the old PR #157/#199 modules so it
merges without colliding with them. Functionally the seam's requirement
(selectable presets, default untouched) is met by that path; wiring a
second, duplicate Settings row around `titleScreenPresetSelection.ts`
would duplicate live UI, not add capability — so no PR was opened for it.

Related doc staleness (docs-only, NOT bundled here, flagged for a later
docs touch): the seam doc still says its wiring "targets the #157 branch,
NOT main, and is blocked on #157 merging first", and `titleStartScreens.ts`
still says the #157/#199 modules are "NOT on main". Both statements are
outdated — the registry and the selection module are on main now via the
restore lineage. The seam doc's "creator-screen plumbing: 0/1 — still owed
after PR #155" item is a separate, creator-lane scope and was not touched.

## Scope discipline (per task guards)

- No PR opened, no file created/edited/deleted in the repo, no merge,
  no publish/deploy, no Netlify touch.
- Not bundled: day/night variants, fonts, painted backgrounds, creator
  Phase 2, Gabu relabel, skins changes, publish f6205c18, phone re-test.
- Other lanes' pieces (backgrounds, cutouts, music, sprites) named only
  as owed by their lane, not touched.
- Baseline trust: main head matched the expected `e3fd1015` exactly and
  the restored tree contains the full title-preset file set, so there was
  no restored-tree doubt requiring a stop.

## What is still owed elsewhere (not this item)

- Live playtest of a selected preset on a device (seam doc GAP: 0/1).
- Creator-screen preset plumbing (seam doc: owed after PR #155) — creator lane.
- Per-preset music themes (0/10; all share the `title` theme) — Title Music lane.
- Whether presets should also carry the logo PNG — Mars decision, flagged
  in the seam doc, not silently added.
