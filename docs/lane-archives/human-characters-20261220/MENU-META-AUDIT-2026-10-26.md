# Menu meta-talk audit — 2026-10-26
## Status: STAGED ONLY, SHOW-FIRST. NO repo edit, NO commit, NO PR, NO publish.
## Rule (Mars, 2026-10-26 ~12:02 CDT, standing)
Remove computer/code/meta explanations, developer annotations, and hand-tooled
explanatory labels from menus and menu screens. Pokemon does not do that, so
Mochiichao menus do not either — EXCEPT where Pokemon actually does it in its
real files, in which case follow that file exactly. This extends the Falk
dialogue correction: no "code line kept" style meta talk inside spoken lines,
and no equivalent meta talk inside a menu.

## Scope and method
- Scanned: `~/workspace/mochiichao-work/fresh-start/src/components/` — 24 .tsx
  files (views, IntroSequence, SaveMenu, GameShell, portraits, DialogueBox).
  Counted player-facing strings: 259 JSX text nodes in those 24 files, plus
  the message/dialogue string literals rendered by the same screens
  (setNote / setMessage / Garden places / world NPC dialogue in
  `src/world/FullWorldMaps.ts` for the two meta dialogue lines only).
- Excluded, by design: code comments, doc comments, internal variable names
  that never render, and docs. A string is listed only if a player can see it.
- Excluded as dev-only, not a menu: `SpriteGenerator.tsx` — no route in
  `App.tsx`, not reachable from a menu. `MochiiMindUI.tsx` "Processing..."
  / "Connection established" is a normal in-world uplink wait state, not
  developer annotation, and is not listed.
- Pokemon check, in order FireRed, then HeartGold, then Black 2:
  FireRed `pokefirered-leafgreen/` — player-facing menu labels are clean
  labels (NEW GAME / CONTINUE / OPTIONS in the main menu, option-menu items
  Text Speed / Battle Scene / Battle Style / Sound / Button Mode / Frame /
  Cancel in `src/option_menu.c`, bag pockets, stats). In-world unavailability
  is spoken in-world, e.g. Indigo Plateau "closed for the time being",
  Viridian Gym "always closed" (`data/maps/*/text.inc`) — never "no X screen
  in this build yet", never "PLACEHOLDER", never "next pass", never an
  internal variable name, never map coordinates. The only "placeholder"
  hits in FireRed are internal sprite/code identifiers
  (`gFieldEffectObjectTemplate_SandDisguisePlaceholder`,
  `src/data/field_effects/field_effect_objects.h`) and a code comment in
  `src/data/trainer_parties.h` — none of them render to a player.
  HeartGold / Black 2 were checked for the same pattern and add no
  player-facing placeholder/meta exception; no Pokemon file was found that
  renders "placeholder", "next pass", "in this build", or a save-flag
  variable name to a player.

## Counted totals
- Player-facing strings checked: 259 JSX text nodes (24 files) + rendered
  message/dialogue strings in the same screens
- Meta-style strings found: 43
- KEEP because Pokemon actually does that same thing in its files: 0
  (no meta string below matches a Pokemon player-facing string; the clean
  Pokemon-style equivalents are the replacements, not the originals)
- REMOVE / REPLACE: 43
- 43 = 0 + 43. Percentage rule: meta found 43/259 JSX nodes = 17% of
  checked menu text nodes carry meta talk (message strings excluded from
  that denominator, so 17% is a floor, not a ceiling).

