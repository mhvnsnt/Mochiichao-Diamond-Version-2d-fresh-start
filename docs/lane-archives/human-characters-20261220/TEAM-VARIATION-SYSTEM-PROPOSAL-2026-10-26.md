# Team Variation System — PROPOSAL, show-first, NOT canon, NOT wired, NOT in the repo
## Date: 2026-10-26. Authority: Mars team-delegation rule, 2026-10-26 ~12:29 CDT.
## Mars's rule, verbatim in effect
Mars will NOT pick exact full teams per fight or per human character going forward. Muse CHOOSES teams, within locked canon, and makes them vary so not every player gets the exact same team every time. This applies to Jax AND to other characters going forward. Mars approves or vetoes the SYSTEM and the resulting teams at eye-check; he does not hand-pick slots.

## 1. Pokemon-first research (decomp files first, then community pattern)
### What the decomp files actually show
- **Story trainers: fixed party tables.** FireRed `src/data/trainers.h` + `trainer_parties.h` pattern (and the extracted JSONs in this work clone: HeartGold 738 trainers / 1,776 party members, Black 2 814 trainers / 1,808 party members, both 0 unresolved party species) list, per trainer: name, trainer class, picture, party as an ordered list of {species, level, items, moves, AI flags}. A story trainer's team is data, not a dice roll at battle time.
- **Rivals: multiple fixed entries, one per story point.** FireRed has distinct rival classes/entries for early vs late (`TRAINER_CLASS_RIVAL_EARLY`, `TRAINER_CLASS_RIVAL_LATE` in `battle_main.c` / `trainer_class_lookups.h`), and `FACILITY_CLASS_RIVAL_EARLY / RIVAL_LATE / CHAMPION_RIVAL` mappings. The Pokemon way to show a rival growing is NOT to randomise one entry — it is to ship a new fixed entry at each story point, with evolved mainstays carried forward.
- **Variation precedent: facilities.** Pokemon's Battle Tower / Battle Frontier use facility classes (`FACILITY_CLASS_*` in FireRed's `trainer_class_lookups.h`) and pool-drawn teams instead of story-fixed teams. That is the only Pokemon-native precedent for "different teams per player": a bounded pool, drawn per run, under a class/theme constraint. This proposal puts that facility idea INSIDE a story trainer, with guardrails, so story trainers keep their identity (mainstays) while pool slots vary.
- **What this proposal does NOT do:** it does not randomise a trainer's whole team, does not randomise levels across a difficulty ramp, and does not re-roll a team mid-playthrough. All three would break the Pokemon data shape and the difficulty curve.

### Community / open-source pattern (second source, after decomp)
Seeded RNG per save file is the standard community answer to "same player, same team; different players, different teams": hash a stable seed (save ID + trainer ID + fight point), feed a small deterministic PRNG (xorshift / splitmix style, any deterministic generator — the exact algorithm is an implementation choice, not canon), draw pool slots without replacement, and STORE the resolved team in the save. Storing it is what makes the team stable for that playthrough: replays, retries, and rematches see the same team the player first met, exactly like a fixed Pokemon party, while a new game draws a new team.

## 2. The proposed Mochiichao system (concrete, countable)
### Data shape (one definition per trainer, per fight point — NOT one team)
```
trainerTeamDef {
  trainerId,              // e.g. "jax"
  fightPoint,             // "first" | "mid" | "last" | a story key
  mainstays: [           // ALWAYS present, NEVER drawn, NEVER swapped out
    { species, stageRule }  // stageRule = evolution stage locked to this fight point
  ],
  poolSlots: [           // variable slots, drawn from the pool below
    { count, pool, level } // level fixed per fight point (see §3)
  ],
  pool: [speciesId, ...], // ONLY species inside this trainer's locked theme/type pool
  fallbackTeam: [...]     // full fixed team, used ONLY if the pool is exhausted
}
resolvedTeam (stored in save, once, at first meeting of that fight point) {
  trainerId, fightPoint, seed, party: [{species, level}, ...]
}
```

