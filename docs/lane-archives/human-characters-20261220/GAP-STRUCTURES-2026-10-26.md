# Human-system gap structures vs Pokemon decomp files — 2026-10-26 (staged, NO PR)

Purpose: build the SLOT / sheet structure for what Pokemon games have
and Mochiichao is missing, WITHOUT inventing any Mars-only name, team,
or character. Every placeholder below is marked AWAITING MARS. Nothing
here is canon, nothing here is wired, nothing here is in the repo.

## Pokemon baseline, from the files in this repo (structure only)
- FireRed: include/constants/global.h:87 — GENDER_COUNT 2.
  Player creation = binary gender flag + name entry only.
- HeartGold: include/constants/global.h:12-13 — PLAYER_GENDER_MALE 0,
  PLAYER_GENDER_FEMALE 1. Same structure: flag + name, no skin tone,
  no parents menu, no separate skin/hair/clothes pickers.
- Pokemon human system, structurally: 8 gym leaders, Elite Four,
  Champion, generic trainer classes per town/route, a healer at every
  Pokecenter (nurse role, not a named party member), player + rival
  + professor + Mom at home, townspeople as generic classes.
- Skin tones / full customisation arrive later in Pokemon (Gen 6
  trainer customisation, Sun/Moon "which preset looks most like you"
  — prior lane research, not re-verified from decomp files here).
  Mochiichao already goes further than FireRed/HeartGold/Black 2:
  4 player presets with Mom following the preset.

## Gap (a) — Real character creator: SLOT STRUCTURE ONLY
Status: 0% built in game, structure drafted here, 100% of the structure
below is awaiting Mars's preset list (he has not named any preset
beyond the current 4).
- Slots, picked separately, not as one fixed preset:
  skin tone (picker, values = the preset list Mars approves, no list
  invented here) / hair style / hair colour / eyes / top / bottom /
  shoes / accessories (2+ per outfit, lane rule) / name entry field.
- Data shape: playerCustom { skin, hairStyle, hairColour, eyes,
  top, bottom, shoes, accessories[], name } — Mom follows the skin
  slot, same outfit/personality, Pokemon-files way, NO separate
  "select your parents race" screen.
- What is NOT decided here: any new preset, any skin-tone value list,
  any hair/outfit catalogue. Those need Mars's names, or they stay
  as the current 4 presets (A Black, B East Asian, C Latina, D White).
- Pokemon-first translation, proposed not built: Sun/Moon-style
  "which look looks most like you" picker, NPCs use the player's
  name, no label speech. Representation rules apply (REPRESENTATION-
  CANON.md): never diagnosed in dialogue.

## Gap (b) — Generic townspeople crowd per town: SLOT STRUCTURE ONLY
Status: named townspeople 4/4 model sheets exist (flame, racing, logo,
junkyard); generic crowd per town = 0% built, structure drafted here.
- Per town, a crowd table: townId, crowdSlots[] each with
  { outfitArchetype, skinToneBand, bodyType, role (shopper, worker,
  kid, elder, etc.), dialoguePoolId }.
- Archetypes reuse existing lane work only: flame / racing / logo /
  junkyard / generic workwear / streetwear / sport / punk — no new
  archetype invented here, no real brand names (proprietary brands
  only: MOCHI SUPPLY, MAINFRAME, SCRAPWEAR, NEON SECTOR, kanji).
- Crowd characters are generic background NPCs (representation
  track 1: just exist, no trait story) unless Mars picks one for
  track 2 (really cool named character). No crowd member is given a
  name, a trait, or a team in this doc.
- Balance rule for every crowd batch: per-batch skin-tone count
  BEFORE presenting, never all one tone, never one token per trait.

## Gap (c) — Dojo leaders 2-8, Elite Four, Syndicate admins, Hacker leader
Status: slots drafted, names/teams ALL awaiting Mars, except Dojo 8
which is LOCKED (see below). Nothing here invents a leader.
- Dojo leaders 2-7: SLOT ONLY. Fields: dojoId, townId, badgeName
  (Core Fragment and Wind Fragment are the only badge names known
  from files; the rest are blank), theme (blank), leaderName
  (AWAITING MARS), team (AWAITING MARS), dialogue (AWAITING MARS).
  Lin runs Dojo 1. Do NOT fill 2-7 from any other game's leaders.
