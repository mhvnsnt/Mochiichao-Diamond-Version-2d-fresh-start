# Capture Capsules + Stats Resolutions + Nurse Faye + Variant System
## CAPSULE-STATS-FILL-2026-10-26

Status: STAGED ONLY, SHOW-FIRST. No commit, no PR, no repo edits.
No file in the repo was changed by this fill. In particular,
`src/lib/global_roster.json` and `src/lib/species.ts` were NOT edited
here. The typo fixes in section 4 are written out exactly for the
PR branch to apply, under Coordinator B gating.

What this fill completes, counted:
- Capture Capsule prices and rates: 5/5 variants priced = 100%
- Stats resolutions in this task: 4/4 = 100%
  (Pebblefist HP, Sproutle line, Flora/Beast mapping, roster typos)
- Variant system spec: 1 system spec written, in-game name PROPOSED
  only, 0/1 names locked by Mars = 0% locked (that is correct, Mars
  has not picked yet)
- Nurse Faye spec: name locked by Mars (FAYE), team proposed only,
  dialogue drafted only, 0% wired into the repo by this file
- Variant palettes owed after this spec: 0/141 authored = 0%
  (3 variants x 47 creatures, see section 5)

Sources verified from files, not from memory:
- FireRed item prices:
  `pokefirered-leafgreen/src/data/items.json`
- FireRed ball multipliers:
  `pokefirered-leafgreen/src/battle_script_commands.c`,
  `sBallCatchBonuses` and the Net/Dive/Nest/Repeat/Timer switch
- FireRed type chart:
  `pokefirered-leafgreen/src/battle_main.c`, `gTypeEffectiveness`
- FireRed shiny system:
  `pokefirered-leafgreen/include/constants/pokemon.h`
  (`SHINY_ODDS 8`, comment: actual probability SHINY_ODDS/65536),
  `pokefirered-leafgreen/include/pokemon.h` (`GET_SHINY_VALUE`),
  `pokefirered-leafgreen/src/pokemon.c`
  (`GetMonSpritePalFromSpeciesAndPersonality`,
  `gMonShinyPaletteTable` alternate palette)
- FireRed species:
  `pokefirered-leafgreen/src/data/pokemon/species_info.h` and
  staged `src/lib/generated/decomp_firered_species.json`
- HeartGold species:
  staged `src/lib/generated/decomp_heartgold_species.json`
- Black 2 species:
  staged `src/lib/generated/decomp_black2_species.json`
- Mochiichao economy and shop rules in code:
  `src/lib/` shop/bag/save staged file
  `pokemon-parity-fill/teams-items/items-shop-capture-save.json`,
  `src/store/gameStore.ts`, `src/components/views/ShopView.tsx`
  (via that staged file: sell price = floor(buy / 2))
- Mochiichao capture canon:
  `human-characters/AEON-CAPTURE-CAPSULE-INTRO.md`
- Mochiichao heal shape in code:
  `src/world/FullWorldMaps.ts` (`healer_1`, `shop_1`,
  Silicon Town MochiiPlex), `src/world/WorldEngine.tsx`
  (`isHeal` path calls `healParty()`),
  `src/store/gameStore.ts` (`healParty`: full HP + status clear,
  writes both hp and currentHp),
  `human-characters/gap-fill/heal-system.json`
  (FireRed `heal_locations.json` shape: id, map, x, y,
  respawn_map, respawn_npc)
- Mochiichao roster (read, not edited):
  `src/lib/global_roster.json`
- Mochiichao playable species subset (read, not edited):
  `src/lib/species.ts`

Dialogue punctuation rule, applied to every spoken line below:
no em dashes in spoken dialogue. Pauses use ... only.
Aeon's ***SCIENCE*** rendering rule is unchanged and is NOT
reused for any other character.

---

## 1. Capture Capsules: price table, derivation, first obtainable point

### 1a. What a Capture Capsule is (canon, unchanged)

- Small glowing teal capsule.
- Inside = colorful swirls. NOT a creature. The swirls are the
  capture medium, not a Mochiichao sitting inside.
- More expensive than a Luigi Cube, and higher catch rate than
  a Luigi Cube (unconditional tiers always; conditional tiers
  when their condition is met, see the table notes).
- Variant names are "[descriptor] Capsule" only. No Pokemon
  ball names are used in game. "Great", "Ultra", "Net", "Dive",
  "Repeat" appear below ONLY as the verified Pokemon analogue
  for the derivation, never as Mochiichao item names.

### 1b. Derivation, shown in full (no invented scale factor)

Known Mochiichao economy (already in code/canon):
- Luigi Cube: 250 CR, default capture device, starter gift 5
- Mend Patch: 150 CR
- Revive Core: 500 CR
- Data Card: 300 CR