### Rules — 8 rules, all of them binding on any team this system produces
1. **Mainstays are fixed.** A trainer's locked mainstays appear in every variant, at the evolution stage that fight point requires. For Jax: Wispkin-line and Razorgater-line, always.
2. **Pool slots are drawn, not invented.** A pool slot may only draw from that trainer's locked theme/type pool (Jax: Umbral = dark/ghost analogue + Chrome = metal/steel analogue; see the mapping note in §5). No off-theme species ever enters a pool slot.
3. **No duplicates, no same-line doubles.** A resolved team never contains the same species twice, and never contains two stages of the same evolution line, except the mainstay line itself (which appears once, at its current stage).
4. **Levels are fixed per fight point; species vary.** Difficulty ramp is protected by fixing levels at each fight point (Jax first ~13–15, mid ~29–31, last ~44–47). Variation is WHICH pool species appear, not how strong they are. A ±0 level rule is the default; a ±1 level jitter is NOT used unless Mars approves it, because it would let two players face different difficulty at the same story point.
5. **Seed = save + trainer + fight point.** Seed input is exactly `(saveFileId, trainerId, fightPoint)`. Same save, same team, every time. New game, new save ID, new draw. No daily seed, no time-of-day seed, no re-roll on retry.
6. **Resolve once, store in the save.** The first time the player meets that trainer at that fight point, the system draws, stores the resolved party in the save, and never redraws it for that save. Losing and retrying does NOT reroll. This is what keeps it fair and Pokemon-like.
7. **Pool exhaustion falls back, never crashes.** If a pool has fewer eligible species than slots (after rules 2–3), the system uses the trainer's documented fallbackTeam for the missing slots, in order. The fallback team is itself inside the locked theme pool.
8. **Mars approves the system, not the slots.** The eye-check for any character's teams is: mainstays correct? Pool inside locked theme? Levels on the ramp? Team size right for the story point? If yes, the variants ship. Mars does not need to approve each drawn variant individually — but he may veto any single species from a pool at any time, and that species is removed from all future draws.

### Worked example of the seed flow (no code shipped, shape only)
1. New game creates save ID, say `save-7f3a`.
2. Player meets Jax, first fight. Seed = hash(`save-7f3a` + `jax` + `first`).
3. PRNG from that seed draws 1 pool species from Jax's first-fight pool, excluding mainstay species and their lines.
4. Resolved team (Wispkin, Razorgater, drawn pool species) is stored in the save.
5. Player loses, retries: stored team is loaded, NOT redrawn. Player starts a new game: new save ID, new draw, possibly a different pool species — same mainstays, same levels, same story.

## 3. Level and size ramp (Jax as the template; same shape for other rivals)
| Fight point | Team size | Mainstay stages | Pool slots | Level band |
|---|---|---|---|---|
| First (early Region 1) | 3 | Wispkin, Razorgater | 1 | 13–15 |
| Mid (mid-story) | 4 | Duskfiend, Chromejaww | 2 | 29–31 |
| Last (late story) | 6 | Duskfiend, Reaperdile | 4 | 44–47 |

Team size grows with the story, like a rival's fixed entries grow. Levels never overlap between fight points, so a later fight is always harder.

## 4. What this system covers, and what it does NOT cover
- **Covers:** Jax (first/mid/last, see JAX-FIGHT-TEAMS-PROPOSAL-2026-10-26.md), Dojo leaders 3–7, Elite Four, Syndicate admins (once named), Hacker grunts (pool only, no mainstays required), and any future human character with a locked theme pool. Cowboy is EXCLUDED: his revised party is locked (Pupbble→Terradog mid-fight, Floatcalf, Sproutle, Quakehound, Dreadtoise, AquariiOS) and is not varied.
- **Does NOT cover:** names, dialogue, themes, badges, sheets, or art. Those are still Mars-only or locked-canon decisions. This system only answers "which species, at which level, in which slots."
- **Does NOT change:** Mysterious Figure / Jax transformation, Luigi's pool (hundreds/thousands in canon, data not yet built), or the mid-fight evolution system (Pupbble→Terradog mid-fight, cancellable). A mid-fight evolution is a battle mechanic; this system is a team-selection mechanic. They compose: a mainstay can be a mid-fight evolver, and its post-evolution form is still the mainstay.

