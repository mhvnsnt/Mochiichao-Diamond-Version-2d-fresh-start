# Creator Phase 2 export + asset-listing wiring — verification on main, 2026-10-29

## Verdict: WIRED ALREADY — NO PR OPENED

- Checked: Thu 2026-10-29 ~11:40–11:55 CDT, read-only GitHub API against canonical repo
  `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`.
- Main head verified: `e3fd10159988c02ff296e859266f54addb73b303` — commit message
  "Merge pull request #103 from mhvnsnt/feature/sequence-build-1-resolved / Sequence build 1 —
  SEQUENCE-PLAN + Sequences 1–2 playable (resolved onto restored main)". Matches the task's
  expected head exactly.
- Full main tree fetched (not truncated): 26,274 entries, 23,335 blobs.
- Definition used (not guessed): the 2026-10-26 UI-lane drive checkpoint defines this item as
  "Phase 2 video export (0/1) + creator-component wiring to asset listing (0/1, listing 87/87
  on main)", delivered as old-lineage PR #155 (branch feature/creator-phase2-export-asset-wiring,
  +1164/−106, 8 files). Both halves are present on restored main e3fd1015, so the item is
  wired regardless of which old-lineage merge/restore step carried it over. No new definition
  was invented.
- Guards kept: 0 files created/modified/deleted in the repo, no PR opened, no merge, no publish,
  no touch to open PRs #102/#104–#117/#10/#11/#12, no fonts/painted-backgrounds/research/Gabu/
  skins/presets/day-night work bundled, default title/menu untouched, logo PNG untouched.

## Evidence — export half (video export, both creator screens)

File: `src/lib/introVideoExport.ts` — size 19,603, blob SHA `bcb2422d84aa1ad18e19a63783138e1ca6ce17be`
- Export dimensions: `INTRO_EXPORT_WIDTH = 1280`, `INTRO_EXPORT_HEIGHT = 720`,
  `START_EXPORT_WIDTH = 720`, `START_EXPORT_HEIGHT = 900`, `START_EXPORT_SECONDS = 6`,
  `INTRO_EXPORT_FPS = 60` (lines 77–84).
- Functions: `pickExportMimeType()` (WebM VP9 → VP8 → WebM → MP4 fallback),
  `loadComponentImages()`, `drawIntroFrame()`, `drawStartFrame()`,
  `startCanvasRecording()` (canvas `captureStream` + `MediaRecorder`, `done: Promise<Blob>`,
  cancel rejects `Error('cancelled')`), `downloadRecordedVideo()`, `introExportDuration()`.
- In-screen copy itself states "Video export is LIVE since Creator Phase 2" in both screens.

File: `src/components/game/IntroVideoCreatorScreen.tsx` — size 40,692, SHA `4f8a8070786e48b63a69b6dcd8173ae7b230bcd2`
- Imports `drawIntroFrame, startCanvasRecording, pickExportMimeType, exportFileExtension,
  loadComponentImages` from `../../lib/introVideoExport` (lines 62–65).
- `EXPORT VIDEO ►` button → full-screen export mode (not a popup) → `● RECORD VIDEO` →
  `startCanvasRecording(canvas, duration, drawIntroFrame…)` with progress → blob →
  `DOWNLOAD VIDEO` via `downloadExport()` (lines 314–375, 681–695, 375–409).
- Export gathers picked components: `allIds = [...new Set(snapshot.scenes.flatMap(s =>
  s.openSourceComponentIds || []))]`, `components: await loadComponentImages(allIds)`.

File: `src/components/game/StartScreenCreator.tsx` — size 24,806, SHA `2e6f5d26ca780d1322dbc287e9f4a401bcdfb72e`
- Imports `drawStartFrame, startCanvasRecording, pickExportMimeType, exportFileExtension,
  loadComponentImages` from `../../lib/introVideoExport` (lines 15–18).
- Same chain: `EXPORT VIDEO ►` → export mode → `startCanvasRecording(…, drawStartFrame…)`
  with `preset.openSourceComponentIds` loaded via `loadComponentImages` (lines 153–188, 369).
- In-screen copy: "Video export is LIVE (Creator Phase 2, MediaRecorder web route, WebM,
  6 s hold, silent)" (line 384).

## Evidence — asset-listing wiring half (creator components ↔ on-main listing)