Verified Pokemon prices (FireRed `items.json`):
- Poke Ball: 200
- Great Ball: 600
- Ultra Ball: 1200
- Net / Dive / Nest / Repeat / Timer / Luxury Ball: 1000 each
- Premier Ball: 200 (not used: it would duplicate the Luigi
  Cube price, see below)
- Master Ball / Safari Ball: 0 (not shop items, not used)

Anchor: the Luigi Cube occupies the Poke Ball slot. It is the
default device, and the lab gift is 5 of them, exactly the
FireRed Oak lab beat shape (Pokedex gift, then 5 Poke Balls).
So:

- Scale factor = Luigi Cube price / Poke Ball price
  = 250 / 200 = 1.25
- Every capsule price below = verified Pokemon price x 1.25.
  No price below was picked by feel, and no price is a
  placeholder.

Verified Pokemon multipliers (FireRed `battle_script_commands.c`):
- `sBallCatchBonuses`: Ultra 20, Great 15, Poke 10.
  The catch formula multiplies by ballMultiplier / 10, so
  Poke = x1.0, Great = x1.5, Ultra = x2.0.
- Net switch: 30 if target is Water or Bug type, else 10,
  so x3.0 on condition, x1.0 otherwise.
- Dive switch: 35 underwater, else 10, so x3.5 / x1.0.
- Nest switch: (40 - level), floored at 10, so at level 5
  x3.5, at level 30 x1.0, at level 39 and up x1.0.
- Repeat switch: 30 if the species flag "caught" is set,
  else 10, so x3.0 / x1.0.
- Timer switch: (turn counter + 10), capped at 40, so
  x1.0 up to x4.0 by turn. Timer is NOT carried over as a
  capsule below, because the Mochiichao battle turn-counter
  shape for this bonus is not pinned in this fill; carrying
  only the five bonuses whose conditions already exist in
  Mochiichao code keeps this table at 5/5 implementable.

Luigi Cube baseline for comparison: x1.0, the Poke Ball slot.
That baseline is the derivation anchor, not a quoted canon
line. The staged shop file already records that no capsule
multiplier existed in code before this fill; this table is
the fill that replaces that placeholder.

### 1c. Priced table (all prices in CR, sell = floor(buy / 2))

| Variant | Buy | Sell | Catch multiplier | Pokemon analogue and derivation |
|---|---|---|---|---|
| Gleam Capsule | 750 | 375 | x1.5 always | Great Ball 600 x 1.25 = 750; 15/10 = x1.5 |
| Prime Capsule | 1500 | 750 | x2.0 always | Ultra Ball 1200 x 1.25 = 1500; 20/10 = x2.0 |
| Mesh Capsule | 1250 | 625 | x3.0 vs Aqua or Bug targets, else x1.0 | Net Ball 1000 x 1.25 = 1250; 30/10 on Water/Bug, 10/10 otherwise. Aqua and Bug are roster elements, so the condition maps directly. |
| Echo Capsule | 1250 | 625 | x3.0 if the species is already marked caught in the Dex, else x1.0 | Repeat Ball 1000 x 1.25 = 1250; 30/10 on caught flag, 10/10 otherwise. Dex caught marking already exists in `gameStore.updateDex` / `addMochii`. |
| Sprout Capsule | 1250 | 625 | (40 - target level) / 10, floored at x1.0 | Nest Ball 1000 x 1.25 = 1250. Examples: level 5 target x3.5, level 10 target x3.0, level 20 target x2.0, level 30 and up x1.0. |

Reading the table honestly:
- Gleam and Prime ALWAYS beat a Luigi Cube, on rate as well
  as on price. They are the straightforward upgrades.
- Mesh, Echo, and Sprout beat a Luigi Cube ONLY when their
  condition is met. When it is not met they tie a Luigi Cube
  at x1.0 while costing 1250 CR, five times a Luigi Cube.
  That is Pokemon-faithful (a Net Ball off-condition is also
  just a Poke Ball), and the shop description for each
  conditional capsule must say its condition plainly, so
  the player is never tricked into paying 1250 CR for x1.0.
- No capsule at 250 CR is listed. A Poke Ball tier capsule
  would duplicate the Luigi Cube exactly (200 x 1.25 = 250)
  and break the canon rule that capsules cost more than
  Luigi Cubes. The capsule line therefore starts at 750 CR.
- No Master Ball analogue is listed. A guaranteed catch is
  not filled here; if Mars wants one later it is a new
  decision, not a price in this table.

