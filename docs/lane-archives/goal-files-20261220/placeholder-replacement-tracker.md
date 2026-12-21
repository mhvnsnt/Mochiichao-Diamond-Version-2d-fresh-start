# Placeholder replacement tracker — piece by piece until fully replaced

Mars's workflow (2026-10-25): fill every gap with a placeholder first, then
modify and build on top of it piece by piece until it is fully replaced by our
own stuff. A releasable build has placeholder count 0.

Placeholders are built from our own manifests and reference data shapes
(coloured silhouette/blob + name + stats), marked PLACEHOLDER, local only,
never committed to the public repo, never shipped as original art. Official
art/code/ROMs are NOT the placeholder source — the placeholder is a template
for layout, flow, and timing, and replacement means original work in,
placeholder file and all references out.

## Status key
- ORIGINAL — original Mochiichao work, in the repo or ready for a PR
- PLACEHOLDER — template filling a gap, local only, to be replaced
- MISSING — no placeholder yet, gap still open

## Creatures (roster 001-046 + 331, plus 147/148)

| ID | Creature | Sheet | Walk | Attack/Hit/Faint | Status |
|----|----------|-------|------|------------------|--------|
| 147 | Dorowani | ORIGINAL (192x64, front/back/side, on main via PR #11) | PLACEHOLDER (static sheet, no walk cycle — GLBs are static poses) | PLACEHOLDER (front/back reused for battle) | Partially original — walk + battle poses still to replace |
| 148 | Gabu | ORIGINAL (192x64, front/back/side, on main via PR #11) | PLACEHOLDER (same as above) | PLACEHOLDER (same as above) | Partially original — walk + battle poses still to replace |
| 001 | Mochii | PLACEHOLDER (Sprite Art lane has 3 high-res model sheets: main, angles, angles+lighting — not yet in-game sheets) | MISSING | MISSING | Placeholder → original in-game sheet next |
| 004 | Razorgater | PLACEHOLDER (Sprite Art lane: 3 sheets, eye-colour drift unresolved: main red eyes vs angles blue eyes — Mars to pick) | MISSING | MISSING | Placeholder → original, after eye-colour pick |
| 007 | Tyrage | PLACEHOLDER (Sprite Art lane: 3 sheets) | MISSING | MISSING | Placeholder → original in-game sheet next |
| 002,003,005,006,008,009 | Starter evolutions | PLACEHOLDER | MISSING | MISSING | Blocked on starter naming decision (roster vs original vs reforged) — do not rename silently |
| 010-046, 331 | Rest of roster (Kittember, Pyropaw/Manticlaw line, etc.) | PLACEHOLDER (manifests SPEC-complete for all 47, no in-game sheets yet) | MISSING | MISSING | Placeholder → original in manifest batch order |
| 047-146 | Gap to fill as built | MISSING | MISSING | MISSING | Fill as built, all gens mixed into one game |

## Systems / UI

| Piece | Status | Note |
|-------|--------|------|
| Full-screen mobile fit | PLACEHOLDER → in pass 1 | Was a little centred box with black bars, clipped B button — pass 1 requirement |
| Real game menus (title, main, pause, roster, shop, battle) | PLACEHOLDER → in pass 1 | Was terminal frame (M. OS // CHRONICLES, mono, bracket buttons) |
| PixiJS world renderer | PLACEHOLDER → in pass 1 | Was CSS fake perspective + emoji |
| PixiJS battle (Arena basics) | PLACEHOLDER → in pass 1 | Was CSS grid + PokeAPI GIFs + mono log |
| Sprite loader (64x64, front/back/side, JSON manifest) | In pass 1 | File swap = placeholder → original, no code change |
| GRID ASSET FORGE / SpriteGenerator in player menus | REMOVE in pass 1 | Placeholder generator leaking into Roster — dev-only at most |
| PokeAPI sprite URLs at play time | REMOVE in pass 1 | Replace with sheet loader + silhouette fallback |
| Garden mode | Design done, code MISSING | garden-mode-spec.md, blocked on roster unify |
| Ring Capture | Design done, code MISSING | Ranger loop, does not replace Luigi Cubes |
| Arena doubles / full VFX library | Design done, code partial | Arena spec on main, singles timeline first |
| Creature Mode (play-as-creature real-time) | Design done, code MISSING | creature-mode-spec.md, blocked on unify + PixiJS + walk sprites |
| Audio | MISSING (0%) | No audio plan confirmed yet |

## Replacement rule (per piece, no exceptions)

1. Placeholder in, marked, purpose tested (layout / flow / timing)
2. Original in, clean name, from the creature's/system's own manifest
3. Placeholder removed, file + all references
4. Verified in game (world / battle / menu as applicable)
5. Release-build check (placeholders disabled, build passes)

Count placeholders explicitly in every build report. Do not call a piece
done while it is still a placeholder.
