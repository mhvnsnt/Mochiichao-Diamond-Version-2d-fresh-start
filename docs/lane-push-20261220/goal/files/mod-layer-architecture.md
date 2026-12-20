# Mochiichao mod-layer architecture (confirmed 2026-10-25)

Mars confirmed: build on top of the actual files we have, like a mod. This is the
architecture that makes that literal without crossing the distribution boundary.

## Layers (top to bottom, ship order)

1. MOD LAYER — ships. Mochiichao's own original code and data: PixiJS renderer,
   sheet loader, real menus/HUD/title, canonical roster/moves/maps, Garden /
   Arena / Creature systems as they land. This is the game.
2. BASE LAYER — the actual files we already have: existing fresh-start game
   code (App, WorldEngine, BattleView, store, maps, species/moves, save system),
   Dorowani/Gabu sheets (147/148), specs and docs on main. Pass 1 patches and
   extends this base; it does not rewrite the game from scratch.
3. REFERENCE LAYER — decomp data shapes only, already on main: FireRed /
   HeartGold / Black 2, Gen 5+ (PokeAPI CSV, reference namespace only), pret
   Batch A (Emerald/Ruby/Crystal/Yellow/Diamond). Used at dev/build time for
   validation and design: stat/move/learnset/trainer/encounter shapes, sprite
   cell + palette systems, menu/battle structure. Never imported as playable
   Pokemon species, moves, or sprites.
4. PLACEHOLDER LAYER — local only, never committed, never in a PR, never
   deployed. Gitignored working files that fill gaps (a creature with no sheet
   yet, a menu with no final art yet) so flow, timing, and layout can be
   tested. Every placeholder is marked, listed in a manifest, and replaced
   per-creature / per-system by original work before release. A releasable
   build has placeholder count 0.

## What "like a mod" does NOT mean here

- It does not mean distributing a base game, ROM, official art, music, code,
  or leaked source, in a public repo or a private one. A mod that requires a
  base game you own is a different thing from shipping that base game's files.
- It does not mean editing official art/code until it "counts" as proprietary.
  Replacement is the clean step: original art/data made from our own
  manifests, saved under a clean name, placeholder file and all references
  removed.
- It does not mean a private repo flips the rule. The fresh-start repo is a
  fork and GitHub cannot make it private; a private duplicate would hold only
  our own code, no official files. Mars agreed to this local/mod-layer path
  (2026-10-25) instead of creating a private duplicate.

## Conversion checklist (per system / per creature)

- [ ] Reference shape identified (which decomp JSON / spec, what it teaches)
- [ ] Mochiichao original designed (roster ID, manifest, elements from the
      12 True Elements unless a decision is open)
- [ ] Placeholder in (local only, marked, purpose tested)
- [ ] Original in (clean file, no official content)
- [ ] Placeholder removed (file + all references)
- [ ] Verified in game (world / battle / menu as applicable)
- [ ] Release-build check (placeholders disabled, build passes)

## Open decisions that still block full-roster work (not guessed in code)

- Starter evolution naming set (roster vs original vs reforged)
- Pebblefist HP (45 is an unconfirmed guess)
- Beast / Flora / Neon element calls
- Gen 5+ type mapping (e.g. fairy) into the 12 True Elements

Mod-layer work that does not need those decisions: PixiJS renderer, full-screen
mobile fit, real menus, Dorowani/Gabu (147/148) sheets, Arena presentation
basics, data validation against reference shapes.