Suggested shop descriptions (show-first, for ShopView):
- Gleam Capsule: "A teal capsule with bright swirls. Catches better than a Luigi Cube, every time."
- Prime Capsule: "A teal capsule with deep, fast swirls. The strongest plain capsule. Catches far better than a Luigi Cube."
- Mesh Capsule: "A teal capsule with woven swirls. Far stronger against Aqua and Bug creatures, otherwise just a Luigi Cube."
- Echo Capsule: "A teal capsule with echoing swirls. Far stronger against a species you have already caught, otherwise just a Luigi Cube."
- Sprout Capsule: "A teal capsule with young swirls. Far stronger against low level creatures, weaker as the target level rises."

### 1d. First obtainable point, and Aeon does NOT give them

- First obtainable: the FIRST STORE the player reaches, in
  code the Silicon Town MochiiPlex shop (`shop_1`, Clerk),
  the same building as the first `healer_1` nurse.
  NOT the lab, NOT The Ringcade. Ring Capture stays a
  separate system gated at The Ringcade.
- NPC intro beat at that first store (show-first draft,
  following the Aeon doc: a couple of people talk about
  capsules before the shop list, not a silent listing):
  - Town NPC 1: "Have you seen the new capsules... little teal ones, with all those swirls inside."
  - Town NPC 2: "They catch better than a Luigi Cube... but they cost a lot more, so I still carry cubes too."
  - Clerk: "Hey, we got capture capsules here... Gleam Capsules start at 750 CR, and the Prime Capsule is 1500 CR. Take a look, and pick what you can afford."
- Aeon does NOT give capsules. At the lab Dex-gift beat he
  gives Luigi Cubes ONLY, explains capsules verbally, and
  withholds them for cost and science reasons. His line is
  unchanged:
  - Aeon: "I would give you some capture capsules, but they're expensive... they take a lot of ***SCIENCE*** to make."
  - In game, ***SCIENCE*** renders all caps, bold + italic,
    with the sine-wave squiggle, per the Aeon-only rule.
- Affordability flag for Coordinator B / Mars (not a change
  made here): the current default wallet in `gameStore.ts`
  is 1000 CR. That means a fresh player who has spent nothing
  CAN afford one Gleam Capsule (750 CR) at the first store,
  and cannot afford a Prime Capsule (1500 CR). The Aeon doc
  expected the player "usually will NOT have enough money
  yet" at the first store. If Mars wants that expectation to
  hold strictly, either the starting wallet, early earnings,
  or the Gleam price must change by a Mars decision. This
  fill does NOT change the wallet or the price to force it,
  because the price is locked to the 1.25 derivation above.
  The flag is: Gleam affordable on a fresh wallet = yes,
  Prime affordable on a fresh wallet = no, 1/2 tiers
  affordable at first store on an unspent wallet = 50%.

---

## 2. Stats resolutions

### 2a. Pebblefist HP: resolved to 40

Roster entry 035 Pebblefist, as read (NOT edited):
- Elements: Core, Chrome
- Stats as written: hp "4-5" (not a number, breaks JSON),
  atk 80, def 100, spa 30, spd 30, spe 20
- Evolves to 036 Cragarm at level 25

Resolution: HP = 40.

Reasoning, from the Pokemon analogue, not from the typo:
- FireRed Geodude (`species_info.h`, also staged
  `decomp_firered_species.json`): 40 HP, 80 atk, 100 def,
  20 spe, 30 spa, 30 spd. Base stat total 300.
- Black 2 Geodude (`decomp_black2_species.json`): identical
  40 / 80 / 100 / 20 / 30 / 30.
- Pebblefist matches Geodude EXACTLY on all five non-HP
  stats: atk 80, def 100, spa 30, spd 30, spe 20.
- With HP 40, Pebblefist total = 300, exactly Geodude.
  With HP 45, total = 305, breaking the exact five-stat
  match for no reason. "4-5" reads as a corrupted "40"
  (the 0 lost and a hyphen introduced), not as a range:
  no other roster entry uses a range for a base stat, and
  base stats are single numbers everywhere else in the file.
- Line shape check: 036 Cragarm 65 / 105 / 130 / 45 / 45 / 30
  (total 420) and 037 Terrapod 85 / 135 / 160 / 55 / 55 / 40
  (total 530) follow the same rock-fist growth shape as
  Graveler (55 / 95 / 115 / 35 / 45 / 45, total 390) and
  Golem (80 / 110 / 130 / 45 / 55 / 65, total 485), scaled
  up for Mochiichao, so a 40 HP first stage is consistent
  with the line, not an outlier.

Resolved Pebblefist table (for the PR branch):
- 035 Pebblefist: hp 40, atk 80, def 100, spa 30, spd 30,
  spe 20, total 300, Core + Chrome, evolves to 036 at 25.

### 2b. Sproutle stats conflict: the roster table wins

Conflict, shown side by side (both read, neither edited):

