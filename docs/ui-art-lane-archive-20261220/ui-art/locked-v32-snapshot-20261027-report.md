# Locked v32 FULL SNAPSHOT preset — Item 4 — report (2026-10-27)

## PR (OPEN, NOT merged, NOT published to Pages)

- PR #328: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/328
- Branch: `feature/locked-v32-full-snapshot-20261027`, created from live main
  `e63ac0017fea86c2ab3c00cd4adc0306d368454c` (patch file blobs built
  against main `f5fa59a4`; the one edited file's blob was verified
  unchanged across that move — intervening merges were docs/tiles-only).
- PR head: `37bf982e50e641307329fbd705d50e4a09548f7e`.
- Mergeable: **True**, mergeable_state: **clean**, merged: **False**,
  guard check: **completed / success**. No merge performed (per task).
- No decision-gated PR touched (#261, #260, #233, #215, #214, #212,
  #206, #199, #157, #155, #154, #153, #167); #260 was read-only
  inspected, then found merged on main.

## Files changed (3 files, 0 files deleted, +506/-0 lines, API-verified)

- NEW `src/lib/lockedV32Snapshot.ts` (+299/-0) — snapshot type,
  build/load/restore/active/menu accessors, 19-dimension list,
  editor-working clear. Uploaded blob matches the local file by full SHA.
- EDIT `src/components/game/SettingsScreen.tsx` (+27/-0) — import +
  restore handler + `RESTORE LOCKED V32` (Settings screen) +
  `RESTORE LOCKED V32 (SNAPSHOT)` (Menu Creator page 4). Blob matches.
- NEW `docs/locked-v32-full-snapshot-20261027.md` (+180/-0) — spec,
  19 dimensions, #260 reconciliation, limits, verification. Blob matches.
- Deliberately NOT edited: `IntroSequence.tsx`,
  `MainMenuBackground.tsx` (the merged editor owns that render path;
  restore clears its working preset so it returns locked),
  `lockedV32Menu.ts`, the logo PNG, `puffy-cloud.svg`.

## Gates + verification

- Vite build PASSED on the exact uploaded code (exit 0, "built in
  2m 15s", main bundle `index-d-LEsOdc.js` 2,383.00 kB).
- Local `tsc --noEmit`: 2 errors, BOTH in files this PR does not touch
  (`IntroSequence.tsx` missing `PINNED_SUBTITLE_FONT` import — a
  pre-existing main defect from the editor merge — and
  `wiring/phase4-garden.ts` `fruit` property, pre-existing). 0 errors
  in this PR's files. The API guard nevertheless completed success.
- Headless restore round-trip (esbuild bundle + Map-backed
  localStorage shim, no browser): ALL PASS — 19 dimensions pinned
  (canvas 1200x1500, logo V32_MATCHED x150 y180 w900, cloud frame +
  imgBox 224,599,825x264, panels, fonts, arcs, orbits, phi fade,
  slow-rise default + perfect-as-option, FORMULA v2 300 symbols,
  settings/custom deep-equals); change-away → restore → change-away
  → restore; editor round-trip (save working preset → not active →
  restore clears it → editor active == locked config → ACTIVE).
- NOT verified: live-browser/phone tap-through of the Settings row
  and main-menu render (no live browser available to this worker).
  That remains owed before this item is called live-verified.

## PR #260 reconciliation — VERDICT: MERGED, BUT STILL FALLS SHORT

#260's Menu Editor is now on main (`menuEditor.ts` on main,
`getActiveMenuConfig()` rendered by Intro/MMB). It still falls short
of the true-restore definition: (1) no RESTORE row in Settings itself
(editor panel only); (2) its restore is draft-then-save, not one-click
persisted; (3) it does not atomically restore all settings/custom/
preset/title pick; (4) nothing previously cleared the editor working
preset — not even the old RESET row — so after editor edits the edited
menu stayed on screen. This PR supplies exactly those four missing
pieces and does not duplicate the editor.

## Percentage

- Snapshot scope: **19/19 = 100%** of the defined snapshot dimensions
  (built + headless-verified). Live phone tap-through is still owed
  before the item is called live-verified.
- Locked animation default on current main is slow-rise (Mars
  2026-10-26 19:54 CDT), NOT perfect; symbol field is FORMULA v2
  (300 entries), NOT the superseded measured 285 set. The snapshot
  follows the live locked values and never re-decides them.
