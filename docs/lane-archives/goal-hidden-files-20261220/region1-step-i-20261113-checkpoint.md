# Step (i) Region 1 PR — checkpoint 2026-11-13 ~01:50 CST

Worker: step-(i) run (parent task 01:27). Main head verified 91386dae (PR #417).
No step-(i) branch existed (519 branches scanned). Quota probe OK (create+append).

## Audit result (live main, 2026-11-13): what is ALREADY done — do NOT redo
- Truck start: maps sector0_truck/house_1f/house_2f/rival_house/neighbor_house on main,
  NEW GAME spawns in sector0_truck (IntroSequence). Clock event in house_2f.
- Phase A: cave (11,27) -> neon (18,35) + neon (18,37) -> cave return. Done.
- Phase B: ALL maps on main in FULL_WORLD (route_2, stoneport, dojo_3-8, route_3,
  signal_tunnel, pale_town, market_city, dojo_4/5, central_city, harbor_city, dojo_6,
  ember_island, dojo_7, dojo_8, victory_route, mainframe_plateau, data_isle_1-7,
  region2_arrival stub). Exits both ways. Victory door condition badges>=8 exists
  as map metadata; dojo_8 door badges>=7 enforced (doorGate).
- Sprint Boots: hasSprintBoots flag + grant on Mom talk (finishDialog). Done.
- Story dialogue attribution: exact 9, sign 1 (mansion log), divergent 2 (Jay/Amy —
  LOCKED, do NOT overwrite, Mars picks), missing 1 (Mochiko garden gate — GardenView).
  Pinned by tests/dialogue-attribution-region1.test.ts. Do NOT re-litigate lines.
- Tech engine: fieldTechniques.ts uses RARE names (Slice, Mighty Push, Wave, etc.) —
  the master Break 3 canon rename (Heavy-Lift/Data-Cut/Wave-Ride) was superseded by
  this later design. Do NOT rename techs. hmReward is NEVER consumed (no grant) —
  that is the gap this PR closes.

## Gaps this PR wires (scope, narrow)
1. Route 1.0 rescue (ink route_rescue knot — the one truck-start beat NOT in the world):
   map-enter intro dialog on first route_1 entry w/o starter (momIntro pattern);
   Aeon NPC + 5 Aeon's-bag isChoice NPCs on route_1 (reuse pick_starter_XXX);
   wild-creature battle chained after the pick (finishDialog route_rescue_gift ->
   trainer battle vs Sproutle Lv 5, placeholder stats per Break 4, npcId
   route_rescue_battle) -> Aeon thanks dialog on win (ink + story-fill lines);
   lab Aeon dialog drops the "pick one" lines; 5 lab starter balls -> display-only
   (rescue is the only starter source, per master Template T); block_route_1 events
   REMOVED (they contradict the rescue flow — "go to the lab first" — and would
   softlock entry to route_1 pre-starter); momIntro lines, goal HUD, no-party guard
   line, and the ROUTE 1.0 GATE sign re-pointed from the lab to Route 1.0.
   KEPT (not silently decided): Hex lab-exit battle stays (master says it moved to
   Region 3, but it is verified v4/v5 content — flagged for Mars in PR body).
2. Exit gating in WorldEngine move(): exits with condition (badges>=8 victory route)
   and hmNeeded (Wave boot bay) are currently IGNORED (only doors check conditions).
   New src/lib/doorGate.ts isExitOpen + exitSealedText; sealed dialog on block.
   Noclip path still bypasses (cheat).
3. Tech grants: dojo victory grants hmReward technique (battle state carries hmReward;
   Lin -> Mighty Push). Preserve keeper grants Wave (Wave-Ride) on first talk;
   NEW Neon ferry captain NPC (spec lines, Beat 5) grants Slice (Data-Cut) on first
   talk. Falk hmReward "Slice" REMOVED (Beat 4: Data-Cut is NOT at Dojo 2).
4. Hex goal dialog: "beat Champion Mythar" -> "beat Champion Hex" (Beat 8 canon;
   Mythar is the Arena champion placeholder).
5. Tests: tests/exitGate.test.ts (unit) + tests/region1-rescue.test.ts (structural,
   FULL_WORLD pins). Docs: docs/region1-step-i-20261113.md.

## Explicitly OWED after this PR (not in scope; trainer teams are a LATER step)
- Dojo 3-8 leader battles + badges (NAME GAP / ROSTER GAP — Mars names leaders/teams).
- Elite Four + Champion Hex battles on mainframe_plateau (names/teams GAP).
- Hall of Records flag + ferry ticket + isle/region2 gates (need the champion first).
- Light-Pulse (Signal Tunnel): Illuminate is context-only, no dark-map system yet.
- Ferry-cell battle (Beat 5: "clear the Hacker cell on the ferry") — no ferry map.
- Mochiko garden gate line (GardenView, not world maps).
- Route Topaz (ink/JSON) vs Greenfield Path (live map) naming — Mars to confirm.
- Mauveville Arena door condition "ciphers>=10": ciphers exist nowhere in the
  store/engine, so doorGate fail-closed seals it permanently (pre-existing).
- Rescue loss/flee: battle is chained once from the pick; a loss blacks out and
  the flow continues (mirrors Hex); the wild creature does not re-trigger.

## Files being staged (branch feature/region1-truck-phaseAB-20261113, from 91386dae)
- src/world/FullWorldMaps.ts (edits), src/world/WorldEngine.tsx (edits),
  src/lib/doorGate.ts (edits: isExitOpen/exitSealedText),
  tests/exitGate.test.ts (new), tests/region1-rescue.test.ts (new),
  docs/region1-step-i-20261113.md (new). 0 deletions.