## 5. Mapping note — Jax's "ghost / poison / metal" in Mochiichao elements (OPEN, do not invent)
The Mochiichao roster in `global_roster.json` has NO Ghost element and NO Poison element. Mapping Mars's words to roster elements, for pool purposes only, is:
- **Metal / steel → Chrome.** Solid: Razorgater, Chromejaww, Reaperdile, Gearkid, Mechapion, Gorokappa, Pebblefist, Cragarm, Terrapod, Finblade, Megalochrome, and all Chrome-second-element creatures.
- **Dark / ghost → Umbral.** Solid: Wispkin, Duskfiend, Duneclaw, Oblivirex, Inklet, Toxitacle, Krakenox (all Umbral or Umbral-second).
- **Poison → NO element; name-based only.** Toxitacle (Aqua/Umbral, name = toxic) is the only roster creature whose name reads as poison. It is included in Jax's pool as a poison-flavoured pick, flagged as name-based, NOT element-based. If Mars wants a true Poison element or a different poison creature, that is a roster decision, not a team-system decision.
- **Excluded from Jax's pool:** Mythar #331, starters' final forms outside his theme (AquariiOS, Yogiferno — those belong to other characters' stories), and any species outside Umbral/Chrome.

## 6. Counts
- System rules: 8/8 defined.
- Fight points in the template: 3 (first, mid, last).
- Jax variants built under it: 6 (2 per fight point, see companion file).
- Characters this system unblocks for team choice: all future human characters with a locked theme pool (Dojo 3–7: 5, Elite Four: 4, Syndicate admins: 10, plus Jax: 1 = 20 characters whose teams Muse can now choose without Mars hand-picking slots).
- Still Mars-only after this system: see §7 below and the companion report — team choice is removed from Mars's list; names, dialogue, identities, placements, and approvals are not.

## 7. What is still Mars-only AFTER team delegation (team picking removed)
- Dojo leaders 3–7: names + dialogue (5 characters; themes/badges/teams now Muse-chosen under this system).
- Elite Four: names + dialogue + Champion-after-Elite conflict (Hex vs Mythar).
- Syndicate admins: structure pick (2×5 regions / 2×4+2 roving / 5 pairs) + names + themes + dialogue + placements (10 characters; teams now Muse-chosen).
- Jax: dialogue lines in his locked voice (sinister comedic relief, actually competent/evil); Jax sheet/art; approval or veto of this system and of the Jax variants.
- Hacker decoy reveal timing: when the Mysterious Figure→Jax step-out is revealed as Luigi-behind-Jax (mechanic locked, timing open).
- Named nurse: final name (Faye vs Jen vs Ada; Joy excluded) + locations + team-or-no-team.
- Dojo 8 team: Candidate A (single Oblivirex Lv48) vs Candidate B (Final Fragment team 046/003/002/028) vs a third team.
- Cowboy: levels + move lists for the locked revised party (species locked).
- Representation: names + roles + team for the cool named hard-worker; names + roles for Vitiligo and non-binary characters; fourth (gay/lesbian) specification.
- Player presets E–H identities (4) + parent options P1–P4 identities (4).
- Menu meta audit: approval of the 43-string remove/replace list (MENU-META-AUDIT-2026-10-26.md).
- Falk: DONE (name, Aero, Wind Fragment, dialogue, team 019/020/021 all locked). No further Falk decision owed.

## Update 2026-10-26 ~12:34 CDT — LOCKED BY MARS
Fixed teams are the DEFAULT (Pokemon-style, same team for every player). Randomized/varied teams are an OPTION in game settings/options, NOT default. This proposal is now the randomized-mode design, not the default story mode. Story mode = fixed teams, chosen by Muse within locked canon, show-first.
