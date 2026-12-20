# Mythar native Mythic move — staged candidate, show-first — 2026-10-26

Status: STAGED ONLY. Not in `moves.ts`, not in any PR, not wired, not a replacement.
The picked Mythar four (Mind Blast, Dragon Claw, Shadow Pulse, Solar Blast — see
`TEAMS-MYTHAR-PICK-2026-10-26.md`, Lv65, reward 15000) are UNCHANGED by this file.

## Candidate: Origin Verdict

- Type: MYTHIC (native Mythic-typed move — this is what the picked four lack; `moves.ts`
  contains no MYTHIC-type move, which is why the pick file said so plainly).
- Category: Special. Power: 100. Accuracy: 100. PP: 10. Priority: 0.
- Target: selected opponent (single). Secondary: NONE — no condition, no stat change,
  no drain, no heal, no flinch, no crit-stage bonus.
- Flags: Protect, Mirror Move.
- Draft description: "Mythar releases countless shots of prism light at the target.
  Its light follows the form Mythar stands in."
- Name note: Mochiichao name, NOT the Pokemon name. "Verdict" carries the judgment
  meaning without copying the move name; "Origin" carries Mythar's Arceus-like origin
  role. Alternatives, not picks: Final Verdict, Prism Verdict.

## Built 100% from Judgment's structure (Black 2, read-only)

Source file (read, not copied into the repo):
`fresh-start/pokebw2/res/moves/judgment/data.json`.

| Judgment field | Value | Origin Verdict |
|---|---|---|
| name | Judgment | Origin Verdict (new name) |
| description | "The user releases countless shots of light at the target. Its type varies with the kind of Plate the user is holding." | "Mythar releases countless shots of prism light at the target. Its light follows the form Mythar stands in." |
| type field | TYPE_NORMAL (base field only — actual battle type varies by held Plate) | MYTHIC by default (mochi form, no Facet held) |
| quality | MOVE_QUALITY_DAMAGE | damage only |
| category | MOVE_CATEGORY_SPECIAL | Special |
| power / accuracy / pp / priority | 100 / 100 / 10 / 0 | 100 / 100 / 10 / 0, identical |
| hits | min 0, max 0 (single hit) | single hit |
| inflicts | CONDITION_NONE, chance 0 | none |
| crit_stage / flinch / drain / heal | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| effect | BATTLE_EFFECT_JUDGEMENT | FORM_TYPE (proposed token — must be defined at wiring; no Pokemon effect name is reused) |
| stat_changes | [] | [] |
| flags | PROTECT, MIRROR_MOVE | Protect, Mirror Move |
| target | MOVE_TARGET_SELECTED | selected opponent |

## Plate -> Mythar mapping (the mechanism, not just the numbers)

- Pokemon element: a held Plate selects Judgment's battle type; without a Plate the
  base Normal field applies.
- Mochiichao replacement: Mythar's current form (human <-> mochi — champion-sequence
  spec: human form speaks, mochi form battles, sprite swaps back and forth mid-battle,
  `mythar-midbattle-dialogue-swap.ts`, BattleForm human|mochi) plus a future held
  Facet item selects Origin Verdict's battle type. Default (mochi form, no Facet):
  MYTHIC.
- Why this mapping: Judgment's whole point is that one move changes with what the user
  holds/stands as, and Mythar's whole fight is that one creature changes form
  mid-battle. A fixed Mythic type would copy the numbers but drop the mechanism.
- Honest gap: the Facet item list does NOT exist in game data yet, so no Facet list
  is claimed here, and the battle-code type lookup is NOT made in this candidate
  file. The variable mechanism is staged as a lookup (form/Facet -> type); wiring
  must build it. HAVE: the form-swap system. NEED TO MAKE: Facet list (if any) +
  type lookup.

## `moves.ts`-format-ready line (proposed tokens only)

```
ORIGIN_VERDICT: { name:"Origin Verdict", type:"MYTHIC", cat:"Special", bp:100, acc:100, pp:10, pri:0, effect:"FORM_TYPE", effectChance:0, anim:"ORIGIN_VERDICT", desc:"Countless shots of prism light. Its light follows the form Mythar stands in." }
```

`effect:"FORM_TYPE"` and `anim:"ORIGIN_VERDICT"` are PROPOSED tokens, not existing
`moves.ts` tokens. Wiring must define them; never silently reuse a Pokemon effect name.

## Replacement suggestion — show-first, NOT decided

If Mars approves Origin Verdict, the natural slot to discuss is Dragon Claw: it is
the only Physical move on a Special-leaning origin creature and the least
thematically tied to Mythar (mind, void, charged celestial light are the other
three). That is a suggestion for Mars's eye-check, NOT a replacement — no slot is
changed by this file. A replacement happens only by a new dated file naming the slot.

## Eye-check owed (Mars)

1. Name: Origin Verdict vs Final Verdict vs Prism Verdict.
2. Type rule: form/Facet lookup vs fixed Mythic.
3. Replacement slot: if any, which of the four picked moves it takes, or whether
   Mythar keeps four picked moves and this stays a staged candidate.

JSON twin: `mythar-mythic-move-candidate-2026-10-26.json` (same directory).
