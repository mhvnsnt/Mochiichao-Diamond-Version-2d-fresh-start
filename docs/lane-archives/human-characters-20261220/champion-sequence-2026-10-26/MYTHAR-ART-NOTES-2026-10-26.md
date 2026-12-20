# Mythar art notes — human form + mochi form — STAGED ONLY, 2026-10-26

Status: STAGED ONLY. No art generated in this slice, no prompt sent to any
generator, no repo edits. This is notes + a prompt template for later,
after Mars eye-checks the human-form draft.

Likeness rule (standing, 2026-10-26): NEVER put a character's name in a
generation prompt. Reference image first, then visible attributes only,
in order. Mythar is a Mochiichao creature — no Pokemon character name
appears in any prompt below, and no Pokemon character is referenced as
a look-alike.

## 1. Mochi form — LOCKED look (not invented here)

Source: goal-file asset manifest `asset-manifests-starters-and-final.json`,
entry id "331", status SPEC (described, not yet a sprite). Copied as
attributes, not re-imagined:

- Silhouette: majestic, quadrupedal feline/griffin, regal upright posture.
- Body: opalescent pearl #f0eee4; fur acts like a prism — as the camera
  moves, fur shimmers through every colour of the rainbow (iridescent
  shader).
- Wings: six magnificent, overlapping wings resembling stained glass
  rather than feathers.
- Tail: long, elegant, ending in a glowing four-pointed star.
- Orbiting elements: three floating, perfectly geometric rings (torus)
  of golden light, slowly orbiting the body on different axes.
- Grounding: never touches the ground (always hovering).
- Roar VFX/audio cue: on roaring, all sound effects temporarily mute and
  a ringing, harmonic chime plays.
- Element: Mythic. Concept line from the manifest: "Ancient, ethereal
  guardian beast carved from the cosmos itself. First true legendary of
  the Mochiiverse."

Blocker, stated plainly: the mochi form is SPEC only — no approved mochi
sprite exists yet. Per the likeness rule, human-form generation should
start from an approved reference image, so human-form generation is
gated on the mochi sprite (or on Mars approving a human-form reference
first). This slice generates nothing and does not work around that gate.

## 2. Human form — DRAFT ONLY, needs Mars eye-check (face NOT locked)

Nothing in this section is locked. No human face for Mythar has been
approved by Mars, and no face is described here as final. The draft below
is a proposal to show Mars, built only by echoing the locked mochi-form
attributes (pearl, gold rings, star, stained-glass colour) into human
attire — it does not invent a backstory, age, or identity for the human
form, and it does not claim Mars approved any of it.

DRAFT attributes, in likeness-rule order (face, skin, hair, eyes, attire,
props, pose — face left deliberately generic pending Mars):

- Stature/posture: tall, upright, regal, still bearing, feet not quite
  touching the ground in the battle sprite (hover echo of the mochi form).
- Skin: pale pearl tone echoing #f0eee4, with a faint iridescent sheen
  (shader note, not a skin-tone claim about any real person).
- Hair: long, pale pearl-white, worn loose and upright, no tied style
  locked.
- Eyes: calm, luminous, gold — colour only; eye shape / face structure:
  NOT specified here, Mars eye-check required before any generation.
- Attire: long, flowing pearl-white robe/coat with stained-glass colour
  panels (the six-wing colour echo) at the shoulders/back; gold trim.
- Props: three thin gold rings worn as bracelets/armlets, echoing the
  three orbiting golden rings; one small four-pointed star emblem at
  the chest/brow.
- Pose (battle sprite): standing, arms slightly open, rings visible;
  speaking pose is the same figure, head slightly raised (dialogue form).
- What the human form is NOT: not a separate human character, not a
  trainer with a party — it is Mythar #331 in speaking form. The sprite
  swap (human <-> mochi) is the same entity changing display form.

## 3. Sprite-swap art requirements (both forms, per form)

Each form needs its own sprite geometry slot (FireRed Castform-form-table
pattern: one creature, per-form size / Y offset):

| Slot | Form | Geometry note (staged, not measured art) |
|------|------|------------------------------------------|
| A | Human, dialogue | Full-body standing figure, dialogue-box height reserved below |
| B | Human, battle | Same figure, battle-side position (opponent side) |
| C | Mochi, battle | Hovering quadruped, Y offset above ground line (never grounded) |
| D | Transform cue | Shared transition frame(s): gold-ring burst / flash — timing OPEN (see spec §6) |

Swap art rule: the two forms must read as the same entity — pearl palette,
gold rings, and star motif present in both. If a generated human form
loses the pearl/gold/star echoes, it fails the swap read and is rejected
in review, even if it looks good alone.

## 4. Generation prompt template — attributes only, NO name

DO NOT run this until Mars eye-checks §2 AND the mochi reference gate in
§1 is cleared. When run, start from the approved reference image first,
then use only the attribute text below. Never add a name, a franchise,
or a famous character to the prompt.

> Reference image first. Then, visible attributes only: tall upright
> figure, pale pearl skin with faint iridescent sheen, long pale
> pearl-white hair worn loose, luminous gold eyes, long flowing
> pearl-white robe with stained-glass coloured panels at the
> shoulders, gold trim, three thin gold ring bracelets on the arms,
> small four-pointed star emblem at the chest, standing pose with arms
> slightly open, hovering just above the ground, calm regal bearing.
> Framing/style (separate from identity): full-body battle sprite,
> plain background, clean silhouette, game-sprite style matching the
> approved mochi-form reference.

Nameplates are added by the UI layer after likeness approval, never by
the generator (standing likeness rule).

## 5. Open art items

- Human-form face approval: 0/1 — Mars eye-check required; face
  deliberately unspecified above.
- Mochi-form sprite approval: 0/1 — SPEC only, no sprite yet.
- Transform-cue timing/frames: 0/1 — animation decision open.
- Human-form back / overworld / portrait sheets: 0/3 — not staged here;
  battle + dialogue forms only in this slice.
