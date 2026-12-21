# UI Art Crystal m1 port — run 2026-10-30 ~20:35 CDT

## Heads checked
- fresh-start main: 17e7161f (moved from 52ce76b6 cited in the task; file SHAs below still match the cited ones)
- Crystal main: a7c0f977 | feat/m1-playable-start: bd0fdc8a | feat/m1-dojo1-playthrough: 652408e1 | feat/m1-cover: 652408e1

## FONTS DIFF VERDICT — PR NOTHING (deliberate m1-chain change, held)
- main version: 11,164 B, SHA 3ced72fe2aa0d6b8c88ba6ecfb0471e0f3021cc1 (fresh main + Crystal main)
- m1 version: 11,414 B, SHA 1bbe6c9236f9976c8dc83a14b9ca387c52b6d8a8 (all three feat/m1-* branches, identical)
- Diff (fonts.diff, 250 bytes): (1) adds `import { M1_SHOW_ALL } from './m1';`
  (2) font-apply loop: `fontById(id)` -> `fontById(M1_SHOW_ALL ? id : roles.dialogueFont)`,
  with comment "M1 (2026-10-29): every role uses the readable dialogue font so the
  HUD and menus stop dropping digits. Saved choices are untouched; ?all restores them."
- Evidence it is a NEWER m1-specific addition, not an older fork: arrived in m1 commit
  bd0fdc8a (2026-10-29 19:40 UTC) "M1 playable start: ... readable fonts"; src/lib/m1.ts
  (636 B, SHA 48d656fc) exists ONLY on feat/m1-playable-start, absent on both mains.
- Why no PR either direction: overwriting m1 with main's version would clobber m1's own
  readable-fonts fix; porting m1's version to main would import an m1-only module and
  change main's font behavior. Neither side is a UI Art lane item. Held, not owed as a port.

## Audit this run (SHA + size, 20 items x 4 Crystal destinations = 80 checks)
- Byte-identical everywhere: titleScreenPresets.json 6,957 B cb474330,
  startScreenPreset.ts 11,274 B 601f83ae, StartScreenCreator.tsx 24,806 B 2e6f5d26,
  day-night-menu-variants.json 4,794 B e285b74c, all 13 docs/ui-art/menu-skins/ files,
  both src/lib/creator/ files (index.ts 32 B, soundCreator.ts 14,359 B).
- Only divergence: fonts.ts on the 3 m1 branches (see verdict above).
- Spot-check re-confirmed: lockedV32Menu.ts 18,575 B 052f1859, menuSkins.ts 14,741 B
  cf1e5553, day-night-menu-spec.md 10,738 B 2dd0441d identical at all 5 refs;
  src/lib/dayNight.ts absent (404) everywhere — still owed as new work, not a port item.

## Counts
- Present on Crystal m1 chain: 20/20 items at all 4 destinations = 100% present.
- Byte-identical: 77/80 checks = 96.3%; 3/80 = the held m1 fonts divergence.
- Including the re-confirmed set: 93/96 checks identical, 3 held.
- PRs opened: 0. PRs merged: 0. Nothing was genuinely missing or portably divergent,
  so no PR was warranted. No files changed, nothing deleted, no writes to any repo.
- Still owed (outside this port's scope, needs Mars or its lane): dayNight.ts implementation
  (spec + variants exist, code absent everywhere); painted/title backgrounds remain
  show-first only (audited, not wired, not published); creator Phase 2 export beyond
  the existing soundCreator.ts + StartScreenCreator.tsx was not found as a separate
  file on fresh main, so there is nothing further to port in the listed creator set.
