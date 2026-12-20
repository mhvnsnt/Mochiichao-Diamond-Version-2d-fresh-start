# Persona reveal — reference-first draft (DRAFT, show-first, NOT wired, NOT PR'd)

Date: 2026-10-26
Reference: `../antagonists/media-generation-media-generation-castagnoli-v5-0-11ebd7b8-c2f3-4f77-b612-951ed3151d85.webp`
  (v5 rose version: dark skin, slicked hair, purple eyes, purple patterned shirt,
  flared collar, tie, gold shoulder panels, grey patterned chest, gold belt,
  black pants/boots, rose in hand)
New mock: `media-generation-persona-reveal-reference-draft-0-e516a5af-c7a8-43ed-a289-a16cfc02cec7.webp`

## What changed vs the failed name-prompt mock
- FAILED mock (media-generation-persona-luigi-mock-0-6b6c9d74-...): prompt used the
  character's NAME. The generator pulled a memorised public character instead —
  a man in a green cap with an L on it. Wrong face, wrong outfit, wrong canon.
  That file is a failed draft only and must NOT be used as the character.
- THIS draft: prompt used NO name at all. The v5 reference image was passed in
  first, and the text described ONLY visual attributes (face, skin, hair, eyes,
  shirt pattern, collar, tie, belt, trousers, rose, pose). No name, no franchise
  references, no green cap anywhere in the prompt.

## Prompt method used (reference + description, no name)
1. Pass the actual reference image as the canvas/reference.
2. Describe the person in visible attributes only, in this order:
   face -> skin -> hair -> eyes -> shirt/pattern -> collar -> tie -> belt ->
   trousers/boots -> prop (rose) -> pose.
3. Describe the framing separately: dark background, purple/teal rim light,
   halftone dots, speed lines, jagged black dialogue card, blank starburst.
4. Nameplate left BLANK on purpose (yellow starburst, no readable name) so no
   name text can pull the wrong character back in. The real nameplate is added
   by the game/UI layer later, after Mars approves the likeness — it is not
   baked into the generated image.

## Honest likeness check vs v5 (checked side by side)
- MATCHES: face and expression, dark skin tone, slicked-back dark hair,
  purple eyes, purple patterned shirt, gold shoulder panels, high flared
  collar with gold trim, necktie, grey patterned chest panel, gold belt
  buckle, black trousers, purple rose held in the right hand, same pose.
- MISSES / LIMITS:
  - Boots are NOT visible — the jagged dialogue card covers the lower legs
    and feet, so the black boots with gold trim cannot be verified in this
    frame. That is a framing choice, not a likeness failure, but it means
    this draft does not prove the full outfit.
  - The background and lighting are new (Persona-mode framing, as intended);
    this is a reframe of v5, not a copy of v5.
  - No facial-embedding score was run — this is a visual eye-check only.
- VERDICT: likeness is a strong match for the visible parts and is ready
  for Mars's eye-check. It is still a DRAFT: do not wire it, do not PR it,
  and do not put a name on it until Mars approves it.

## What still needs Mars's eye-check
1. Is this face/outfit close enough to v5 to be the same character?
2. Is the blank starburst + blank dialogue card the right placeholder, or
   does he want a placeholder word in the starburst?
3. Should a second version show the full body (boots included) with the
   dialogue card lower / smaller, to prove the whole outfit?

## Related, untouched
- The Mysterious Figure mock
  (media-generation-persona-mysterious-figure-mock-0-5c2e35dc-...) was
  APPROVED by Mars as the Persona style proof. It was NOT redone or replaced.
