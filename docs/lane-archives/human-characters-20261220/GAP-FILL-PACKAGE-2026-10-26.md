# Human Characters — Gap-Fill Package, 2026-10-26 (STAGED ONLY, NOT WIRED, NOT IN REPO, NOT LIVE)

Mars order 2026-10-26 ~11:35 CDT: pull in everything pullable from the Pokemon system
and files to fill the gaps reported that day, and leave open ONLY what is Mars-only:
literal characters, their art, logos, and specific dialogue lines. Everything else —
system, structure, mechanics, data shapes, rules, numbers, workflows — is pulled in here.

## Hard lines kept, even under "pull everything"
- NO Pokemon character names, art, sprites, logos, or dialogue lines in any file here.
  Counts and field names are structure; names/lines are not copied.
- NO Pokemon town/character/species names as Mochiichao canon.
- NO ROMs, no official music/code verbatim.
- Representation canon (REPRESENTATION-CANON.md): never diagnosed in dialogue, cool first,
  generic-or-cool tracks only.
- Likeness rule: any generation is reference-first, descriptive attributes only, never a
  character name in a prompt.
- NO-REDO: no approved set was redone. CHECKPOINT: this file is new, history appended, not rewritten.

## Sources, in order
1. Decomp files in the repo, structure only:
   - FireRed: GENDER_COUNT 2 (include/constants/global.h:87); FLAG_BADGE01_GET..08_GET +
     NUM_BADGES 8 (flags.h); 107 trainer classes (count only); heal_locations.json:
     20 locations, fields {id, map, x, y, respawn_map, respawn_npc}; trainer record shape
     {trainerClass, encounterMusic/gender, trainerPic, trainerName, items, doubleBattle,
     aiFlags, party}.
   - HeartGold: PLAYER_GENDER_MALE 0 / PLAYER_GENDER_FEMALE 1 (global.h:12-13);
     trainer-class table (numbered classes, names not copied); 8 + 8 badge constants.
   - Black 2: 237 trainer-class files, 815 trainer data records (counts only);
     trainer record shape {class, battle_style, items, ai_flags, heals, money, reward,
     party[] {species, form, level, difficulty, gender, ability}, messages[] {type, text}} —
     rebuilt below with Mochiichao field names, message CONTENT left blank.
   - What those files do NOT have: skin/hair/clothes pickers (binary flag + name only).
     So pickers come from source 2, not from pretending FireRed/HeartGold had them.
2. Later-gen / community system structure, rebuilt in Mochiichao words:
   - Preset-picker method ("which look looks most like you") instead of a gender gate.
   - Salon = hair style + colour change; boutique/shop = per-town clothing stock;
     fitting room = change owned clothes only, at heal points and shops.
   - No shop names, prices, or item names copied; prices here are placeholders awaiting Mars.
3. Files already in the fresh-start repo: FullWorldMaps (badge names Core Fragment,
   Wind Fragment, Island Key), CANON-HUMAN-CHARACTERS.md, REPRESENTATION-CANON.md,
   humanSheets.ts (boy/girl slots only today — this package is what replaces that limit).

## Gap 1 — Real character creator: HAVE (structure) / NEEDS MARS (preset values only)
HAVE: data shape + picker flow + Mom-follow rule + save shape — see gap-fill/character-creator.json.
- playerCustom {name, skin, hairStyle, hairColour, eyes, top, bottom, shoes, accessories[2],
  head?, outer?}, picked separately, never as one fixed preset.
- Mom follows the SKIN slot only, same outfit/personality. NO separate parents-race screen.
- Picker flow: choose look (preset-picker method) -> skin -> hair style/colour -> eyes ->
  top/bottom/shoes/accessories -> enter name -> confirm -> save -> world + battle resolve from slots.
NEEDS MARS: any new preset values beyond A/B/C/D; any hair/outfit catalogue values not already approved.
BUILT IN GAME: 0% wired. Structure does NOT count as finished art or a working creator.

## Gap 2 — Generic townspeople crowd per town: HAVE (structure) / NEEDS MARS (density/picks only)
HAVE: crowd table shape + archetype list (existing lane archetypes only) + role list +
dialogue-pool structure — see gap-fill/crowd-table.json.
- crowdSlot {townId, outfitArchetype, skinToneBand, bodyType, role, dialoguePoolId}.
- Roles: shopper, worker, kid, elder, passerby, vendor. Dialogue pools are STRUCTURE only;
  pool contents are Mochiichao lines to be written, none copied here.
- Per-batch skin-tone count BEFORE presenting, never all one tone. Track 1 generic NPCs
  just exist; Track 2 cool named characters only on Mars's pick.
