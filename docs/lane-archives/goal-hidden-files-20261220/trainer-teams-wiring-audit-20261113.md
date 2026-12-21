# Trainer-teams wiring — AUDIT (worker, 2026-11-13 ~04:15 CST)
Main head verified live via API: 7baafb4237e06cd6c05a810a141218eb94a27204 (PR #421 merge).
Open PRs: 12 — none is trainer-teams (312, 58-47 set, all old stage/teardown). Race guard: clear, no other trainer-teams worker/PR.

## Verdict up front
The 2026-10-25 audit premise is STALE. Trainer-teams wiring (step f) is ALREADY DONE on main
except one small verified fix (5 stale status flags). The SPECIES_DB promotion the audit ordered
happened 2026-10-27 (lane f); the resolver + WorldEngine wiring happened 2026-10-27 (PR C).
What remains is NOT a wiring gap: 16 dialogue gaps with NO team data anywhere (filling them =
inventing teams, forbidden), 89 [NAME GAP] rows (names, Mars's call), 147/150 provisional stats
(Mars's numbers owed, flagged statsHeld), AI profiles unconsumed (separate task), Regions 2-5
maps not in FULL_WORLD (separate owed step).

## Counts (all verified against main this run, not quoted from memory)
- SPECIES_DB (src/lib/species.ts, blob 6c69bbec): 49/49 = 100% battle-ready.
  IDs 001-046 complete (0 missing), + 147 Dorowani, + 150 Gabu, + 331 Mythar. 148 does not exist.
  Audit said 12/49 = 24% on 2026-10-25; promotion added the other 37 (34 roster + 147/150/331).
  Source: global_roster.json (47 entries, src/lib/global_roster.json blob 50d5b9f0) — names/baseStats/evolutions match.
- 147 Dorowani stats: 55/55/45/63/45/45 (total 308) — PROVISIONAL Black 2 starter-pattern fill, NOT Mars-approved.
  150 Gabu stats: 65/63/45/45/45/45 (total 308) — same provisional status. Gabu type NORMAL = absence-of-type default, not canon.
- Trainer rows (trainers-region1..5.ts): 265/265 = 100% (76+53+46+43+47). ALL row species exist in SPECIES_DB (0 missing);
  distinct species used = 49/49. Levels 3-100 (min 3, max 100, cap respected). 147/150 appear ONLY in R2-001..R2-004.
- statsHeld: exactly 4 rows (R2-001..R2-004), confirmed by grep; test locks this.
- Resolver (trainer-teams-resolver.ts, blob 52f6b740): live — WorldEngine.tsx (blob 8347b00c) imports it and
  triggerTrainerBattle calls resolveTrainerRow (line 1215). Test (trainer-teams.test.ts, blob 98a9677b) locks:
  265 rows load, 16 single-candidate names resolve, Gale tie-breaks, bosses/NAME GAP never resolve,
  every row converts to buildable map members, region files vs trainerTeams.ts agree except known R1-035 drift
  (Lin 039->040 Dreadtoise, roster-wins override), 17/22 unique map battles wire, 5 keep hand-built boss teams
  (Hex, Krix, Luigi x2, Champion MYTHAR).
- Dialogue team mappings (Regions 2-5 .ink, PR #421): 179/179 distinct team ids exist in the 265 rows (0 missing);
  184 total refs. The 16 TRAINER_GAPS carry NO team id anywhere — only `// trainer GAP:` comments
  (1+5+4+6 = 16 across the 4 .ink files) and team "ROSTER GAP" in the dialogue JSONs. No team data exists
  for them in the 265-row table, the goal file, or the dialogue sources. They stay labelled; filling them
  would invent members/levels. NOTE: dialogue JSON `team` field is "ROSTER GAP" for ALL 62 entries — that
  field is the entry boss-team label, not the mapping; the real mappings live in the .ink knots.
- NAME GAP: 89/265 rows = 34% carry a [NAME GAP] name; 98 occurrences of the string across the 5 region
  files + trainerTeams.ts. Per region: R1 17, R2 22, R3 15, R4 17, R5 18 (= 89). Names NOT done — name gap, not team gap.
- Status counts (real rows, excluding the interface declaration line): R1 KEEP 10 / REPLACE 1 / NEW 65;
  R2 NEW 53, R3 NEW 46, R4 NEW 43, R5 NEW 47 (KEEP 0 in R2-R5 — no maps yet, correct).
- trainerTeams.ts (blob 8654e093, 265 rows) agrees with region files except the locked R1-035 drift.

## The one verified fix this PR ships
5 rows marked NEW whose NPCs ARE in FULL_WORLD live map battles (locked by the map-parity test's
matched-17 list): R1-005 Bug Catcher Mira, R1-006 Woods Walker Tess, R1-010 Miner Cleff,
R1-011 Cave Runner Pike, R1-037 Acolyte Skye. Resolver header (2026-10-27) says: "Status is stale,
not blocking; the resolver ignores status... The data lane can re-mark them KEEP."
Fix: status NEW -> KEEP + display gains the "(KEEP)" suffix per file convention + a note citing the
test. Locked by a new test asserting those 5 ids are KEEP. No team/reward/level/name changes.
After fix: R1 KEEP 15/76 = 20%, NEW 60/76 = 79%, REPLACE 1/76 = 1%.

## Explicitly NOT done in this PR (labelled, never silently decided)
- 16 TRAINER_GAPS (R2-04, R3-03, R3-05, R3-06, R3-08, R3-10, R4-01, R4-03, R4-06, R4-08, R5-02, R5-05,
  R5-08, R5-09, R5-10, R5-16): no team data exists; Mars must supply teams or approve leaving them.
- 147/150 stats: provisional totals 308; Mars's numbers owed; statsHeld flags stay.
- NAME GAP names (89 rows): Mars's call; never invented.
- AI profiles (Novice/Balanced/Type-aware/Defensive/Aggressive/Elite): not consumed by battle yet; separate task.
- FLYING -> "Aero" display gap (6 members): resolver header defers to a display-name pass; not this PR.
- Regions 2-5 maps/NPC wiring: separate owed step; maps do not exist in FULL_WORLD yet.
- No slots 047-146 touched. No Pokemon dialogue/town/character/species names copied. 0 deletions.

## Gate plan
/tmp/ttgate (fresh; /tmp/r25gate reused as pattern only — it holds ink files, not trainer closure).
Closure fetched from main via Contents API: species, trainerTeams, resolver, test, trainers-region1..5,
engine, types, moves, individual, learnsets-loader, encounters, spawnSelector, seasonOverlay,
battlePressure, worldClock, WorldConstants, FullWorldMaps, generated catalogues + learnsets JSON,
data/core encounters/species JSONs. Baseline vitest + tsc --noEmit BEFORE the change, then after.
Full build/lint via CI on the PR (precedent #418). PR left OPEN for parent merge; nothing merged by worker.