- Dojo 8: LOCKED 2026-10-26 — Luigi Castagnoli, displayed as
  "Mysterious Figure" until reveal, surprise reveal, two dialogue
  branches (met before: tricked you / lied / came out of retirement;
  not met before: introduces himself). Do NOT invent a different
  Dojo 8 boss. Team for Dojo 8 is NOT the file team (#009 Oblivirex
  Lv48 is his island file team); a Dojo 8 team is AWAITING MARS
  unless he says the island team carries over — do NOT assume it.
- Elite Four human cast: SLOT ONLY, 4 seats + Champion seat.
  Champion seat note: Grand Champion Mythar (human, gender
  ambiguous/unassigned, Mainframe Plateau true final) is already
  canon as the true final, NOT as a Region 1 Elite Four member —
  do NOT conflate them. Elite Four names, themes, teams: ALL
  AWAITING MARS.
- Syndicate admins: SLOT ONLY. Count, names, teams: AWAITING MARS.
  Syndicate is the main antagonist arc Regions 1-4; admins are not
  the Dojo 8 boss and not Castagnoli unless Mars says so.
- Hacker leader: SLOT ONLY. Name, team: AWAITING MARS. Hacker grunt
  exists as a model-only character (1/8); a leader sheet is not a
  grunt sheet with a new name — do NOT promote the grunt silently.

## Gap (d) — Named nurse/healer character sheet: SLOT STRUCTURE ONLY
Status: 0% — no named nurse sheet exists. Mom + MochiPlex nurse do
the healing job today as roles, not as a named sheet.
- Slot fields: name (AWAITING MARS), face/hair (must differ from
  other older/younger healer-adjacent characters, lane rule),
  outfit (healer uniform, 2-3 layers/colours, 2+ accessories, no
  single-colour outfit), location(s) (which towns' heal points),
  dialogue (healing lines only, no trait diagnosis, no story arc
  invented here).
- Do NOT name her after any Pokemon nurse, do NOT copy a Pokemon
  nurse design, do NOT give her a team or a story until Mars does.

## Gap (e) — Clothing-system slot wiring: SLOT STRUCTURE ONLY
Status: 0% wired in game, structure drafted here.
- Slots: top / bottom / shoes / head / accessory1 / accessory2 /
  outer layer. Each slot takes a catalogue entry { id, brand
  (proprietary only), colours[2-3], pattern, layer }.
- Wiring order, producer order: finish approved characters, wire
  existing outfits into slots first (no new outfits in the wiring
  step), playtest, THEN new outfits. No slot may change a character
  Mars has approved without a new version file.

## Gap (f) — Two proportion options: SPEC ONLY, not wired
Status: 0% wired, spec locked from lane rules.
- World: Full / Chibi, default Chibi.
- Battle: Full / Chibi, default Full.
- Both are separate options, not one shared toggle. Battle default
  is full size front + back, chibi is an option only. A three-quarter
  set is full size by definition; a chibi version is a separate
  render, never a scaled-down full-size file presented as chibi.

## What still needs Mars, in this doc's scope (do NOT invent)
- Dojo leaders 2-7 names + themes + teams + badge names (except
  Core / Wind fragments already in files).
- Elite Four names + themes + teams.
- Syndicate admin count + names + teams.
- Hacker leader name + team.
- Named nurse name + face/hair + locations.
- New player presets, if any, beyond A/B/C/D.
- Cowboy party (species list) — name + story are locked, party is not.
- First representation character pick (track + trait/role).
- Castagnoli party expansion beyond #009 Oblivirex Lv48, and whether
  his Dojo 8 team differs from his island team.
- Racing three-quarter set (tool failure this segment, see
  THREEQUARTER-BATCH-2026-10-26.md).
