# Champion sequence spec — Hex first, then Mythar final — STAGED ONLY, 2026-10-26

Status: STAGED ONLY. Not wired into the game, not committed, not pushed, no PR.
This file does not edit the fresh-start repo. The work clone's existing dirty
files were left untouched.

## 1. Locked sequence (Mars, 2026-10-26 ~14:15 CDT)

Order is locked. Nothing below reorders it, and nothing here resolves anything
Mars left open beyond this sequence.

1. Elite Four, seat 1 — Umi — Water
2. Elite Four, seat 2 — Gin — Chrome
3. Elite Four, seat 3 — Hono — Flame
4. Elite Four, seat 4 — Yoru — Umbral
5. Champion, first — Hex (the rival, lane team — see §3, final confirmation open)
6. Final — Mythar, creature #331, Arceus-like final in scale/role only
   (comparison phrase from Mars's task; no Pokemon character is shipped here)

Gating: the four Elite seats run in order with no skipping, as in the existing
dojo/elite system. Hex unlocks only after seat 4 (Yoru) is beaten. Mythar
unlocks only after Hex is beaten. Losing to Hex returns the player to before
Hex (Mythar stays locked). Losing to Mythar returns the player to before
Mythar (Hex does not need to be re-beaten — flagged as the staged rule;
Mars can change this to a full re-run, it is NOT decided here beyond the
staged default, see open items).

## 2. Elite Four teams (lane file, carried forward — NOT Mars-reconfirmed here)

Source: human-characters lane file `CANON-FILL-2026-10-26.md` §2, which
itself cites the lane trainer-teams file (themes / teams / order / rewards).
Names Umi / Gin / Hono / Yoru are as given in this task. Team creature IDs
are Mochiichao roster IDs, not Pokemon species.

| Seat | Trainer | Theme | Team (roster ID @ level) | Reward |
|------|---------|-------|--------------------------|--------|
| 1 | Umi | Water | 003 Lv50, 025 Lv50, 028 Lv51 | 5000 |
| 2 | Gin | Chrome | 006 Lv51, 034 Lv51, 023 Lv52 | 5500 |
| 3 | Hono | Flame | 012 Lv52, 046 Lv52, 045 Lv53 | 6000 |
| 4 | Yoru | Umbral | 009 Lv53, 043 Lv53, 028 Lv54 | 6500 |

Elite dialogue: NOT locked. No Elite intro/defeat lines are invented here;
each seat carries a `[DIALOGUE GAP — Mars-only]` slot in the staged module
data, not a finished line.

## 3. Champion Hex — first champion (lane team, final confirmation OPEN)

Source: `TECHNICAL-CALL-SHOW-ME-2026-10-26.md` §2, Source 1 (lane file row
R1-061). Hex is the rival who picked Razorgater at the start.

- Team (lane, pending Mars final confirmation): 006 Lv55, 009 Lv55,
  003 Lv56, 012 Lv56, 021 Lv57, 046 Lv57 — six creatures, Elite AI.
- Reward: 10000.
- Hex intro / defeat dialogue: NOT locked, NOT invented here — slots only.
- What is NOT carried forward: there is no Hex champion fight wired in the
  current game code (only Hex the rival at Lv5 in `FullWorldMaps.ts`); this
  spec stages the fight, it does not claim one exists live.

## 4. Final — Mythar, creature #331

Locked facts (this task + prior locked canon):

- Mythar IS creature #331. It is not a separate human character named Mythar.
  The older game-code entry that had a human "Champion — MYTHAR" standing
  alone with a single AquariiOS 003 Lv65 and the move "Mythic Pulse" is
  superseded by this locked sequence: that entry's shape (one human, one
  003) is NOT Mythar's final fight. The "Mythic Pulse" move is NOT
  transferred to #331 here — it was attached to 003 in that old entry.
- Mythar appears after Hex, speaks the locked line below, transforms
  human <-> mochi (creature) form, and battles.
