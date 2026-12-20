# Every part checklist — one comprehensive pass, then edit the bits

Mars (2026-10-25): do every single part you can in one pass, from every
game/system we have, because piece-by-piece leaves missing pieces for him to
have to name. Then we do the bits-and-pieces naming while editing.

Rule: every part below must EXIST in the build as a wired screen/system in
pass 1, even if some are placeholder versions (marked, local-only, never
shipped as originals). Editing later = improving/replacing named pieces, not
discovering missing systems.

## Checklist (pass 1 must report each as done-original / done-placeholder / missing-and-why)

- [ ] Title screen (full-screen, MOCHII STUDIOS / MOCHIICHAO / DIAMOND VERSION / PRESS ANY KEY)
- [ ] Main menu (Continue / New Game / Roster / Save / Settings placeholder)
- [ ] Pause menu (overlay on world, Roster / Bag-Shop / Save / Quit to Title)
- [ ] Save / Load / Continue (existing saveSystem, localStorage, no new format)
- [ ] World — full-screen PixiJS canvas, walk, camera follow, collisions, signs, time-of-day
- [ ] World maps — all landmarks: Sector 0 Boot Harbor, Binary Woods, Cave of Echoes B1F, Neon City, Scrap Junkyard, Mauveville Arena (Gauntlet), Castagnoli Island, Luigi's Mansion
- [ ] NPC dialogue (Hex battle dialogue at minimum, Prof. Aeon / Mochiko / rival structure)
- [ ] Battle singles — Arena timeline basics, HP bars in UI layer, move menu, EXP/level-up, money
- [ ] Battle doubles layout structure (Arena default structure, even if VFX placeholder)
- [ ] Catch — Luigi Cube (Shop 250 CR), catch math, Caught state
- [ ] Flee / Victory / Defeat / blackout flow
- [ ] Roster / Party — list + detail, sheet images, stats, moves, HP, elements
- [ ] Shop — buy/sell, CR, Luigi Cube, Mend Patch (150 CR, restores 50 HP)
- [ ] PC / storage — render it (was declared, never rendered), even as a basic storage list
- [ ] Mochi Garden — Mainframe Gardens reachable location: Academy / Market / race track / sparring ring / farm plots, Garden Stats, alignment, Form I/II display
- [ ] Ring Capture — Ranger-style loop, separate from Luigi Cubes
- [ ] Arena Mode — Colosseum presentation selectable mode, bigger sprites, camera, doubles layout
- [ ] Creature Mode — play-as-creature reachable: WASD, moves 1-4, dodge, tag-switch
- [ ] Cheat console — native allowlist only (MOCHII-ALL, MAX-LVL clamped, SHINY-ON/OFF, NOCLIP, WARP-SECTOR0, clamped money), save.cheated flag, 4 save-state slots, fast-forward world-only
- [ ] Mochiichao systems wired into UI — Mochi Link, Branch Evolution / Data Revert, Burst Form, Garden bonus capped +9%, alignment ±25 band (mochiichao-systems.ts, already on main, must be imported, not left unimported)
- [ ] Data loaders — sheet loader (64x64, front/back/side, JSON manifest), canonical roster/moves/maps, no PokeAPI URLs at play time, no emoji, no terminal frame anywhere
- [ ] Mobile — full-screen fit, portrait-first, D-pad + action buttons fully on-screen, HUD overlay, safe-area padding

## Sources for "every game" in this pass

Decomp / reference data already on main: FireRed, HeartGold, Black 2, Gen 5+,
pret Batch A (Emerald/Ruby/Crystal/Yellow/Diamond), plus specs: direction-unified,
unification-map, cheat-console-spec, garden-mode-spec, creature-mode-spec,
arena-battle-presentation-spec, placeholder-workflow-spec, chao-garden-conversion,
mochiichao-proprietary-systems, art-datasets-50, stacks-50, modding-pulls-inventory.

Official art/code/ROMs/leaked source are NOT a source for this checklist —
structure and data shapes are the reference, original Mochiichao work is the
content, placeholders fill gaps until replaced piece by piece.