species.ts 038 Sproutle (playable subset):
- Types: GRASS only
- 50 HP, 60 atk, 50 def, 40 spa, 40 spd, 30 spe, total 270
- Catch rate 200, growth Medium Fast
- Evolves to 039 at level 18, and species.ts 039 is named
  "Dreadtoise" (see the name drift in section 4)

global_roster.json 038 Sproutle:
- Elements: Flora, Chrome
- 55 HP, 68 atk, 64 def, 45 spa, 55 spd, 31 spe, total 318
- Evolves to 039 Shellguard at level 18

Full roster line vs the Pokemon analogue line:

| Stage | Roster | Turtwig line (HeartGold staged extraction, Black 2 agrees) |
|---|---|---|
| First | 038 Sproutle 55 / 68 / 64 / 45 / 55 / 31, total 318 | Turtwig 55 / 68 / 64 / 45 / 55 / 31, total 318 |
| Middle | 039 Shellguard 75 / 89 / 85 / 55 / 65 / 36, total 405 | Grotle 75 / 89 / 85 / 55 / 65 / 36, total 405 |
| Final | 040 Dreadtoise 95 / 109 / 105 / 75 / 85 / 56, total 525 | Torterra 95 / 109 / 105 / 75 / 85 / 56, total 525 |

Recommendation: the ROSTER table wins, for all three stages.

Why:
- The roster matches the analogue EXACTLY on all six stats
  at all three stages, 18/18 numbers = 100%. That is not a
  coincidence pattern; it is the same table carried over.
- species.ts matches the analogue on 0/6 Sproutle numbers
  in the same comparison (50 vs 55, 60 vs 68, 50 vs 64,
  40 vs 45, 40 vs 55, 30 vs 31), and it collapses a
  three-stage line into two stages: it has no Shellguard
  middle stage at all, and it puts the final-stage name
  Dreadtoise on slot 039, which the roster reserves for
  the middle stage.
- species.ts also drops the Chrome second element
  (GRASS only at 038, GRASS + STEEL only at its 039),
  while the roster gives Flora + Chrome at all three
  stages. Under section 2c, Flora = Grass and Chrome =
  Steel, so the roster typing and the species.ts final
  typing agree on the final stage; the roster is simply
  the fuller, consistent version.
- species.ts catch rate 200 and growth Medium Fast are
  the playable-subset starter tuning (the same 200 / Fast
  pattern appears on its other starters). Those two fields
  are NOT decided by this table comparison and are left
  for the PR branch to carry or reconcile separately;
  this resolution covers base stats, typing, and the
  three-stage evolution chain only.

What the PR branch must do (not done here):
- species.ts 038 becomes 55 / 68 / 64 / 45 / 55 / 31,
  Flora + Chrome (GRASS + STEEL in code types).
- A species.ts 039 Shellguard entry is added at
  75 / 89 / 85 / 55 / 65 / 36, evolving to 040 at 32.
- species.ts 039 Dreadtoise becomes 040 Dreadtoise at
  95 / 109 / 105 / 75 / 85 / 56.
- The roster 038 -> 039 at 18 and 039 -> 040 at 32
  evolution levels are kept (they match the analogue
  growth pattern and are already in the roster).

Reconciled Sproutle line, final (roster numbers):
- 038 Sproutle: 55 / 68 / 64 / 45 / 55 / 31, total 318,
  Flora + Chrome, evolves to 039 at 18
- 039 Shellguard: 75 / 89 / 85 / 55 / 65 / 36, total 405,
  Flora + Chrome, evolves to 040 at 32
- 040 Dreadtoise: 95 / 109 / 105 / 75 / 85 / 56, total 525,
  Flora + Chrome

### 2c. Flora / Beast mappings: starting point and battle-calc final

Starting point rule (Mars, standing): Mochiichao elements
are matched to Pokemon types like Pokemon first, and the
remaining gaps are filled from Pokemon code as a starting
point. The same rule already gives Silk = Bug, Wind =
Flying, Neon = Electric (Mars correction 2026-10-26).
Beast and Flora follow the same rule.

Starting-point equivalents:
- Flora = Grass-equivalent
- Beast = Normal-equivalent
- (System context, same rule: Silk = Bug, Wind = Flying,
  Neon = Electric. Electric is NOT silently assigned to
  Core or to any other element.)

Battle-calc final for this fill: until a native Mochiichao
type chart is authored and locked by Mars, damage is
calculated with the Pokemon chart, through those
equivalents. That means, in code terms, a Flora creature
resolves to GRASS and a Beast creature resolves to NORMAL
for the chart lookup. This is a calculation mapping, not a
claim that "Beast IS Normal" in Mochiichao canon. Final
True Element names and any native chart that differs from
Pokemon stay open where no exact slot exists; no
Mochiichao-only multiplier is invented here.

