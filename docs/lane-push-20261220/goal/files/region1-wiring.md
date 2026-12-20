# Region 1 Wiring — Mainframe Region, apply-ready spec

World Builder lane, 2026-10-25. Audited from the actual game files, not
from the canon doc alone:
`~/workspace/mochiichao-work/fresh-start/src/world/FullWorldMaps.ts`
(675 lines, 16 maps in FULL_WORLD) and `WorldEngine.tsx` (exit, event,
and badge handling).

IMPORTANT — do not edit the live work clone from this lane yet.
That clone is dirty with active v5 playtest fixes to Sector 0,
Aeon's Lab, and WorldEngine (Sector 0 gate corridor, sign objects,
lab Hex made dialogue-only, exit-event Hex battle). Editing
FullWorldMaps.ts here would risk clobbering that work. This file is
the wiring plan to apply in one PR in the main chat, after the v5
work lands. Nothing in this file is pushed, and no game file was
changed to write it.

## 1. What already wires up — verified chain

Map keys are exact, as in FULL_WORLD. Exit format in the file is
`{ x, y, to, enterAt, dir / label }`, plus `doors` for interiors and
`condition` / `hmNeeded` for gates.

| Step | Map key | In the file now | Exit onward |
|---|---|---|---|
| 1 | sector0 — Sector 0, Boot Harbor | Mom, Hex, Technology Enthusiast, route-block events at y=1, condition `noStarter`, lab door at (10,3) | North edge (13–17,0) → route_1, enterAt y=38. South (15,27) → boot_bay, `hmNeeded: "Surf"` |
| 2 | aeon_lab — Aeon's Lab | Prof. Aeon, Mochiko, dialogue-only Hex, 5 starter balls (001 Mochii, 004 Razorgater, 007 Tyrage, 010 Kittember, 038 Sproutle), Dorowani 147 / Gabu 148 display-only | Lab-exit event, condition `hasStarter`, Hex battle → sector0, enterAt (10,4) |
| 3 | route_1 — Route 1.0, Greenfield Path | 4 trainers (Jay / Sproutle, Amy / Mochii, Dan / Tyrage, Rick / Squirmite — note: Rick's team entry is id 004 but name Squirmite, a file bug to fix at apply time), wild pool Sproutle / Mochii / Kittember / Zephling | North edge (13–17,0) → binary_fields, enterAt y=33. South edge (13–17,39) → sector0, enterAt y=1 |
| 4 | binary_fields — Silicon Town | Dojo guard, Town Girl, Old Man (Mythar lore), MochiiPlex door, Dojo 1 door | Door (14,8) → dojo_1, enterAt (7,16). Door (24,6) → mochiiplex_1, enterAt (7,10) |
| 5 | mochiiplex_1 — Silicon Town MochiiPlex | Nurse (isHeal), Clerk (isShop) | Doors (7,11) and (8,11) → binary_fields, enterAt (24,7) |
| 6 | dojo_1 — Dojo 1, The Core Gate | 4 acolytes (Ken, Ren, Shin, Ryu), Master Lin boss, Dreadtoise 039 Lv 14, reward 1500, badge `Core Fragment`, hmReward `Strength` | Exits (7,17) and (8,17) → binary_fields, enterAt (14,9) |
| 7 | binary_woods — Binary Woods | Hacker Grunt (Liberation Front), wild Kittember | Exit (7,38) → dojo_2, enterAt (5,14). Exit (27,38) → cave_of_echoes, enterAt (5,0) |
| 8 | dojo_2 — Aero Dojo, Wind Wing | Master Falk boss, Sproutle 038 Lv 20, reward 1500, badge `Wind Fragment`, hmReward `Cut` | Exit (5,15) → binary_woods, enterAt (7,37) |
| 9 | cave_of_echoes — Cave of Echoes, B1F | Miner Cleff, wild Razorgater, HM_ROCK tiles, STAIRS_DOWN at (11,27), STAIRS_UP at (5,2) | Exit (5,0) → binary_woods, enterAt (27,38). NO onward exit. See Break 1. |
| 10 | neon_city — Neon City | Data Astrologer, Cyber Shaman (Mythar lore) | West edge (0,15–25) → scrap_junkyard, enterAt x=32. East edge (35,15–25) → coral_approach, enterAt x=1. Door (18,6) → mauveville_arena, condition `ciphers>=10`. NO inbound exit from the mainline. See Break 1. |
| Side | scrap_junkyard, coral_approach, castagnoli_island, luigi_mansion, mauveville_arena, boot_bay | Krix, Capt. Neri, Luigi Castagnoli, Champion Mythar (Arena, Lv 65), Boot Bay | These are side content in the canon, not Region 1 mainline. Keep them, do not delete them, do not re-route the main story through them. |

Engine gates already working, verified in WorldEngine.tsx:
`noStarter` / `hasStarter` events, tall-grass encounters gated on
having a starter, badge award on dojo boss defeat (`bs.isDojo` →
badge added, "You received the …!" log), and the badges tab
showing `badges.length / 8`.

## 2. Breaks that stop Region 1 — in order, with the fix

### Break 1 — Cave of Echoes is a dead end, Neon City is orphaned
Cave has STAIRS_DOWN at (11,27) but no exit there, and Neon has no
inbound exit from Cave or anywhere on the mainline. The only way
into Neon in the file is backwards out of Mauveville Arena, which
itself needs `ciphers>=10`.
Fix, Phase A, no new art:
- Cave: add exit at (11,27) → `neon_city`, enterAt (18,35)
  (Neon's playerStart). Keep the existing (5,0) → binary_woods exit.
- Neon: add a return exit at the south edge, e.g. (18,37) →
  `cave_of_echoes`, enterAt (11,27), so the player can walk back.
- Do not change the Scrap / Coral / Arena exits. They are side doors.

### Break 2 — Dojo 2 is in the woods, not in a town, and its team does not match its name
Dojo 2's door is in Binary Woods, its boss is Master Falk, and his
only team member in the file is Sproutle (Grass in the file, Earth
in the 12 True Elements) at Lv 20. An "Aero Dojo — Wind Wing" with a
plant turtle is a placeholder, not a canon leader.
Fix, Phase B, no stat invention in this spec:
- Move Dojo 2's door from Binary Woods to the new Stoneport City
  map (see §3). Keep the map key `dojo_2`, the badge `Wind
  Fragment`, and the hmReward `Cut` until the leader team is
  rebuilt from the roster with a True Element Aero team.
- Flag the Sproutle team as placeholder in the apply PR. Do not
  present it as canon, and do not invent a replacement team here.

### Break 3 — Tech names in code vs. canon names
The file uses `Strength`, `Cut`, and `Surf` as hmReward / hmNeeded
values. The canon names are Heavy-Lift, Data-Cut, and Wave-Ride.
The engine checks the raw strings, so a rename must be done in
one place at apply time: engine gate strings, dojo hmReward
strings, and tile constants together. Do not rename only the
display text, or the Surf gate to Boot Bay and the Cut tiles on
Route 1.0 will silently stop matching.
Display mapping to apply together:
`Strength` → Heavy-Lift, `Cut` → Data-Cut, `Surf` → Wave-Ride.

### Break 4 — Old type words in trainer and wild data
Trainer and wild entries in FullWorldMaps still use Water, Grass,
Fire, Steel, Earth, Bug, Flying — not the 12 True Elements
(Water, Chrome, Earth, Bug, Umbral, Aero, Core, Strike, Deep,
Flame, Mythic, Normal). Examples verified in the file: Hex's
Sector 0 team says Water where the lab battle says Steel for the
same Razorgater; Route 1.0 wild Zephling says Flying; Dojo 1
teams mix Earth, Steel, Water, Grass.
Fix at apply time, per species, from species.ts / decomp stats
where they exist: map each species once, in the map file, and
flag every hand-written HP/attack/defence/speed number as
placeholder until that species has a canon stat block. Do not
carry the old words into new maps.

### Break 5 — Everything after Neon City does not exist yet
No Stoneport, Pale Town, Market City, Central City, Harbor City,
Ember Island, Victory Route, Mainframe Plateau, or Data Isles
map exists in FULL_WORLD, and Dojos 3–8 do not exist. The badges
tab already expects 8 badges, so the game will show 2/8 forever
until these are built. See §3 for the exact keys to add.

## 3. New maps to add, in play order — Phase B

Add each map as a new export in FullWorldMaps.ts and one entry in
FULL_WORLD, in this order. A map is not "added" until both its
inbound and outbound exits exist and its gate is in the file.

| # | New map key | Canon place | Enters from | Leaves to | Gate / reward |
|---|---|---|---|---|---|
| 11 | route_2 | Route 2.0 | neon_city, new east/north exit | stoneport_city | None. Wild + trainers, play order after Neon. |
| 12 | stoneport_city | Stoneport City | route_2 | route_3, dojo_2 door (moved, see Break 2) | Dojo 2 already earned here, not in the woods. |
| 13 | dojo_3 | Neon / Stoneport dojo slot — place in Stoneport's successor town in the final map pass; key is fixed here so later maps can reference it | stoneport_city | stoneport_city | Badge 3, Data-Cut earned on the Data Ferry beat in the story pass, not in this wiring pass. Do not reuse Dojo 2's Cut reward for Dojo 3. |
| 14 | route_3 | Route 3.0 | stoneport_city | signal_tunnel | None. |
| 15 | signal_tunnel | Signal Tunnel | route_3 | pale_town | Light-Pulse gate for the dark section, in the story pass. |
| 16 | pale_town | Pale Town, the Tower | signal_tunnel | market_city | Syndicate Tower beat, story pass. Tower interior is a separate map key, pale_tower, if the tower needs its own grid. |
| 17 | market_city | Market City | pale_town | central_city, dojo_4 door | Dojo 4. Syndicate hideout under the market, story pass. |
| 18 | dojo_4 | Market City dojo | market_city | market_city | Badge 4. Leader, team, and type: TBD from roster, not invented here. |
| 19 | central_city | Central City, Syndicate HQ tower | market_city | harbor_city, dojo_5 door | Dojo 5, after the HQ tower beat, story pass. |
| 20 | dojo_5 | Central City dojo | central_city | central_city | Badge 5. |
| 21 | harbor_city | Harbor City, Preserve | central_city | ember_island (by Wave-Ride water route), dojo_6 door | Dojo 6. Wave-Ride earned here, after the Preserve beat. Water route is a new map key, harbor_water, if it needs its own grid. |
| 22 | dojo_6 | Harbor City dojo | harbor_city | harbor_city | Badge 6. |
| 23 | ember_island | Ember Island, lab ruins | harbor_water | dojo_7 door, silicon return route | Dojo 7. Mansion / lab-ruins logs, story pass. |
| 24 | dojo_7 | Ember Island dojo | ember_island | ember_island | Badge 7. |
| 25 | dojo_8 | Silicon Town, return dojo | binary_fields, new second dojo door | binary_fields | Badge 8, Syndicate boss as leader, story pass. Opens Victory Route. |
| 26 | victory_route | Victory Route, the Gauntlet | binary_fields, gated on 8 badges | mainframe_plateau | Gate: `badges.length >= 8`. This is the only new engine gate in Phase B, and it must be added to WorldEngine's exit check, not just to the map. |
| 27 | mainframe_plateau | Mainframe Plateau, Elite Four + Champion Hex | victory_route | sector0 (after Hall of Records) | Elite Four + Champion are 5 separate battle NPCs / events in this map, not one boss. Hall of Records is a flag, not a map, in Phase B. |
| 28–34 | data_isle_1 … data_isle_7 | Seven Data Isles, post-game | harbor_city, by Data Ferry, gated on Hall of Records flag | harbor_city, then region2_arrival from data_isle_7 | Gate: Hall of Records flag. Last isle earns the Region 2 ferry ticket. |
| 35 | region2_arrival | Region 2 arrival, Dawnfield | data_isle_7, gated on ferry ticket | — | This key is a stub only. Region 2's own wiring spec builds its maps. Do not build Region 2 maps inside the Region 1 PR. |

Dojo 3–8 leaders, teams, and badge names beyond the ones already
in the file (Core Fragment, Wind Fragment) are slots, not stats.
At apply time, each dojo gets: one leader name, one True Element
theme, one badge name, one tech or road unlocked, and a team
built from roster species that exist with stats. No team is
written into this spec with invented numbers.

## 4. Side maps — keep, do not re-route

- scrap_junkyard: side area off Neon west. Krix stays a side boss.
- coral_approach → castagnoli_island → luigi_mansion: side island
  chain off Neon east. Luigi stays a side boss.
- mauveville_arena: Arena Mode side venue off Neon, condition
  `ciphers>=10`. Champion Mythar in this file is the Arena
  champion placeholder, NOT the Region 1 League champion and NOT
  the final Grand Champion in the five-region canon. Do not move
  Mythar into mainframe_plateau in the Region 1 PR.
- boot_bay: side water area off Sector 0, Wave-Ride gate.
  Keep the gate; it is a good test that Wave-Ride wiring works.

## 5. Playtest gate — Region 1 is wired when this passes

Fresh save, no cheats, no skipped maps:
1. Sector 0 → Lab → starter → Hex exit battle → Route 1.0 →
   Silicon Town → MochiiPlex heal/shop → Dojo 1, Lin, Core Fragment.
2. Binary Woods → Dojo 2 (from its new Stoneport door in Phase B,
   or from the woods door in Phase A only) → Wind Fragment + Data-Cut.
3. Cave of Echoes → Neon City, and back again, with no dead end.
4. Neon → Route 2.0 → Stoneport → Route 3.0 → Signal Tunnel →
   Pale Town → Market City → Dojo 4 → Central City → Dojo 5 →
   Harbor City → Dojo 6 → Wave-Ride → Ember Island → Dojo 7 →
   Silicon Town → Dojo 8.
5. Victory Route, gated on 8 badges, → Mainframe Plateau →
   Elite Four → Champion Hex → Hall of Records flag.
6. Harbor City → Data Isles 1–7 → Region 2 arrival stub, with
   the ferry ticket gate working and no softlock on any isle.

If any step fails, the failing step is named in the report —
"Neon City has no inbound exit", "Victory Route gate does not
check badges", etc. — not "Region 1 is broken".
