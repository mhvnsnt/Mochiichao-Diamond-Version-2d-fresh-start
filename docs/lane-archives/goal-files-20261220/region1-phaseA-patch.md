# Region 1 — Phase A Patch (apply-ready, do not apply from this lane)

World Builder lane, 2026-10-25. This is Phase A only from
region1-wiring.md: fix the Cave of Echoes → Neon City break, with
no new maps, no new leaders, no new stats, and no changes to the
dirty v5 Sector 0 / Lab / WorldEngine work.

Target file, in the work clone:
`src/world/FullWorldMaps.ts`
Apply in the main chat, after v5 lands, in one PR, then build and
playtest. This lane did NOT edit that file.

## Patch 1 — Cave of Echoes: add the onward exit

Current, in CAVE_OF_ECHOES (around line 393 in the audited copy):
```ts
  exits: [
    { x:5, y:0, to:"binary_woods", enterAt:{x:27, y:38}, dir:"up" }
  ],
```

Change to:
```ts
  exits: [
    { x:5, y:0, to:"binary_woods", enterAt:{x:27, y:38}, dir:"up" },
    { x:11, y:27, to:"neon_city", enterAt:{x:18, y:35}, dir:"down" }
  ],
```
Why (11,27): that is the STAIRS_DOWN tile already in the Cave
grid. Why enterAt (18,35): that is Neon's playerStart, on a
NEON_PATH tile, not inside a building block.

## Patch 2 — Neon City: add the return exit

Current, in NEON_CITY (around line 446 in the audited copy):
```ts
  exits: [
    ...buildVertExits(0, 15, 25, "scrap_junkyard", 32, "left"),
    ...buildVertExits(35, 15, 25, "coral_approach", 1, "right"),
  ],
```

Change to:
```ts
  exits: [
    ...buildVertExits(0, 15, 25, "scrap_junkyard", 32, "left"),
    ...buildVertExits(35, 15, 25, "coral_approach", 1, "right"),
    { x:18, y:37, to:"cave_of_echoes", enterAt:{x:11, y:27}, dir:"down" },
  ],
```
Neon is 36 wide, 38 high, so y=37 is the south edge row.
Check at apply time that (18,37) is a walkable NEON_PATH tile
in the final grid, not a building tile — if the grid changed
in v5, move the return exit to the nearest south-edge path tile
and record the coordinate in the PR, do not guess it.

No WorldEngine change is needed for Phase A: plain `to` /
`enterAt` exits are already handled. No new `condition`,
`hmNeeded`, or badge gate is added here.

## What Phase A does NOT do

- It does not add Dojos 3–8, Stoneport, or any Phase B map.
- It does not change Dojo 2's location, team, or badge.
- It does not rename Strength / Cut / Surf. That rename is
  Phase B Break 3 in region1-wiring.md and must be done in
  engine + maps + tiles together.
- It does not change any trainer, wild, or leader stats.
- It does not touch Sector 0, Aeon's Lab, Route 1.0, Silicon
  Town, Dojo 1, Binary Woods, or the side maps (Scrap,
  Coral, Castagnoli, Luigi's Mansion, Mauveville Arena, Boot Bay).

## Verify after applying

1. `npm run build` passes in the work clone.
2. Fresh save playtest, no cheats:
   Sector 0 → Lab → starter → Hex battle → Route 1.0 →
   Silicon Town → Dojo 1 → Binary Woods → Cave of Echoes →
   Neon City → back to Cave of Echoes → back to Binary Woods.
3. If step 2 fails, report the failing step by name, e.g.
   "Neon return exit lands on a building tile", not "Phase A
   is broken".

## Next in order after Phase A passes

1. Phase B, in the order in region1-wiring.md §3:
   route_2 → stoneport_city → dojo_3 → route_3 →
   signal_tunnel → pale_town → market_city → dojo_4 →
   central_city → dojo_5 → harbor_city → dojo_6 →
   ember_island → dojo_7 → dojo_8 → victory_route →
   mainframe_plateau → data_isle_1–7 → region2_arrival stub.
2. Art swap, in the order in open-source-world-art-pull.md:
   town exteriors first (Tiny Town / Tiny City style, CC0),
   then building interiors (MochiiPlex / Lab / Dojo templates
   already in the game, reskinned with CC0 furniture/interior
   tiles), then item icons (game-icons.net, CC BY 3.0, with
   attribution, or original Mochiichao icons — do not mix
   unattributed CC BY art into the build).
3. Only after 1 and 2: PR gate, merge, Netlify Pages deploy
   check on the fresh-start site, playtest again end to end.
