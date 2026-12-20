# Three-quarter batch — 2026-10-26 (staged, show-first, NO PR, NO repo merge)

Producer order step 1: finish approved characters. This batch closes the
three-quarter list except racing, which failed at the tool (see below).

## Files landed this segment (new filenames, nothing overwritten)
- Logo townsperson, three-quarter v1:
  in-game-sheets/media-generation-threequarter-logo-v1-0-2138d285-026e-489a-b44a-699c7f7a1891.webp
  Eye-check: yellow logo tee, blue + red creature print, blue jeans,
  brown boots, long black ponytail, three-quarter battle pose. PASS as draft.
- Junkyard townsperson, three-quarter v1:
  in-game-sheets/media-generation-threequarter-junkyard-v1-0-825816fc-a0a4-47e1-aa08-2e02e009c62f.webp
  Eye-check: patched denim jacket, orange shirt, gear belt buckle, patched
  trousers, worn boots, grey hair/beard, three-quarter battle pose. PASS as draft.
- Castagnoli, rose version, three-quarter v1 (NO name in prompt):
  in-game-sheets/media-generation-threequarter-castagnoli-rose-v-0-284f973f-7d4e-44e5-9423-c6f185c86fff.webp
  Eye-check: dark skin, slicked-back hair, purple eyes, purple patterned
  shirt, gold shoulder panels, high flared collar, tie, grey patterned
  chest, gold M belt, black trousers, tall black boots with gold trim,
  purple rose in hand, three-quarter battle pose. PASS as draft.
  Method: v5 rose reference image first + descriptive attributes only,
  per LIKENESS GENERATION RULE. No name, no franchise reference in prompt.

## Per-batch skin-tone count BEFORE presenting (lane rule)
This batch, 3 sets: 1 dark skin (Castagnoli rose), 1 medium skin
(logo), 1 light skin / older (junkyard). Not all one tone. Balanced.

## Counts, percentage rule
- Three-quarter sets: was 22/26 = 85% done, 4 owed.
- Now: 25/26 = 96% done, 1 owed.
- Owed, 1/26 = 4%: racing three-quarter set ONLY.
- Racing failure, honest: the media tool returned an internal error
  opening the racing kanji v3 reference file for fd-passing, and the
  tool instruction on that failure was do NOT repeat that request,
  including with changed arguments or through another tool. So racing
  was NOT retried in this segment. The reference file itself exists
  on disk at townspeople/media-generation-townsperson-racing-kanji-v3-0-2aa9d623-c6df-4c4f-83ef-6216f17e76b7.webp
  (verified by find/ls after the failure). A later segment, or Mars's
  own generation, must make the racing three-quarter set; do NOT claim
  three-quarters are 100% until that file exists and is eye-checked.
- Step-8 checklist is UNCHANGED by this batch: 116/280 = 41% done,
  164 steps owed. Three-quarter sets are extra, not inside the 8.
  Do NOT count these 3 sets as step-8 progress.

## What is NOT in this batch
- No step-8 walk / battle front-back / portrait / atlas work for
  racing, logo, junkyard, or Castagnoli was done here — those are
  still owed under step 8 for model-only characters.
- No wiring, no PR, no publish. These files are staged in
  human-characters/in-game-sheets/ for Mars's eye-check first.
- No names invented for townspeople. They remain racing / logo /
  junkyard townspeople, no personal names given.