Chart logic shown, from FireRed `gTypeEffectiveness`
(unlisted pairs default to x1.0; the table lists only the
exceptions, in fixed-point 20 = x2.0, 10 = x1.0, 05 = x0.5,
00 = x0.0):

FLORA, as Grass, attacking:
- x2.0 vs Water, Ground, Rock
- x0.5 vs Fire, Grass, Poison, Flying, Bug, Dragon, Steel
- x1.0 vs everything else

FLORA, as Grass, defending (incoming attack vs a Flora
creature):
- x2.0 from Fire, Ice, Poison, Flying, Bug
- x0.5 from Water, Electric, Grass, Ground
- x1.0 from everything else

Worked example: a Flora creature hit by a Fire move takes
x2.0; a Flora move used against a Water creature deals
x2.0; a Flora move used against a Steel creature deals
x0.5.

BEAST, as Normal, attacking:
- x0.5 vs Rock, Steel
- x0.0 vs Ghost
- x1.0 vs everything else

BEAST, as Normal, defending:
- x2.0 from Fighting
- x0.0 from Ghost
- x1.0 from everything else

Worked example: a Beast creature hit by a Fighting move
takes x2.0; a Beast move used against a Ghost creature
deals x0.0; a Beast move used against a Rock creature
deals x0.5.

Dual-element reading (already visible in the roster):
- Kittember is Beast + Flame. Under this mapping its chart
  lookup is Normal + Fire. species.ts currently lists
  Kittember as FIRE only, which is consistent with the
  Beast half resolving to the neutral Normal half and the
  Flame half carrying the visible typing, but the PR branch
  should record both elements rather than dropping Beast.
- Sproutle is Flora + Chrome. Its chart lookup is
  Grass + Steel, which matches species.ts final-stage
  typing (GRASS + STEEL) once the stage drift is fixed.

What is NOT resolved here: Aqua, Chrome, Core, Earth,
Mythic, Strike, Umbral, and the other roster elements do
not get new mappings invented in this fill. Chrome = Steel
is already visible in species.ts final typing and is used
above only where the roster and code already agree. A full
element-to-type table for every roster element is owed
work for a later fill, not guessed here.

---

## 3. Roster JSON typos: exact fixes for the PR branch

These are data-corruption fixes, NOT canon changes. No stat,
name, or element changes in this section beyond restoring
the value the file itself intends.

### Fix 1: line 14, entry 002 Tiidebiite

As read (broken JSON, the file does not parse):
- `"base_stats": { "hp": 59, "atk: 63, "def": 80, ...`

Exact fix: add the missing closing quote after `atk`:
- `"base_stats": { "hp": 59, "atk": 63, "def": 80, "spa": 65, "spd": 80, "spe": 58 }`
- Nothing else on that line changes. The values 59 / 63 /
  80 / 65 / 80 / 58 are kept as written.

### Fix 2: line 266, entry 035 Pebblefist

As read (broken JSON, the file does not parse):
- `"base_stats": { "hp": 4-5, "atk": 80, ...`

Exact fix: replace `4-5` with the resolved number `40`:
- `"base_stats": { "hp": 40, "atk": 80, "def": 100, "spa": 30, "spd": 30, "spe": 20 }`
- This is the section 2a resolution (Geodude analogue,
  five matching stats, total 300), applied as the typo
  repair. Nothing else on that line changes.

After both fixes the file should parse as JSON again. The
PR branch must verify that with a parse check before
merging; this fill did not edit the file, so that check
is still owed on the branch.

---

## 4. Species-ID / name drift: shown, not silently fixed

This drift is shown here with the actual conflicting values,
per the Mars show-me rule, so the PR branch and Mars can see
it rather than reading it as a vague blocker.

| Slot | species.ts (playable subset) | global_roster.json (47-creature canon) | Recommendation |
|---|---|---|---|
| 003 | "Aquari-OS", 79 / 83 / 100 / 85 / 105 / 78, WATER + PSYCHIC | "AquariiOS", 79 / 83 / 100 / 85 / 105 / 78, Aqua + Mythic | Roster name wins: "AquariiOS". Stats already agree 6/6, so only the name spelling changes. The hyphenated form is kept here as the species.ts variant for Mars to reject or keep; it is NOT locked. |
| 005 | "Chromedile", 65 / 80 / 80 / 59 / 63 / 58, STEEL + DARK | "Chromejaww", 65 / 80 / 80 / 59 / 63 / 58, Chrome + Strike | Roster name wins: "Chromejaww". Stats already agree 6/6, so only the name spelling changes. |
| 039 | "Dreadtoise", 90 / 90 / 110 / 60 / 80 / 40, GRASS + STEEL | "Shellguard", 75 / 89 / 85 / 55 / 65 / 36, Flora + Chrome | Roster wins AND the slot meaning changes: 039 is the middle stage Shellguard, not the final stage. species.ts 039 Dreadtoise moves to 040 (see section 2b). |
| 040 | (no entry in the species.ts subset read) | "Dreadtoise", 95 / 109 / 105 / 75 / 85 / 56, Flora + Chrome | Add as 040 in species.ts at the roster numbers. |

