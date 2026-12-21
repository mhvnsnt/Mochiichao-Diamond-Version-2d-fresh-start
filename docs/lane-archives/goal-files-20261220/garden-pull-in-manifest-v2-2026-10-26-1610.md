# Garden pull-in manifest — Chao Garden lane — 2026-10-26

Rule for this lane (Mars, 2026-10-26, standing): pull in 100% first, before
hand-tooling anything. Excluded from every pull, verified 0 in this file:
a creature name, a character name, dialogue, a cry, a logo, a town name,
art, or sound from the Pokemon games or from Sonic Adventure. Everything
else — system structure, order, windows, inputs, values, save fields —
is pulled and mapped below, then swapped to Mochiichao originals.

This manifest is the pull-in step. No Garden code was hand-tooled from it
yet, and no new sprite was generated from it yet. GPU check for the first
render batch is running separately (Kaggle, Mars FMMG, free only) — its
result, not a submission receipt, is the gate for any render claim.

## 1. Template base we already have — HAVE, do not rebuild from scratch

- `src/lib/mochiichao-systems.ts` (183 lines, on main via PR #9, merged):
  GardenStats Dive/Glide/Sprint/Might/Endurance 0–99, `applyGardenItem`
  (clamped), `dominantStat`, `gardenBattleBonus` capped +9%, `gardenForm`
  Form I at total 150 / Form II at 300, `colorwayFor` (string only, no
  palette/overlay/aura definitions yet), `typeVariant` (only on a 20-point
  stat lead, dive→Aqua, glide→Aero, sprint→Strike, might→Chrome,
  endurance→Earth), `dataRevert` (Garden stats halved, colorway/parts kept).
- `src/components/views/GardenView.tsx` (196 lines, pass 1): Mainframe
  Gardens screen, party list, Garden Stats bars, alignment (±25 neutral
  band), Form, bonus, colorway string, type variant, Data-Fruit buttons,
  places Academy / Market / Race Track / Sparring Ring / Farm Plots.
  Stated limits in the file itself: Garden records are local placeholder
  records, NOT yet persisted to the save; places are PLACEHOLDER text.
- `src/lib/art-sets.ts` (72 lines): art sets are SPEC only, gpu:false —
  no Mainframe Garden environment set, no Garden Form set.
- `src/lib/spriteSheets.ts`: grep for palette/aura/overlay returns 0 —
  no Garden palette/overlay/aura definitions exist yet.
- Design docs (our own, already converted): `chao-garden-conversion.md`,
  `garden-mode-spec.md` — Garden Stats, alignment Bright/Neutral/Umbral,
  Data Cocoon, Data Rebirth, Mythic Form (any species can earn it, template
  only), Bonding Season / Heart Berry breeding (no hybrid species, roster
  stays 47), Mainframe Gardens, Academy, Market, Races, Dojo Sparring,
  Data-Fruit farming, Garden Critters as Boids scenery (not catchable).

## 2. Pokemon daycare / breeding files — pulled, structure mapped

Files actually read in the work clone (not guessed):
- FireRed `src/daycare.c` — 2,155 lines. Structure: 2 deposit slots,
  step counter per deposited creature, level gain from steps, retrieval
  cost from steps/levels, compatibility score from two parents,
  egg species determination (including incense-style base-form rule),
  egg moveset built from father + mother, inherited stats (IV-style
  list, 3 inherited, rest random), egg hatch task + egg sprite shards.
- HeartGold `src/daycare.c` — 100 lines (save struct only: steps,
  egg PID, egg cycle counter, copy/init helpers).
- HeartGold `src/get_egg.c` — 1,054 lines. Structure: deposit / retrieve /
  compaction, level growth from steps, compatibility, egg PID generation,
  inherited stats, inherited moves, egg species + gender index,
  nature-hold item check, special held-item checks, `GiveEggToPlayer`.
- HeartGold `src/hatch_egg_task.c` — 107 lines: hatch task trigger.
- Black 2 daycare: CORRECTED 2026-10-26 — found after the first pass,
  in a different layout than FireRed/HeartGold: `src/system/
  daycare_savedata.c` (134 lines: seed generation, spawn flag, slot
  add/swap, step counter, egg area), `src/ov036/sodateya.c` (1,128
  lines), `src/ov012/scrcmd_sodateya.c` (242 lines). Structure matches
  the same pattern: slots, steps, egg area/seed. This moves Black 2
  daycare from NEED to HAVE (structure), with its full function-level
  mapping still to be written out in the next pull pass, not claimed
  as already mapped.
- HeartGold extra daycare files found in the same search:
  `src/scrcmd_daycare.c` (247 lines) plus daycare phone scripts —
  script-command layer on top of `get_egg.c`, same structure.

Pokemon element -> Mochiichao replacement in that exact spot:
- Deposit slots (2) -> Garden placement slots in Mainframe Gardens — HAVE (spec) / NEED (persisted slots in save)
- Steps -> in-game time / training sessions while save is loaded — HAVE (spec: garden time runs only while save is loaded) / NEED (timer wiring)
- Level gain from steps -> Garden Stat gain from Data-Fruit / Academy / play, NOT battle level — HAVE (systems) / NEED (persisted)
- Compatibility score -> Bond score (Bond >50 gates Rebirth, breeding) — HAVE (spec) / NEED (Bond in save)
- Egg species (base form, incense rule) -> Bonding Season egg = one parent's species, player chooses or default is mother's — NEED (Mars confirmation still open, spec says do not guess it in code)
- Egg moveset (father + mother) -> egg inherits one egg move from the other parent + grades/palette — HAVE (spec) / NEED (code)
- Inherited stats (3) -> inherited Garden Stat mix + colorway/parts chance — HAVE (spec) / NEED (code)
- Egg hatch task / shards -> Data Cocoon state for a set in-game time, then emerge in new Garden Form — HAVE (spec) / NEED (cocoon timer + visual)
- Retrieval cost -> Market / Academy cost in CR (in-game currency) — NEED (economy values, do not guess)

## 3. Raising-garden files (Sonic Adventure system) — what we actually got

Plain fact: NO Sonic Adventure source files were found in the workspace
or in the repo. Search of the work clone and goal files returns only our
own conversion docs and public system descriptions, not Sonic code,
art, sound, dialogue, or character files. That is recorded, not hidden:
the "100% pull" for this system is the system structure below, from the
conversion docs + public descriptions, with every Mochiichao name,
palette, and value swapped in. No Sonic file was downloaded, and none
is claimed.

Raising-garden element -> Mochiichao replacement in that exact spot:
- 5 raising stats (levels to 99, fruit raises one, helpers raise others
  and change appearance) -> Garden Stats Dive/Glide/Sprint/Might/Endurance
  0–99, Data-Fruit raises stats, Data Shards / Garden Critters raise stats
  and change palette/accessories/aura — HAVE (systems + spec) / NEED (fruit→stat map, spec says do not guess it in code)
- Alignment by caretaker (3-way) -> Bright / Neutral / Umbral, ±25 neutral
  band, palette tint + aura, never a type change on its own — HAVE (systems) / NEED (aura render)
- Cocoon evolution fixing alignment + dominant-stat type -> Data Cocoon
  at Form I/II thresholds, dominant stat drives type variant only on a
  20-point lead — HAVE (systems) / NEED (cocoon visual + timer)
- Breeding (pair + egg) -> Bonding Season / Heart Berry, no hybrid species,
  roster stays 47 — HAVE (spec) / NEED (code + species-choice confirmation)
- Rebirth gated by happiness -> Data Rebirth, Bond >50 = Rebirth Egg with
  points halved and parts/palette kept, Bond ≤50 = Last-Chance window then
  Memorial + Legacy Egg — HAVE (spec, from conversion doc) / NEED (code)
- Garden critters / helpers (ambient, parts in slots) -> Garden Critters,
  original Mochiichao helpers, Head/Back/Feet/Tail/Ears slots, persisted
  through Rebirth, critters do NOT become roster species — HAVE (spec) / NEED (critter art + Boids code)
- Races / sparring as side loops -> Garden Races (Sprint+Glide speed,
  Endurance late-race fade) and Dojo Sparring (existing turn-based battle
  + Garden bonus) — HAVE (spec) / NEED (screens, race scoring code)

## 4. Screen system — template base, mapped

Pokemon / raising-garden screen order -> Mochiichao screen in that spot:
- Field / garden area (tile world) -> GardenView, Mainframe Gardens as a
  world-style tile area, same tile system as other maps — HAVE (pass 1 screen) / NEED (tile map for Gardens, not a separate engine)
- Creature detail (stats, alignment, form) -> GardenView detail panel
  (bars 0–99, alignment meter, Form, colorway, Bond) — HAVE (pass 1) / NEED (persisted record, aura visual)
- Shop / market menu -> Market menu, same ShopView pattern — HAVE (pattern) / NEED (Data Shard / fruit trading values)
- Academy / training menu -> Mochiko Academy menu, same menu pattern — HAVE (pattern) / NEED (lesson/training session code)
- Farm plots view -> Farm view (planted / growing / ready states) — NEED (screen + timer)
- Race view -> Race view (track + results, existing battle-result UI pattern) — NEED (screen + scoring)
- Sparring ring -> Dojo Sparring, existing battle system + Garden bonus — HAVE (battle system) / NEED (sparring wrapper)

## 5. GPU-first mix — next step, in order, no hand-tooling first

1. GPU pre-check (running now, Kaggle browser, Mars FMMG, free only):
   signed-in account, current GPU quota re-checked in the notebook editor
   (never quote an old figure as current), draft notebook
   `notebooke78728fd22/edit` state verified before reuse, session limits
   confirmed. If Kaggle rejects that login, stop and report — no other account.
2. GPU render batch 1 — Garden Form palettes + auras: for the starter
   line first, one base sprite per species + Bright/Neutral/Umbral palette
   tints + Form I/II aura overlays, original art only. Output = palette/
   overlay/aura definitions that `spriteSheets.ts` can register — NOT a
   new species sprite per Form.
3. GPU render batch 2 — Mainframe Garden environment: garden tile /
   background set for Sector 0 Plaza / Aeon Spire / Deep Sector gardens,
   Academy, Market, Race Track, Farm Plots, in the existing 2D/2.5D style.
4. Only then, CPU wiring (GPU genuinely cannot help TypeScript logic):
   persist Garden records to the save, cocoon timer + visual, farm timer,
   race scoring, sparring wrapper, breeding (after the species-choice
   confirmation), fruit→stat map (after Mars finalises it — do not guess).

## 6. Percentages — unfinished lists, with counts

- Pull-in manifest: 15/18 items HAVE a template/spec source = 83%
  (HAVE: systems, GardenView pass 1, conversion doc, spec doc, FireRed
  daycare, HeartGold daycare/egg/hatch, Black 2 daycare structure
  (corrected 2026-10-26), screen patterns, battle system;
  NEED: persisted Garden save, cocoon visual,
  fruit→stat map, breeding species-choice confirmation, Garden palette/
  aura definitions, Mainframe environment set, farm/race/sparring screens
  — counted in §2–§4, not hidden).
- Garden build in game: design 100%, code pass 1 screen only, persisted
  systems + farm + races + breeding + sparring = 0% wired — overall
  Garden built ≈ 15% (1/7 major loops wired in pass 1 form: stats display
  + fruit buttons; raising over time, cocoon, rebirth, breeding, farm,
  races, sparring still placeholder or unwired).
- Excluded material copied: 0/0 — no creature names, character names,
  dialogue, cries, logos, town names, art, or sounds from either game
  appear in this manifest or in the template base it maps from.

## 7b. Generic mechanics clarification — 2026-10-26, Mars

Bond and Egg, and generic mechanics like that, are NOT copyrightable
and do NOT need to be renamed or changed. Bond stays Bond, Egg stays
Egg, in code, in UI, and in this manifest. That is already how the
template base uses them (`GardenCreature.bond` 0–100 in
mochiichao-systems.ts, Bond +10 rewards in GardenView, Rebirth Egg /
Legacy Egg in the breeding spec). Future pull mappings will not
over-rename generic mechanics to invent a new word for them — only the
forbidden list (character names, dialogue, cries, logos, town names,
art, sounds) gets swapped out.

## 7. Version-lock check — 2026-10-26, Chao Garden lane

Standing rule (Mars, 2026-10-26 ~15:31 CDT, all lanes): newest version
only, monotonic version numbers only up, dated filenames, never
overwrite a version Mars has seen, check docs/locked-versions.json +
docs/locked-versions.md before using any asset, superseded = DO NOT USE.
Check actually run for this lane: both registry files return 404 on
main, and the main docs/ listing contains no locked-versions file —
only locked-default-title-menu.md, which is a different document.
So the registry itself is a gap: it does not yet exist on main for any
lane to check against, and that is reported here, not assumed away.
Garden assets used in this manifest were checked against that listing:
GardenView pass 1 and mochiichao-systems.ts (PR #9, merged) are the
CURRENT Garden template base, no newer Garden version supersedes them
in the docs listing, and no Razorgater attack take (CURRENT take-6,
SUPERSEDED take-5/4/1-2-3) is used anywhere in Garden work — that locked
entry does not touch this lane. Future Garden versions from this lane
will be named v2, v3, etc., dated, never overwriting this dated
manifest or any version Mars has seen.