NEEDS MARS: which towns get which crowd density; any Track 2 pick from the crowd.
BUILT IN GAME: 0% — no crowd art, no spawn code wired. Named townspeople model sheets 4/4
already exist; that is not a crowd.

## Gap 3 — Dojo leaders 2-7, Elite Four, Syndicate admins, Hacker leader: HAVE (system) / NEEDS MARS (people only)
HAVE: 8-dojo progression + badge flags + Elite Four gating/order + admin hierarchy shape +
hacker leader slot + leader battle record shape — see gap-fill/dojo-elite-system.json.
- Progression: dojo_1_defeated .. dojo_8_defeated; defeat N unlocks next dojo town/route;
  defeat Dojo 8 unlocks Victory Route + Plateau. Badge names known from files: Core Fragment,
  Wind Fragment. Dojo 3-7 badge names: AWAITING MARS.
- Dojo 1 = Lin (LOCKED). Dojo 8 = Luigi Castagnoli, displayed as MYSTERIOUS FIGURE until
  reveal (LOCKED 2026-10-26), two dialogue branches (met before: tricked you / lied / came
  out of retirement; not met before: introduces himself as boss). Do NOT invent another Dojo 8 boss.
- Elite Four: 4 seats, in order, no skipping. Grand Champion Mythar (Plateau true final) is
  NOT a Region 1 Elite Four seat — do not conflate them.
- Syndicate hierarchy shape: grunt -> admin -> boss. Hacker leader is a SEPARATE sheet,
  not a renamed Hacker grunt (grunt exists as model-only 1/8).
- Leader battle record fields: dojoId, leaderName, trainerClass (Mochiichao role),
  battleStyle, items, aiFlags, heals, money, reward, party[] {creature, level, moves},
  dialogue {intro, defeat, after} — field names only, CONTENT awaiting Mars.
NEEDS MARS: Dojo 2-7 names/themes/teams/dialogue/badge names (6 characters); Elite Four
names/themes/teams/dialogue (4); Syndicate admin count/names/teams/dialogue (TBD, uncounted);
Hacker leader name/team/dialogue (1); Dojo 8 team — island file team is 1 creature Lv48,
do NOT assume it carries over (1 decision).

## Gap 4 — Named nurse/healer: HAVE (system) / NEEDS MARS (person only)
HAVE: heal-point table shape + heal workflow + respawn rule shape + named-nurse slot —
see gap-fill/heal-system.json.
- healPoint {id, map, x, y, respawnMap, respawnNpcRole}, modelled on FireRed's 20-location
  heal table (structure only).
- Workflow: enter heal point -> healer role offers heal -> all party creatures restored ->
  save as respawn point -> on blackout, respawn at last heal point.
- Current roles doing the job today: Mom (home), MochiPlex nurse (role, not a named sheet).
NEEDS MARS: named nurse name/face-hair/locations/dialogue (1 character); blackout penalty
rule if any (not invented).

## Gap 5 — Clothing-system slot wiring: HAVE (structure) / NEEDS MARS (catalogue values + prices only)
HAVE: slot list + catalogue entry shape + proprietary brand list + shop/fitting-room/salon
flows — see gap-fill/clothing-catalogue.json.
- Slots: top, bottom, shoes, head, accessory1, accessory2, outer.
- Catalogue entry {id, slot, brand, colours[2-3], pattern, layer}. Brands proprietary only:
  MOCHI SUPPLY, MAINFRAME, SCRAPWEAR, NEON SECTOR, kanji. No real brand names.
- Flows: shop = browse per-town stock -> buy -> owned list; fitting room = change owned
  clothes only; salon = hair style + colour only.
- Wiring order: existing approved outfits into slots first -> playtest -> THEN new outfits.
NEEDS MARS: any new outfit catalogue values; shop prices (placeholders until given).
BUILT IN GAME: 0% wired.

## Gap 6 — Two proportion options: HAVE (spec + save shape) / NEEDS MARS (nothing)
HAVE: spec + save shape — see gap-fill/proportions.json.
- World: Full / Chibi, default Chibi. Battle: Full / Chibi, default Full. Separate options,
  not one shared toggle. Battle default is full-size front + back; chibi is an option only,
  never a scaled-down full-size file presented as chibi.
NEEDS MARS: none. BUILT IN GAME: 0% wired.

## What this package does NOT do (honest limits)
- It does NOT finish any character art step. Step-8 stays 116/280 = 41%.
- It does NOT wire anything to the live game. Wiring is counted separately in the report.
- It does NOT fill any Mars-only name, team, dialogue line, or art direction.
- Syndicate admin COUNT is uncounted (Mars has not given it), so every total below is a
  counted MINIMUM — the true Mars-blocked share can only grow when he gives that count.