- Mythar's locked line, verbatim as Mars gave it (this line is Mars's own,
  not Pokemon dialogue):

  > "I am Mythar. The end of all challengers."

  This is the ONLY verbatim dialogue line locked in this slice. Every other
  line in the staged module is marked DRAFT.

- Battle shape, staged: the opponent battler IS Mythar #331 itself (the
  creature form is the battler; the human form is the speaking form).
  Level, full move list, and reward for the Mythar fight are OPEN (see §6) —
  they are not copied from the old 003 Lv65 entry and not copied from the
  separate Region 5 Grand Champion entry (331 Lv100 + five Lv100 creatures,
  reward 20000), which is a different, later fight and is NOT decided here.
- Form behaviour (full rules in `mythar-midbattle-dialogue-swap.ts`):
  appears in human form for the intro line, transforms to mochi form for
  battle, and during BOTH dialogue and battle the battle sprite changes
  back and forth human <-> mochi — mid-battle dialogue pauses the fight,
  swaps the sprite to human form, shows the line, swaps back to mochi
  form, and only then resumes the fight. See §5 for the swap-back rules.

## 5. Mid-battle dialogue + sprite-swap rules (summary; module is normative)

- Triggers are data, checked at safe points only: after damage resolution /
  at a turn boundary, never in the middle of a move animation. Each trigger
  fires once per battle.
- Staged Mythar triggers (text DRAFT, trigger points staged):
  T1 first time Mythar's HP falls to ≤75%, T2 ≤50%, T3 ≤25%,
  T4 on Mythar's defeat (return to human form for the defeat line).
  A player-creature-faint trigger slot exists in the module but is NOT
  enabled for Mythar in this slice (open — Mars decides whether Mythar
  speaks when the player loses a creature).
- Swap-back rules (all enforced by the module, all validated):
  1. A swap to human form for dialogue ALWAYS swaps back to mochi form
     before the next move resolves.
  2. No turn ever ends in human form while the battle is still live.
  3. Sprite swap is visual only: HP, stats, status, and moves persist
     unchanged across every swap. A swap never heals, never resets stats,
     never changes the move list.
  4. If the battle ends while a dialogue box is open, the dialogue closes
     first, then the victory/defeat sequence runs in human form.
  5. On Mythar's defeat the final visible form is human (defeat line),
     then the encounter ends; on the player's defeat the final visible
     form is human (win line slot, DRAFT).
- Dialogue during battle uses the same dialogue-box shape as intro/defeat
  lines (trainer-message slots), extended with a mid-battle trigger table —
  the extension itself is Mochiichao-new; see §7 for exactly which parts
  are pulled patterns and which parts are new.

## 6. Open items — NOT resolved by this slice

- Hex team final confirmation (lane team in §3 vs any Mars change).
- Mythar fight level, move list, and reward.
- Mythar mid-battle line text (triggers staged, text DRAFT) and Hex
  intro/defeat text, and all four Elite dialogue sets.
- Swap timing details: exact frame/beat of the human <-> mochi transform
  animation (flash, ring burst, fade — art/animation decision, not in code
  here), and whether a transform animation also plays on the very first
  intro transform or only on mid-battle swaps (staged default: same
  transform cue every swap; Mars eye-check).
- Mythar human-form face approval (see `MYTHAR-ART-NOTES-2026-10-26.md` —
  human face is DRAFT, not locked).
- Relationship of this Region 1 Mythar final to the separate Region 5
  Grand Champion Mythar entry (same entity returning vs distinct final
  ascent — not decided here; this slice only locks the Region 1 order).
- Whether losing to Mythar re-runs Hex (staged default in §1: no).

## 7. Decomp sources cited (structure / rules / data shapes only)

No Pokemon species, characters, cries, or exact dialogue are shipped.
What was pulled is the SHAPE of each system, then remapped to Mochiichao.