Why roster names win for 003 and 005: the roster is the
47-creature master list, and in both cases the stats agree
exactly, so the roster spelling is the only difference and
there is no stat evidence for the species.ts spelling.
If Mars prefers "Aquari-OS" with the hyphen, that is a
one-line Mars override; this fill recommends, it does not
lock.

---

## 5. Variant system (the in-game replacement for "shiny")

Production conversations may still say "shiny". In game,
the word "shiny" must NEVER appear: not in UI text, not in
a Dex entry, not in dialogue, not in a variant name.

### 5a. Pokemon system used, cited, not copied as art

FireRed system shape, from files:
- Determination: `GET_SHINY_VALUE(otId, personality)` =
  high half of OT ID XOR low half of OT ID XOR high half
  of personality XOR low half of personality.
  (`include/pokemon.h`)
- Threshold: `SHINY_ODDS 8`, actual probability 8/65536
  = 1/8192. (`include/constants/pokemon.h`)
- If the value is under the threshold, the sprite palette
  comes from the alternate palette table
  (`gMonShinyPaletteTable`), otherwise from the normal
  table (`gMonPaletteTable`).
  (`src/pokemon.c`,
  `GetMonSpritePalFromSpeciesAndPersonality`)
- The value is fixed at generation: the same creature keeps
  its variant through evolution (the personality value is
  carried, and the evolution scene re-derives the palette
  from the same OT ID and personality), through the PC,
  and through trade. It is not rerolled by healing, saving,
  or reloading after the encounter.
- Discovery: the variant is visible on encounter and on
  send-out (alternate palette + sparkle in the Pokemon
  games). HeartGold carries the same flag on the creature
  (`mon->shiny`, battle controller `isShiny` messages), so
  the flag travels with the creature into battle, party,
  and photo/party displays, not just the wild encounter.

Mochiichao carries over the SHAPE (generation roll,
threshold, fixed value, alternate palette, sparkle
discovery, flag on the creature), with Mochiichao names,
palettes, and counts. No Pokemon palette, sprite, or art
is used. Every alternate palette must be authored as
Mochiichao original art.

### 5b. In-game name proposal (SHOW-FIRST, Mars has NOT picked)

Primary proposal: LUSTRE.

- A variant creature is called a "Lustre" creature in game:
  "a Lustre Mochii", "Lustre Pixilite".
- Dex and party display: species name, then variant name,
  for example "Pixilite, Solar Lustre".
- The word "shiny" does not appear anywhere in that display.