File: `src/lib/openSourceAssets.ts` — size 32,563, SHA `777e33a0d47511b2009bd01a5eead767d7f217a0`
- `OPEN_SOURCE_ASSETS` array: **87 entries** (counted by `id: '` occurrences) — matches the
  checkpoint's "listing 87/87 on main".
- 87/87 entries carry both `intro-video-creator` and `start-screen-creator` in `creatorUse`
  (88 grep lines for `intro-video-creator` = 87 entries + 1 type-definition line 28, verified).
- Exports `openSourceAssetUrl()`, `openSourceAttribution()`, `openSourceAssetsByIds()`.

File: `src/components/game/OpenSourceAssetPicker.tsx` — size 5,546, SHA `1144ac4b012288953af8af506787181286d983d9`
- Imports the listing from `../../lib/openSourceAssets`; renders pack + licence +
  attribution-required flag per option ("Every option shows its pack, licence and attribution
  line where the listing carries one").

Wiring into both creator screens:
- `IntroVideoCreatorScreen.tsx`: imports `OpenSourceAssetPicker` (line 59) and
  `openSourceAssetsByIds, openSourceAssetUrl, openSourceAttribution` (lines 67–68); picker
  rendered at line 655 with `selectedIds={scene.openSourceComponentIds || []}`; toggle at
  lines 299–301; picked assets shown with attribution + thumbnail preview (lines 664–673).
- `StartScreenCreator.tsx`: imports `OpenSourceAssetPicker` (line 12) and the same listing
  helpers (lines 20–21); picker at line 330 with `selectedIds={preset.openSourceComponentIds
  || []}`; toggle at lines 155–156; preview at lines 338–347.
- Storage + validation on both preset types:
  - `src/lib/introVideoCreator.ts` (size 19,187, SHA `c53f6dcf64a36b1729b64e122249afe1a4c18ea6`):
    `IntroVideoScene.openSourceComponentIds?: string[]` (line 193), default `[]` (line 248),
    import validation "openSourceComponentIds must be an array" (lines 429–434).
  - `src/lib/startScreenPreset.ts` (size 11,274, SHA `601f83aefcdeb1051f390ab9331b12311d19f79b`):
    `openSourceComponentIds?: string[]` (line 145), default `[]` (line 159),
    validation (lines 187–192).
- Drawn into exports where the kind fits: both screens' export paths pass the loaded picked
  component images into `drawIntroFrame` / `drawStartFrame`; in-screen copy states this
  ("drawn into the exported video where the kind fits").

## What is still owed (NOT this item, NOT newly opened here)

- Browser playtest of a real recorded export (press RECORD VIDEO in each creator, confirm a
  playable download): 0/1 — build/tsc cannot exercise MediaRecorder/canvas capture. This is a
  live-browser follow-up, not a missing wiring piece, and this subagent cannot run a live
  browser. Flagged for the parent to delegate, not claimed done.
- MP4-as-default + audio track: 0/2 — MP4 is a fallback only; exports are silent because the
  music slot is name-only (stated in-screen). Same status as the 2026-10-26 delivery note.
- Day/night follow-up (4 menus + playtest), painted/title backgrounds (show-first only),
  fonts, research finish: separate items, untouched here per scope guards.

## Baseline sanity note (not a stop condition)

- Earlier restore reports quoted "233 src/assets/sprites-2d/ files". On e3fd1015 the count is
  177 blobs under `src/assets/sprites-2d/` + 57 tree entries under that prefix = 234 entries —
  i.e. the 233 figure counts tree entries, not blobs. Head SHA, commit message, tree size, and
  the creator files all match the expected restored baseline, so the tree does NOT look wrong
  as a baseline for this item. No stop triggered. (Sprite-lane counts are that lane's to
  reconcile, not this worker's.)

## Result counts

- Creator Phase 2 export: 1/1 wired on main = 100% (2/2 creator screens with EXPORT VIDEO).
- Creator-component asset-listing wiring: 1/1 wired on main = 100% (87/87 listing entries
  tagged for both creators; picker live in both screens; storage + validation on both preset
  types).
- PRs opened by this worker: 0. PRs merged by this worker: 0. Files changed in repo: 0.
- Prior old-lineage PR #155's content is present on main; whether it arrived via a later
  old-lineage merge or via the #99 restore is not determinable from the main tree alone and
  does not change the verdict — the code is on main now.
