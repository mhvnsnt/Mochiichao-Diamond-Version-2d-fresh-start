# Dialogue system + show-first drafts -- DRAFT / SHOW-FIRST ONLY -- 2026-10-26

Status: STAGED ONLY. Not in the repo, not committed, not pushed, no PR,
not wired to the game, not live, not locked canon. Every line below is
a DRAFT for Mars to approve, cut, or rewrite line by line.

Correction applied in full: Dojo 5 Umbral leader is PHANTOM, Japanese
samurai oni wearing a Japanese oni mask. The superseded name does not
appear anywhere in this folder. Kenji confirmed for Dojo 4. All other
locked names stand: Tetsu, Shizuku, Homura, Umi, Gin, Hono, Yoru,
plus Iwao (rock mould, placement open, no dialogue slot yet).

## System (structure/rules/data shapes only, from Pokemon decomp files)

Source structure, no copied lines, names, or dialogue:
- FireRed FLAG_BADGE01_GET through FLAG_BADGE08_GET + NUM_BADGES 8
  (include/constants/flags.h): 8 badge flags, one per dojo.
- Black 2 trainer record shape {class, battle_style, items, ai_flags,
  heals, money, reward, party[], messages[]} rebuilt with Mochiichao
  field names.
- Approved Falk pattern as tone model only: intro, about-to-win beat,
  defeat, after with a next-stop pointer. No Falk lines are copied.

Rules wired into dialogue-system.ts:
- Speech order: intro, aboutToWin, defeat, after.
- About-to-win trigger: player down to last creature, leader still has
  2 or more standing, battle not over.
- Badge handover gate: dojo leaders only, only on defeat, only once.
  Elites never grant a fragment and never set a badge flag.
- Dojo gating: dojo N needs dojo N-1 defeated. Elite Four needs all 8
  dojos, seats run 1 to 4 with no skipping. Victory Route needs dojo 8.
- Re-talking after defeat replays after-lines only, never a second badge.
- Spoken-line rules: no em dashes (pauses use ... only), no code or
  meta annotations inside a spoken line, no Pokemon character, species,
  or town names, no copied Pokemon dialogue.

## Draft counts (percentage rule: item, X% done, with count)

- Draft speeches: 36/36 = 100% (9 characters x 4 slots)
- Draft lines: 81 total (9 per character: intro 3, aboutToWin 2,
  defeat 2, after 2)
- Per character, drafts 4/4 speeches = 100%:
  - Tetsu (Dojo 3 Chrome, Neon City, Neon Fragment): 4/4
  - Kenji (Dojo 4 Strike, Market City, Strike Fragment): 4/4
  - Phantom (Dojo 5 Umbral, Central City, Umbral Fragment): 4/4
  - Shizuku (Dojo 6 Water, Harbor City, Water Fragment): 4/4
  - Homura (Dojo 7 Flame, Ember Island, Flame Fragment): 4/4
  - Umi (Elite 1 Water, Plateau): 4/4
  - Gin (Elite 2 Chrome, Plateau): 4/4
  - Hono (Elite 3 Flame, Plateau): 4/4
  - Yoru (Elite 4 Umbral, Plateau): 4/4
- Locked canon dialogue: 0/36 = 0%. Nothing here is canon until Mars
  approves lines. Falk (Dojo 2) stays separately approved and is not
  redrafted here. Lin (Dojo 1) is not redrafted here.
- System module + validator: staged 2/2 files, validation PASS
  (see below). Live wiring: 0%, blocked on Mars line approval + PR gate.

## Validation results (run 2026-10-26)

- node validate-dialogue.mjs: ALL CHECKS PASS. Leaders 9/9, speeches
  36/36, lines 81, open slots noted 8, zero em/en dashes in spoken
  lines, zero code/meta annotations in spoken lines, dojo fragment +
  badge flag present for all 5 dojos, elites carry neither.
- tsc --noEmit --strict on dialogue-system.ts: clean, exit 0.
- Superseded-name grep on this folder: 0 matches.
- Em dash grep on dialogue-drafts.json: 0 matches.

## Open slots (noted only, no lines invented)

- Jax dialogue: Mars-only, slot open.
- Syndicate admin dialogue: 10 admins locked count, names/themes/
  teams/dialogue awaiting Mars, slot open.
- Nurse dialogue: Mars-only named nurse slot, slot open.
- Representation dialogue: Mars-only first representation pick, slot open.
- Iwao: placement open, no dojo slot, no lines until Mars places him.
- Dojo 8 boss: two-branch reveal dialogue already locked in canon,
  not redrafted here.
- Champion after Elite: CONFLICT UNRESOLVED, not resolved here.
  Yoru's after-lines point only at the Plateau road and name nobody.

## What is blocked

- Mars line-by-line approval (approve, cut, or rewrite) for all 36
  draft speeches. Until then, 0% locked.
- Mars decision on Champion after Elite, before any Plateau-final
  dialogue can be written.
- Mars placement for Iwao, before any Iwao dialogue can be written.
- PR gate + game wiring + playtest, after approval. Nothing here has
  been committed, pushed, or merged, and no subagents were spawned.