- FireRed/LeafGreen (`pokefirered-leafgreen`, work clone):
  - `src/battle_message.c` + `include/constants/battle_string_ids.h` —
    battle strings are a table indexed by string ID (e.g. trainer
    lose/win text slots), and the battle script pulls a string by ID at
    a script step. Mochiichao adaptation: dialogue lines are data rows
    with an ID, pulled by trigger, not hard-coded in the turn loop.
  - `src/battle_script_commands.c` (battle script command table, incl.
    `Cmd_transformdataexecution`) + `src/battle_anim_mons.c`
    (`GetBattlerSpriteCoord`, `transformSpecies` field) — the displayed
    sprite can differ from the underlying party entry: when
    `transformSpecies` is set, sprite coordinates are computed from the
    transformed species while the party data itself is untouched.
    Mochiichao adaptation: Mythar's form is a display-form override on
    the battler; HP/stats/moves live on the battler, not on the form.
  - `src/data/trainers.h` (`gTrainers[]`: trainer class, `trainerPic`,
    party, AI flags) + `src/data/trainer_parties.h` — a trainer record
    separates the trainer's portrait (`trainerPic`) from the party's
    creatures. Mochiichao adaptation: Mythar's human form is the
    portrait/speaking form, the mochi form is the battler — two display
    forms on one encounter record, not two trainers.
  - `src/battle_anim_mons.c` Castform form tables (`gCastformFrontSpriteCoords`,
    per-form size / Y offset) — one creature, several display forms, each
    with its own sprite geometry. Mochiichao adaptation: human and mochi
    forms each carry their own sprite geometry slot (see art notes).
- HeartGold/SoulSilver (`pokeheartgold`):
  - `include/constants/trainers.h` — trainer message slots `TRMSG_INTRO`
    (0), `TRMSG_LOSE` (1), `TRMSG_AFTER` (2), plus double-battle slots.
    Mochiichao adaptation: intro / lose / after slots, PLUS a new
    mid-battle slot family (`MIDBATTLE_HP_75/50/25`, `MIDBATTLE_DEFEAT`)
    that the original slot set does not have — that extension is new.
  - `src/scrcmd_battle.c` (`ScrCmd_TrainerBattle`, `ScrCmd_GetTrainerMsgParams`) —
    a trainer battle is started by a script command that carries the
    trainer number and message parameters; the battle system and the
    field script hand off through that command. Mochiichao adaptation:
    mid-battle dialogue is a queued command to the battle loop, not a
    second battle start.
  - `src/battle/battle_controller.c`, `src/battle/battle_system.c` —
    battle rendering is controller-driven (a controller owns the sprites
    for a side). Mochiichao adaptation: the swap function re-points the
    opponent side's displayed sprite; it does not rebuild the battler.
- Black 2/White 2 (`pokebw2`):
  - `include/constants/trainer_messages.h` — `TRMSG_START` (0),
    `TRMSG_LOSE` (1), `TRMSG_WIN` (8). Same slot lesson as HeartGold,
    with a separate win slot. Mochiichao adaptation: same three slots
    for Hex/Elite, plus the new mid-battle family for Mythar.
  - `res/trainers/data/*.json` (e.g. `ace_trainer_angi.json`) — trainer
    records as data: class, battle style, AI flags, party entries each
    with species + form + level, and a `messages` array typed by slot.
    Mochiichao adaptation: the staged sequence + module data follow this
    data-first shape (party entries + typed message rows).
  - `src/ov012/burmy_form.c` (`burmyTransform`, `PokeParty_ChangeForme`) —
    form is a mutable field on the party entry, changed by a function
    call in response to a condition (there, terrain after battle), and
    the change is recorded. Mochiichao adaptation: form changes are
    explicit function calls with a recorded reason, never a silent
    reassignment — but Mythar's swaps are mid-battle and reversible,
    where this example is out-of-battle and persistent, so the
    reversibility rule (§5 rule 1–2) is Mochiichao-new.

Plainly stated limit: none of the three decomp sets contains a generic
mid-battle HP-threshold dialogue table for a trainer. The standard
Pokemon pattern in these files is intro / lose / after (and win) slots
plus scripted battle commands and form overrides. The mid-battle trigger
table in the staged module is therefore an ADAPTATION built from those
patterns, not a copied Pokemon system, and it is labelled as such wherever
it appears.