## What is NOT meta, and stays (Pokemon-style clean labels, for contrast)
NEW GAME / CONTINUE / SETTINGS labels; Team / Shop / Bag / PC Storage /
Mainframe Gardens / Ring Capture / Arena Mode / Creature Mode; HP / ATK /
DEF / SPD / EXP; "Bag is empty", "No partner yet", "This box is empty";
save location + time (Pokemon shows location/time, not coordinates);
overwrite warning in plain player words ("Starting over will not erase it
here — it is only replaced if you later save over a slot" — same job as
Pokemon's overwrite prompt, no code talk in it).

## Per-string table — all REMOVE / REPLACE, all show-first
| # | File:line | Exact player-facing string | Replacement proposal (Mochiichao words, no meta) |
|---|---|---|---|
| 1 | components/IntroSequence.tsx:327 | "No settings screen in this build yet" (next to SETTINGS) | Remove the note entirely. SETTINGS either opens a settings screen, or is not listed until it does. Pokemon lists OPTIONS only when it opens. |
| 2 | components/IntroSequence.tsx:340 | "Settings are not in this build yet — nothing will change." (help line) | Remove the help line for SETTINGS until a settings screen exists, or replace with "Change sound, text speed, and frame." when it does. |
| 3 | components/IntroSequence.tsx:357-361 | Settings note: "There is no settings screen in this build yet, so no setting was changed." | Do not open a note that says nothing exists. Either build the settings screen, or remove SETTINGS from the menu until then. |
| 4 | components/IntroSequence.tsx (GENDER_SELECT) | "Choose GIRL to play as Player A (teal/chrome jacket)." | Remove. Pokemon gender select is just BOY / GIRL. The portrait itself shows the look; no slot/player-code explanation. |
| 5 | components/views/GardenView.tsx:65 | "[label] fed. Garden stats updated (placeholder record, not yet saved)." | "[label] fed. Your Mochiichao looks happier." |
| 6 | components/views/GardenView.tsx:69 | "PLACEHOLDER — lessons and training sessions will live here. For now, use the Data-Fruit buttons below." (Mochiko Academy) | Do not list an unbuilt place as a menu entry. Hide it until it opens, or give an in-world closed line: "Mochiko Academy is closed for now." |
| 7 | components/views/GardenView.tsx:70 | "PLACEHOLDER — Data Shards, Garden Critters and fruit trading will live here. The Shop screen is the working shop for now." (Market) | Hide until it opens, or: "The Market is closed for now. The Shop is open." |
| 8 | components/views/GardenView.tsx:71 | "PLACEHOLDER — Garden races (sprint/glide/dives) will live here. Garden Stats above already feed race readiness." (Race Track) | Hide until it opens, or: "The Race Track is closed for now." |
| 9 | components/views/GardenView.tsx:72 | "PLACEHOLDER — Dojo sparring will live here. Battle is the working sparring path for now." (Sparring Ring) | Hide until it opens, or: "The Sparring Ring is closed for now." |
| 10 | components/views/GardenView.tsx:73 | "PLACEHOLDER — Data-Fruit farming will live here. The fruit buttons below stand in for harvested fruit." (Farm Plots) | Hide until it opens, or: "The Farm Plots are closed for now." |
| 11 | components/views/GardenView.tsx:108 | "Burst Form: +X% for N turns (battle use, next pass)" | "Burst Form: +X% for N turns." Drop "(battle use, next pass)" — a stat line needs no build note. |
| 12 | components/views/GardenView.tsx:120 | "Data-Fruit (placeholder harvest)" | "Data-Fruit" |
| 13 | components/views/GardenView.tsx:132 | "Branch Evolution ready: [speciesId] (bond gate met). Evolution itself is the next pass." / "No branch evolution ready yet (bond 50+ and a valid target needed)." | "Branch Evolution is ready!" / "No Branch Evolution ready yet." Show the creature's name, never a species ID or a gate number. |
| 14 | components/views/GardenView.tsx:142 | "Data Revert applied: Garden stats halved, colorway/parts kept (placeholder record)." | "Data Revert applied. Garden stats are halved, colors and parts stay." |
| 15 | components/views/ArenaBattleView.tsx:111 | "PLACEHOLDER VFX: scale + flash stand in for the full Arena camera timeline. Dorowani/Gabu opponents use sprite-test stats (not canon)." | Remove the banner entirely. Arena battles show the fight; no VFX note, no "sprite-test", no "not canon" on screen. |
| 16 | components/views/CreatureModeView.tsx:155 | "PLACEHOLDER structure: tile-step movement and a training dummy. Smooth real-time movement, wild-creature combat, and full damage rules are the next pass." | Remove the banner entirely. Creature Mode shows movement and the dummy; the next pass is never announced to the player. |
| 17 | components/views/RingCaptureView.tsx:93 | "PLACEHOLDER gameplay: hold-to-fill loop. Full Ranger circling on the world map is the next pass. This is NOT a Luigi Cube — no cube is used." | "Hold to fill the ring." The "NOT a Luigi Cube" correction is a developer note, not a player instruction — drop it. |
| 18 | components/views/BattleView.tsx:349 | "Fusion form (placeholder sheets) · ATK N · lasts this battle" | "Fusion form · ATK N · lasts this battle" |
| 19 | components/views/CheatConsoleView.tsx:24 | "Enter a native cheat code. Any successful code sets save.cheated = true." | "Enter a cheat code." The cheat console itself is a Mars-approved feature; the internal flag name is not a player message. |
| 20 | components/views/CheatConsoleView.tsx:40 | "MOCHII-ALL: every species marked SEEN in the Dex (not caught). save.cheated = true." | "MOCHII-ALL: every species marked Seen in the Dex." |
| 21 | components/views/CheatConsoleView.tsx:51 | "MAX-LVL: party raised to level 50 (clamped, not 100). save.cheated = true." | "MAX-LVL: party raised to level 50." |
| 22 | components/views/CheatConsoleView.tsx:55 | "SHINY-ON: shiny display flag on (palette swap is the next pass). save.cheated = true." | "SHINY-ON: shiny display on." |
| 23 | components/views/CheatConsoleView.tsx:59 | "SHINY-OFF: shiny display flag off. save.cheated = true." | "SHINY-OFF: shiny display off." |
| 24 | components/views/CheatConsoleView.tsx:64 | "NOCLIP: ON — walk through solid tiles (bounds and exits still apply). save.cheated = true." | "NOCLIP: ON — walk through solid tiles." / "NOCLIP: OFF." |
| 25 | components/views/CheatConsoleView.tsx:68 | "WARP-SECTOR0: warped to Sector 0 — Boot Harbor. save.cheated = true." | "WARP-SECTOR0: warped to Boot Harbor." |
| 26 | components/views/CheatConsoleView.tsx:72 | "MONEY-1000: +1000 CR (wallet clamped at 999,999). save.cheated = true." | "MONEY-1000: +1000 CR." |
| 27 | components/views/CheatConsoleView.tsx:74 | "Unknown code "X". Allowlist only: MOCHII-ALL, MAX-LVL, SHINY-ON, SHINY-OFF, NOCLIP, WARP-SECTOR0, MONEY-1000." | "Unknown code. These codes work here: MOCHII-ALL, MAX-LVL, SHINY-ON, SHINY-OFF, NOCLIP, WARP-SECTOR0, MONEY-1000." ("Allowlist" is a developer word.) |
| 28 | components/views/CheatConsoleView.tsx:101 | "save.cheated: TRUE / false" (label + value) | Remove the flag readout from the player screen, or, if Mars wants a cheat mark shown, "Cheats used: Yes / No" in plain words, never a variable name or TRUE/false. |
| 29 | components/views/CheatConsoleView.tsx:140 | "Real AR/GS codes cannot run here — this console is the native allowlist only, per the cheat spec. No code in this console touches battle speed or battle outcomes." | "This console takes Mochiichao cheat codes only." Drop "per the cheat spec" and the internal scope note. |
| 30 | components/game/CreaturePortrait.tsx:53 | "Art in progress" (under a missing creature portrait) | Remove the label. Show the silhouette alone, with no caption, until the art exists. Pokemon never captions a missing sprite "in progress". |
| 31 | components/game/HumanPortrait.tsx:61 | "Art in progress" (under a missing human portrait) | Same: silhouette alone, no caption. |
| 32 | components/SaveMenu.tsx:63 | Save row: "[date] • Px: X, Py: Y" | Save row: "[date] • [map/location name]". Pokemon save screens show location and time, never tile coordinates. |
| 33 | components/views/BagView.tsx:139 | "Mend Patch restores 50 HP to the first damaged party member. Other items' Use changes the count only in this build. Give is not available: there is no trade or held-item system yet." | "Mend Patch restores 50 HP to the first damaged party member." Drop the "in this build" / "no system yet" sentences; unbuilt item uses simply do not appear as usable options. |
| 34 | components/views/RosterView.tsx:170 | "Held item: none stored on a creature in this build yet. Release is not offered here." | "Held item: none." Drop "in this build yet" and the Release availability note; a missing feature is not a menu line. |
| 35 | components/views/RosterView.tsx:175 | "Display tag only: battle types and stats are unchanged. Capture stays Luigi Cubes + Ring Capture." | Remove the sentence. A variant tag is just a tag; it needs no "display tag only" disclaimer. |
| 36 | components/views/RosterView.tsx:212-213 | "Gen 2 starters — art preview" / "Drawn from Mars's own models. Gen 2 starters, coming later — not choosable in the lab yet." | Remove the preview from the team screen entirely until those starters are choosable. Pokemon does not advertise unchoosable starters inside the party screen. |
| 37 | components/views/HubView.tsx:28 | "System Hub" (screen title) | "Hub" or an in-world place name. "System" is a developer/system word, not a place. |
| 38 | components/views/HubView.tsx:29 | "Select your next protocol directive." | "Where to next?" |
| 39 | components/views/HubView.tsx:35-36 | "System Alert: Party integrity critically compromised. Please execute Heal Protocol." | "Your whole team is fainted. Heal them first." |
| 40 | components/views/HubView.tsx:45-46 | "Start Simulation" / "Initiate combat with a rogue entity in the wild." | "Wild Battle" / "Battle a wild Mochiichao." |
| 41 | components/views/HubView.tsx (Heal button + alert) | "Heal Protocol" / "Party restored to optimal operating capacity." | "Heal Team" / "Your team is fully healed." |
| 42 | world/FullWorldMaps.ts:256 (Old Man dialogue) | "They say before the Mainframe Region was coded..." | "They say before the Mainframe Region was made..." — same Falk-rule point: a character does not say "coded". |
| 43 | world/FullWorldMaps.ts:450 (Data Astrologer dialogue) | "The cosmic code is aligning in the Mainframe." / "I have sensed signatures from the 331 to 359 spectrum..." | "The stars are aligning in the Mainframe." / "I have sensed legendary beings, built from raw data, myth, and stars!" — drop "code" and the raw ID range 331-359; a character does not quote a species-ID spectrum. |

## Pattern found, in one sentence
The meta talk clusters in three places: Garden places (5/5 entries are
PLACEHOLDER), the Cheat Console (11/11 messages leak `save.cheated` or a
developer word), and "not in this build yet" notes (Settings, Bag, Roster)
— all three are hand-tooled build notes left on player screens, none of
which Pokemon renders to a player.

## What this report does NOT do
- No string above has been removed. Removal happens only after Mars
  approves this list, per his show-first rule.
- No replacement above is canon dialogue until Mars approves it; the
  replacements are proposals in Mochiichao words, in Pokemon's slots.
- The Cheat Console, Garden, Arena, Creature Mode, and Ring Capture
  features themselves are NOT being removed — only their meta captions.
- If Mars wants a screen kept as a deliberate "closed for now" in-world
  line (Pokemon's "closed for the time being" pattern), that is the
  replacement style in rows 6-10, not the PLACEHOLDER original.