Alternative proposal, also show-first, for Mars to choose
between: GLIMMER ("a Glimmer Mochii", "Pixilite, Dawn
Glimmer"). Same structure, same counts, same rates as
below. Only the word changes. Neither proposal is locked.
If Mars picks neither, the structure below still stands
and only the word needs replacing.

### 5c. More than one variant per creature: 3 per creature

Every creature has 3 variants, not 1. That is the Mars
requirement, and it is why the sprite scope is 141
alternate palettes (3 x 47), not 47.

Primary (Lustre) variant names:
1. Solar Lustre: warm gold-shift palette. Same shape,
   same markings, colors shifted warm and bright.
2. Lunar Lustre: cool silver-blue-white shift palette.
   Same shape, same markings, colors shifted cool and pale.
3. Prism Lustre: vivid saturated shift palette. Same shape,
   same markings, colors pushed to high-saturation prism
   tones (still the same creature, not a recolor into a
   different species).

Alternative (Glimmer) variant names, same 3 slots:
1. Dawn Glimmer, 2. Dusk Glimmer, 3. Prism Glimmer.

Palette rule for all variants: palette swap ONLY. No shape
change, no new markings, no size change, no new species
form. A variant is recognizable as the same creature at a
glance, with a different palette. That is exactly the
Pokemon alternate-palette shape, expanded from 1 palette
per species to 3.

### 5d. Rates, roll, and discovery rules

- Any-variant rate: 1/8192 per generated creature, the
  Pokemon 8/65536 threshold carried over exactly.
- Per-variant rate: 1/24576 each (1/8192 divided equally
  among the 3 variants). Roll order: first roll variant
  or not (1/8192); if yes, roll which of the 3 equally.
- Roll timing: at creature generation (wild encounter,
  gift, egg, or equivalent generation point). The roll
  value is stored on the creature record, alongside the
  species, like the Pokemon OT ID / personality pair.
- Persistence: a variant keeps its variant through
  evolution, PC storage, and trade. Evolving a Solar
  Lustre Sproutle gives a Solar Lustre Shellguard, then
  a Solar Lustre Dreadtoise.
- No reroll: healing, saving, reloading, or changing the
  nickname does not reroll the variant. A creature that
  generated as standard stays standard.
- Discovery display, all required together (a palette
  alone, with no marker, is not enough for the player to
  tell at a glance):
  - Alternate palette in battle, party, Dex, and overworld
    follower / display where the creature is shown.
  - Sparkle burst on wild encounter and on send-out into
    battle, plus a short sparkle sound cue.
  - A small sparkle mark on the party slot and on the Dex
    entry.
  - Dex tracking per variant: each of the 3 variants has
    its own seen/caught mark per species, so a player can
    see "Solar Lustre caught, Lunar and Prism not yet"
    for one species. Standard (non-variant) caught is
    tracked separately and does not count as a variant.
- Starter and gift creatures: the Pokemon code has a
  no-variant generation path (`OT_ID_RANDOM_NO_SHINY`)
  used for some fixed gifts. Whether Mochiichao starters
  and Aeon gifts can roll a variant is NOT decided here;
  it is flagged for Mars, because a variant starter would
  change the opening experience. Default until Mars says
  otherwise: wild encounters roll, fixed story gifts do
  not roll unless Mars enables them. That default is
  stated so the PR branch does not silently enable
  variant starters.

### 5e. What is owed after this spec

- 141 alternate palettes authored (3 per creature x 47),
  0/141 = 0% done by this fill.
- Variant roll + stored flag + Dex per-variant marks wired
  into generation, battle send-out sparkle, party, and Dex.
  Spec only here, 0% wired by this file.
- In-game name locked by Mars (Lustre vs Glimmer vs a Mars
  word), 0/1 locked = 0%.

---

## 6. Nurse Faye

### 6a. Locked facts

- Name: FAYE, F-A-Y. Locked by Mars 2026-10-26 ~14:05 CDT.
  Not Jen, not Ada, not Joy. "Joy" is never used for her.
- Role: nurse at MochiiPlex heal points.
- Locations, like Pokemon: the SAME nurse at every
  location, until Mars says otherwise. Every MochiiPlex
  heal point is Faye. There is not a different nurse per
  town in this spec. Mom at the Sector 0 home stays a
  separate home heal (she is family, not a MochiiPlex
  nurse), and does not become Faye.
- In code today the heal NPC is the unnamed role
  `healer_1`, sprite "👩‍⚕️", name "Center Nurse", in
  `MOCHIIPLEX_1` (Silicon Town MochiiPlex). The PR branch
  renames that NPC to Faye and repeats her at every later
  MochiiPlex; this file does not edit the code.
- She CAN have a team. The team below is a fixed default
  proposal, show-first, not a locked canon team.

### 6b. Heal-system wiring shape (Pokemon Center structure, Mochiichao names)

From FireRed `heal_locations.json` shape (20 locations,
fields id, map, x, y, respawn_map, respawn_npc) and the
Mochiichao code already in place:

1. Player talks to Faye at a MochiiPlex.
2. Faye offers the heal in dialogue (section 6d).
3. On confirm, `healParty()` runs: full HP to every party
   creature (both hp and currentHp, per the v5.1 fix) and
   status cleared. This already exists in `gameStore.ts`
   and is triggered by the `isHeal` path in
   `WorldEngine.tsx`. No new heal action is invented here.
4. That MochiiPlex is saved as the player's heal point /
   respawn point (the `healPoint` field shape from
   `gap-fill/heal-system.json`). The staged save file
   already flags this field as NEED TO MAKE in code; this
   fill does not add it, it names the wiring slot.
5. On blackout (party wiped), the player respawns at the
   last Faye heal point. The blackout PENALTY (money loss
   or any other cost) is NOT filled here: the staged heal
   file explicitly leaves it awaiting Mars, and inventing
   a penalty would contradict that. Respawn location = yes
   (last Faye point). Respawn penalty = owed decision,
   0/1 decided = 0%.

No team lock: healing is NEVER locked behind beating
Faye, talking to her team, or any battle. The heal is
free and immediate on talking to her, exactly as the
current `isHeal` path works. Her team (section 6c) is
separate from the heal service.

### 6c. Faye's team: fixed default proposal (show-first)

Healer-appropriate, modest, early-game fair. Not a dojo
boss team, not a late-game team. Three creatures, all
chosen for a healer's character: gentle, restorative,
comforting, not aggressive. Levels are the fixed default
for the first MochiiPlex appearance; whether later
MochiiPlex appearances scale her team is NOT invented
here and is flagged for the PR branch.

| Slot | Creature | Roster stats (for reference) | Proposed level | Why a healer carries it |
|---|---|---|---|---|
| 1 | Pixilite (041, Flora) | 40 / 30 / 30 / 60 / 60 / 70, total 290 | 20 | Light pixie, high special and speed, gentle and bright. Faye's signature partner: the small light that greets patients. |
| 2 | Mochii (001, Aqua) | 45 / 49 / 49 / 65 / 65 / 45, total 318 | 20 | Soothing water slime, balanced and calm. The steady, comforting partner at the desk. |
| 3 | Pupbble (013, Beast + Earth) | 45 / 60 / 50 / 30 / 40 / 50, total 275 | 18 | Small comforting puppy creature. The one patients pet while they wait. Lowest level on the team on purpose: it is a companion first, a fighter second. |

Team rules in this proposal:
- Fixed order: Pixilite, Mochii, Pupbble. No random draw.
- Battle is OPTIONAL and only if the player challenges
  her (a separate interaction from healing). Talking to
  her for a heal never starts this battle.
- If she is challenged and beaten, she still heals the
  player afterwards. Losing does not close the clinic.
- Her team is never used as a gate for story progress,
  a Fragment, or a shop unlock.

### 6d. Faye's heal dialogue (original, warm and efficient)

Voice: warm, efficient, never Joy, never Pokemon dialogue
verbatim. Short lines, no wasted words, no em dashes.
Pauses use ... only. She does not lecture, she does not
ramble, she gets the team patched up and sends the player
on their way.

Greeting (first talk at any MochiiPlex):
- "Welcome in... let me take a look at your team."
- "Just a moment... I will have them patched up and rested."

Heal complete:
- "There you go... all healed, all rested."
- "Take care out there... and come back any time you need me."

Already fully healed (no damage, no status):
- "Your team is already in perfect shape... no patching needed today."
- "Come back if they take a hit... I will be right here."

After a blackout respawn at her MochiiPlex (location line
only, no penalty is stated because no penalty is decided):
- "Easy now... you are back at the MochiiPlex, and your team is safe."
- "Rest a moment... then head back out when you are ready."

Optional challenge line (only if the player asks about her
team, never on a heal talk):
- "My team looks after this place with me... if you want a friendly bout, just say so."
- After that bout, win or lose: "Good bout... and your team is healed either way. That part never changes."

What Faye never says: no Pokemon Center stock lines, no
"we hope to see you again" copy, no Joy mannerisms, no
reference to being a different person in each town. She
is the same Faye every time, and her lines stay the same
shape at every MochiiPlex, with only the town name
changing if a line ever needs one.

### 6e. What the PR branch must wire (not done here)

- Rename `healer_1` "Center Nurse" to "Faye" in
  `MOCHIIPLEX_1`, and place Faye at every later MochiiPlex
  heal point with the same name, dialogue, and heal action.
- Add the saved `healPoint` field so respawn uses the last
  Faye point.
- Add Faye's optional-challenge team (section 6c) as a
  separate interaction from the heal interaction, with
  the heal never gated behind it.
- Blackout penalty: still owed, Mars decision, 0/1.

---

## 7. Handoff checklist for Coordinator B

Staged file only. Nothing in this file is committed, pushed,
or merged by this worker.

- [ ] Apply roster Fix 1 (line 14, `atk` quote) and Fix 2
  (line 266, Pebblefist HP 40), then parse-check
  `global_roster.json`.
- [ ] Apply species.ts Sproutle line: 038 at roster numbers,
  add 039 Shellguard, move Dreadtoise to 040 at roster
  numbers (section 2b).
- [ ] Apply species.ts name fixes: 003 "AquariiOS",
  005 "Chromejaww" (section 4).
- [ ] Add shop rows: Gleam 750, Prime 1500, Mesh 1250,
  Echo 1250, Sprout 1250, with sell = floor(buy / 2) and
  the multipliers in section 1c, gated behind the first
  store NPC intro beat.
- [ ] Wire Flora = Grass and Beast = Normal chart lookups
  (section 2c), with Silk = Bug, Wind = Flying,
  Neon = Electric as the same starting-point rule.
- [ ] Mars picks: variant in-game name (Lustre vs Glimmer
  vs Mars word), variant starters/gifts roll or not,
  blackout penalty, Faye team scaling at later MochiiPlexes.
- [ ] After Mars picks: author 141 variant palettes,
  wire variant roll + flag + Dex per-variant marks +
  send-out sparkle, rename `healer_1` to Faye everywhere.

End of fill.
