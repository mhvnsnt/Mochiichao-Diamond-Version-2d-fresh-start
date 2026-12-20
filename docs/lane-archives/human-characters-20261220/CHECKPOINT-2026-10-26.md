# Human Characters Checkpoint — 2026-10-26 ~00:19 CDT

Purpose: so no Human-lane work gets lost if a worker dies, a chat
compacts, or a new agent picks this up. This file is the single
resume point. It names what is DONE, what is OWED, and where every
file lives. It does not decide any Mars-only question.

## Where we are, counted (Pokemon 8-step checklist)

Pokemon per-character checklist, from FireRed/HeartGold structure:
(1) model sheet, (2) world front/back/left/right, (3) walk frames,
(4) battle back (player) / battle front (trainer), (5) portrait icon,
(6) special-action variants only where the character does that thing,
(7) data, (8) 64x64 atlas + JSON manifest.
Three-quarter battle views are an EXTRA Mars rule on top of the 8,
counted separately below, not inside the 8.

Counted 2026-10-26, labelled as a counted estimate (partial steps
counted as done only where the file exists and was eye-checked):
- Characters in scope: 34
- Total steps: 34 x 8 = 272
- Steps done: 115
- Human character art: 115/272 = 42% done, 157 steps owed

Breakdown:
- Players A/B/C/D: A 7/8, B 5/8, C 5/8, D 5/8 = 22/32
- Named canon Hex/Aeon/Mochiko: 7/8, 7/8, 6/8 = 20/24
- Mom variants x4 (Black/East Asian/Latina/White): 4/8 each = 16/32
- Trainers Dojo/Garden/Tech/Shopkeeper: 6/8 each = 24/32
- Antagonists Krix/Syndicate/Liberation: 6/8 each = 18/24
- Townspeople flame/racing/logo/junkyard: 1/8 each = 4/32
- Secondary Ferry/Announcer/PC clerk/Garden Race Official v2: 1/8 each = 4/32
- Lin v2 / Terra Warp A / Hoshino / Cowboy Farmer Kid / Lab Assistant / Hacker grunt: 1/8 each = 6/48
- Champion Mythar (human): 1/8
- Castagnoli: 0/8 — UNVERIFIED, blocked on Mars's canon, not counted as done

Three-quarter battle sets (extra, full size, 4 views each):
Player A done, Hex done (Mars ❤️ 2026-10-26), Aeon done,
Mochiko done = 4 sets. Owed: Dojo, Garden, Tech, Shopkeeper,
Krix, Syndicate, Liberation, Lin, Terra, Hoshino, Cowboy,
Lab Assistant, Ferry, Announcer, PC clerk, Garden Race Official,
Champion Mythar, plus B/C/D player backs in full size and
Liberation full-size front.

## What is DONE and where it lives

Local lane root: ~/workspace/mochiichao-work/human-characters/
- Model sheets: players/, named-canon/, trainers/, antagonists/,
  townspeople/ (see CANON-HUMAN-CHARACTERS.md for approvals)
- Step-8 sheets + atlases: in-game-sheets/
  - Atlases DONE 11/11 for Mom/trainers/antagonists
    (mom-black, mom-east-asian, mom-latina, mom-white,
    dojo-student, garden-keeper, tech-tinkerer, shopkeeper,
    krix, syndicate-grunt, liberation-front) + player A/B/C/D,
    hex, aeon, mochiko atlases.
  - Cutters: cut_atlas.py, cut_atlas_layoutb.py,
    cut_atlas_generic.py (run-detection only, never grid)
- On main via PRs: #15 (batch 1), #18 (Player A swap).
  Atlas batch 11 sent to main chat 2026-10-25 ~23:56 CDT
  (submission 632ee74e) — PR number NOT yet returned, do NOT
  claim merged until main chat reports it.
- Canon rulings that must NOT be re-asked: see
  CANON-HUMAN-CHARACTERS.md and CONVERSATION-LOG-2026-10-25.md.
  Highlights: balanced cast; Krix dreadlocks + gold tooth canon;
  Liberation current = v2; Terra current = Warp A;
  Garden Keeper front current = v2; Shopkeeper portrait current
  = v2 cel; Dojo front current = v2; Mom race varies with player
  pick; Castagnoli UNVERIFIED.

## What is OWED, in order (producer order)

1. Main-chat atlas PR (above) — merge gate, additions only,
   0 deletions, build/lint/validate pass, mergeable CLEAN.
2. Three-quarter sets: Dojo, Garden, Tech, Shopkeeper, then
   Krix, Syndicate, Liberation, then Lin/Terra/Hoshino/Cowboy/
   Lab Assistant/secondary.
3. Step 8 for model-only characters: Hacker grunt, Lin v2,
   Terra Warp A, Hoshino, Cowboy Farmer Kid, Lab Assistant,
   Ferry Captain, Arena Announcer, PC Clerk, Garden Race
   Official v2, Champion Mythar, townspeople x4 — walk, battle
   front/back, portrait, atlas each.
4. Battle-pack gaps: B and C full-size backs, Liberation
   full-size front, Hex/Aeon/Mochiko battle backs wiring.
5. Main-chat wiring: B/C/D/Hex/Aeon/Mochiko swaps, battle
   front/back wiring, TWO separate proportion Options
   (World Full/Chibi default Chibi; Battle Full/Chibi
   default Full Size), clothing-system slot wiring.
6. Playtest on a published build, cut/fix what fails, THEN
   new gap characters only.
7. BLOCKED, Mars only: Castagnoli canon; Mom parents-race
   selector; Hoshino party proposal; Cowboy party + name;
   Champion Mythar capsule fox; non-binary and
   disabled/prosthetic representation (do NOT invent).

## Addendum 2026-10-26 ~09:38 CDT — counted after Castagnoli + representation locks

- Three-quarter sets: 22/26 character sets done. Done since 00:19:
  Dojo, Garden, Tech, Shopkeeper, Krix, Syndicate, Liberation, Lin,
  Terra, Hoshino, Cowboy, Lab Assistant, Ferry, Announcer, PC Clerk,
  Garden Race Official, Champion Mythar, flame tee. Flame hoodie is a
  second version of flame, not a new set. Owed: racing, logo,
  junkyard, Castagnoli (rose default).
- Castagnoli: now 1/8 (model sheet v5 rose default, v4 staff variant
  dramatic-only), faction locked: former Syndicate boss, now on his
  island. Team in files: #009 Oblivirex Lv48, reward 5000, badge
  Island Key. Party expansion still needs Mars's word.
- Step-8 total, updated estimate: 116/280 = 41% done, 164 steps owed
  (35 characters x 8, Castagnoli at 1/8, all other step counts as at
  00:19). Three-quarter work is extra, not inside the 8.
- Merged since 00:19 checkpoint: atlas batch #100, checkpoint #97,
  atlas wiring #123. Representation canon locked and written to
  REPRESENTATION-CANON.md, staged, not PR'd/merged yet.
- Still Mars-only: Hoshino party yes/no, Cowboy party + name,
  Dojo 2-8 leaders, Syndicate Dojo 8 boss name, new player presets
  if any, first representation character pick.

## How to resume after a loss

1. Read this file first, then CANON-HUMAN-CHARACTERS.md,
   CONVERSATION-LOG-2026-10-25.md, and the three batch logs
   in in-game-sheets/ (MOM/TRAINERS/ANTAGONISTS).
2. Verify on-disk files before re-generating anything — a
   daemon restart does NOT delete files, only workers.
3. Never overwrite a file Mars has seen; new version =
   new filename. Never assume a regular grid in a walk sheet.
4. Never hand-edit images. No new likeness for a character
   that already has one. Show confirmation items to Mars
   first, never block other work on them.
5. Autonomous cron: mochiichao-autonomous-continue, every
   10 minutes, goal-owned, delivery to main chat. Do NOT
   create a duplicate; update that one.

## Addendum 2026-10-26 ~10:35 CDT — three-quarter segment, staged, NO PR
- Three-quarter sets: 25/26 = 96% done, 1 owed (was 22/26 = 85%, 4 owed).
  Landed this segment, in in-game-sheets/, show-first, new filenames,
  nothing overwritten: logo three-quarter v1, junkyard three-quarter v1,
  Castagnoli rose three-quarter v1 (reference-first, no name in prompt).
  Per-batch skin-tone count: 1 dark, 1 medium, 1 light/older — balanced.
- Owed, 1/26 = 4%: racing three-quarter set ONLY. Media tool failed
  opening the racing kanji v3 reference for fd-passing and instructed
  do NOT repeat that request; racing was NOT retried this segment.
  Reference file exists on disk (townspeople/racing-kanji-v3 webp).
- Step-8 checklist UNCHANGED: 116/280 = 41% done, 164 steps owed.
  Three-quarter sets are extra, not inside the 8.
- Gap structures drafted, staged, NO PR: GAP-STRUCTURES-2026-10-26.md
  (character creator slots, townspeople crowd slots, Dojo 2-7 / Elite
  Four / Syndicate admins / Hacker leader slots with names/teams all
  AWAITING MARS, named nurse slot, clothing slots, proportion spec
  World Full/Chibi default Chibi, Battle Full/Chibi default Full).
  Dojo 8 is locked as Luigi Castagnoli / Mysterious Figure, do NOT
  invent a different Dojo 8 boss.
- Likeness rule: already in ~/AGENTS.md, ~/SOUL.md, ~/MEMORY.md.
  Verified staged lane copy: LIKENESS-GENERATION-RULE.md (this lane).
  Staged repo copy docs/likeness-generation-rule.md was NOT found in
  the fresh-start work clone docs/ on 2026-10-26 — gate must verify
  before claiming it is staged for PR.
- Locked decisions carried into this segment (do NOT re-ask):
  Hoshino party approved; Cowboy Farmer Bob before defeat / Kid after,
  allusion-only dark story; Dojo 8 = Luigi as Mysterious Figure, two
  branches; Persona mode Tier 1 = Mysterious Figure + Luigi, Tier 2
  light touches elsewhere; Mysterious Figure Persona mock approved as
  style proof; Luigi reveal draft saved good (reference-first, no name).

## Addendum 2026-10-26 ~11:37 CDT — gap-fill pull, staged, NO PR
- Package: GAP-FILL-PACKAGE-2026-10-26.md + GAP-FILL-REPORT-2026-10-26.md +
  gap-fill/*.json (character-creator, crowd-table, dojo-elite-system, heal-system,
  clothing-catalogue, proportions). All staged, NOT wired, NOT in repo, NOT live.
- Pulled structure, all 6 gaps, docs only: creator 4/4, crowd 3/3, dojo/elite/admin/
  hacker system 5/5, heal 3/3, clothing 3/3, proportions 2/2, plus integration/playtest
  gate 2 — 22/22 system units documented, 0/22 wired in game.
- HONEST SPLIT (counted minimum, Syndicate admin count TBD and excluded):
  full scope 424 units (existing art 280 + three-quarter 26 + new cast 96 + system 22).
  In game now 141/424 = 33%. Left for Muse to build 187/424 = 44% (art 164 + three-quarter
  1 + system wiring 22). Left blocked on Mars only 96/424 = 23% minimum (12 characters
  x 8: Dojo 2-7 = 48, Elite Four = 32, Hacker leader = 8, named nurse = 8).
  33 + 44 + 23 = 100% of counted minimum. Documented scope incl. docs = 163/424 = 38%,
  but docs do NOT count as finished art or a working system.
- Step-8 UNCHANGED by the pull: 116/280 = 41% done, 164 steps owed. Three-quarter
  UNCHANGED: 25/26 = 96%, racing only owed. Pulled structure does not inflate art counts.
- Mars-only decision items behind the 96 steps: 12 characters' name/theme/team/dialogue
  + Dojo 8 team decision + Cowboy party (already owed) + first representation pick
  (already owed) + Syndicate admin count/names/teams/dialogue (TBD) + new presets if any (TBD).
- No Pokemon character names, art, sprites, logos, or dialogue lines were copied into
  any gap-fill file. Counts and field names only, from FireRed (107 classes, 20 heal
  locations, 8 badges), HeartGold (binary gender flags, badge constants), Black 2
  (237 class files, 815 trainer records, counts only), plus later-gen preset/salon/
  boutique/fitting-room structure rebuilt in Mochiichao words.

## Addendum 2026-10-26 ~11:42 CDT — Muse-side gap-fill segment, staged, NO PR
- System wiring staged: wiring-2026-10-26/humanSystem.ts + validate-human-system.mjs, ALL CHECKS PASS (6 gap-fill JSONs parse, no copied Pokemon character names found by grep, proportions defaults Chibi world / Full battle, Mars-only slots marked AWAITING_MARS, 22 units accounted: creator 4 + crowd 3 + dojo/elite 5 + heal 3 + clothing 3 + proportions 2 + integration/playtest 2). Staged wiring only — 0/22 wired live in game, gate pending.
- Ferry Captain step-8 pilot: battle front v1, battle back v1, portrait v1, data JSON (in-game-sheets/ferry-captain-step8-2026-10-26.json), reference-first, no name in prompt, eye-check PASS as draft, Mars eye-check owed. Ferry 1/8 -> 4/8 (+3).
- Step-8 total: 116/280 = 41% -> 119/280 = 42.5% (draft count, Mars approval pending).
- Total in-game (gap-report denominator 424): 141/424 = 33% -> 144/424 = 34.0% (draft count).
- Muse side 187: staged-built this segment 25/187 = 13% (3 art + 22 staged wiring); remaining Muse side 162/187 (161 art steps + racing three-quarter 1; system live wiring is the gate step, not counted as done until PR + publish + playtest).
- Racing three-quarter: NOT retried this segment (prior media-tool fd failure instruction stands).
- Mars-only blocked unchanged: 96/424 = 23% minimum (12 characters x 8), admins TBD.
- No approved set redone, no file Mars has seen overwritten, no Pokemon names/art/dialogue/logos copied.

## Addendum 2026-10-26 ~11:55 CDT — Mars decisions 11:52 + updates (proposals, NOT canon)
- Syndicate admins LOCKED at 10 (names/themes/teams/dialogue awaiting Mars; Pokemon parallels in MARS-DECISIONS-1152-PROPOSALS-2026-10-26.md).
- Cowboy party PROPOSAL staged (6 slots, Mochiichao roster only, approval owed, not canon).
- Representation: (1) Vitiligo design direction, (2) cool named Rock Lee-tropes proprietary original (orange jumpsuit, spiky black Kakashi-style hair), (3) non-binary androgynous Orochimaru+HIM-inspired proprietary original, (4) gay/lesbian UNSPECIFIED, left open.
- Player presets: 8 total (A-D locked, E-H awaiting Mars) + parents race screen ADDED, optional, after creation, 4 parent options awaiting Mars, independent parents skin slot — SUPERSEDES earlier no-parents-screen direction, do NOT re-impose it.
- Ferry Captain Merv LOCKED: display Ferry Captain pre-defeat, Ferry Captain Merv post-defeat.

## Addendum 2026-10-26 ~14:05 CDT — human system Batch 2, staged, NO PR, NO repo edit
- CORRECTION APPLIED: Dojo 5 Umbral leader is PHANTOM (Japanese samurai oni, oni mask).
  The superseded name appears in ZERO new batch-2 files (grep-verified). Pre-existing
  historical docs (e.g. name-guesses history section) still contain it as history; they
  were NOT rewritten. Kenji confirmed Dojo 4. All other 13:58 names stand.
- New staged modules in wiring-2026-10-26/ (existing humanSystem.ts + gap-fill JSONs
  untouched): humanSystemBatch2.ts, humanSheets.ts, dojo-elite-batch2.json,
  validate-human-system-batch2.mjs. NOT in repo, NOT live, NOT wired to game.
- Creator 8/8 slots: A-D locked, E-H AWAITING_MARS. Parents screen: optional after
  creation, P1-P4 all AWAITING_MARS, independent parentsSkin slot, skipped = follow
  player skin. Dojos 8/8 named locked (Lin, Falk, Tetsu, Kenji, PHANTOM, Shizuku,
  Homura, Luigi); Elite 4/4 (Umi, Gin, Hono, Yoru); admins 10/10 slots, all fields
  AWAITING_MARS; hacker leader separate slot AWAITING_MARS; Iwao placement open.
- Fixed teams staged 11/12 battle leaders with teams (7/8 dojos + 4/4 elite); Dojo 8,
  admins, hacker leader = null/AWAITING_MARS. Randomized = settings option drawing
  only from same-theme locked Region 1 teams, ephemeral, never persisted (no per-draw
  lock). Show-first in both modes. Falk team flagged LANE_SHOW_FIRST_PENDING_MARS.
- Heal: shape + workflow + respawn-at-last-heal-point only; named healer name /
  locations / team-or-no-team all AWAITING_MARS. Clothing 7/7 slots, 5 proprietary
  brands only, no catalogue values or prices invented. Proportions: World Chibi /
  Battle Full defaults, separate options. Save shape: playerCustom, parentsSkin,
  healPoint, settings.teamMode, defeatedDojos, eliteSeatsCleared, resolvedTeams
  (fixed only).
- Sheets: FireRed overworld 4-direction + walk idle/step structure, trainer front as
  separate full-size asset, player back = atlas cell 12, portrait = cell 13, HeartGold
  trainer-card shape (portrait + name + 8-badge row + signature). 18/18 claimed
  delivered atlases verified on disk. Leader/elite/admin/healer sheets AWAITING_MARS.
- Validation: old validator ALL CHECKS PASS; batch-2 validator ALL CHECKS PASS
  (50 checks incl. 18 atlas-on-disk checks); tsc --strict --noEmit PASS on both new
  TS files; runtime smoke of resolveTeam PASS (fixed, randomized draw, single-pool
  fallback, awaiting-null, gates, parents resolution, empty-save defaults).
- Repo untouched by this slice: no commit, push, PR, or repo edit. The fresh-start
  working tree already showed other lanes' modifications at status check; none are
  from this slice.

---

## ADDENDUM — step-8 completions, 2026-10-26 (staged-only segment, appended, nothing above rewritten)

Completed to 8/8 this segment (all staged in in-game-sheets/, eye-check PASS as draft,
Mars eye-check still owed on every sheet, NOT PR'd, NOT wired, NOT live):
- Lin v2 — 1/8 -> 8/8 (+7). Battle back NOT generated (fought front-facing; owed only if playable/swappable).
- Terra Warp A — 1/8 -> 8/8 (+7). Minor note: chibi walk trousers shorter than model (chibi simplification).
- Hoshino — 1/8 -> 8/8 (+7). Party APPROVED (unchanged): Mythar #331, Yogiferno #046, Pyromonk #045, Mechapion #033, Pixilite #041, Strikechamp #030 suited. Chibi walk slims the fat build somewhat.
- Cowboy Farmer Kid — 1/8 -> 8/8 (+7). Party species NOT chosen (proposal staged separately, not canon). Allusion-only story, no dialogue invented.
- Lab Assistant (second assistant, NOT Mochiko) — 1/8 -> 8/8 (+7). Walk sheet is 4 rows x 2 cols (band-per-direction atlas mapping), not 2x4.
- Hacker Grunt (generic; hacker LEADER is a separate Mars-only slot) — 1/8 -> 8/8 (+7).
- Champion Mythar (HUMAN — not creature #331, not Grand Champion Mythar) — 1/8 -> 8/8 on art steps (+7). Orb-with-fox follows the v1 model sheet; the capsule-fox question is flagged, not decided here.
- Flame Tee — 1/8 -> 8/8 (+7). Flame hoodie v2 is a second version of flame, NOT a new character.
- Logo Tee — 1/8 -> 8/8 (+7).
- Junkyard — 1/8 -> 8/8 (+7).
- Racing (kanji-v3 design) — 1/8 -> 8/8 on STEP-8 (+7). Sheets use the verified v2 file as reference + kanji text (pink SPEED 速 left, purple DEMON 鬼 bottom right); the kanji v3 file was NOT used as a generation input. Walk sheet is 4 rows x 2 cols; slightly pixel-edged. This does NOT unblock the three-quarter racing set (still blocked, see below).
- Castagnoli (v5 rose default) — 1/8 -> 8/8 (+7). Special step HAVE via staff battle-front special (dramatic-only). No name/franchise reference in any prompt. File team unchanged: #009 Oblivirex Lv48, reward 5000, badge Island Key, isVillainBoss true; party expansion still needs Mars's word.
Prior segment's Ferry Captain, Arena Announcer, PC Clerk, Garden Race Official remain 8/8 staged.
Step-8 data files also staged for all 18 atlas characters (Player A/B/C/D, Hex, Aeon, Mochiko, Mom x4, Dojo Student, Garden Keeper, Tech Tinkerer, Shopkeeper, Krix, Syndicate Grunt, Liberation Front) — counts HELD, NOT changed (see segment report for the held-count table and carried gaps). All 18 atlas PNGs verified 256x256 by PIL this segment.

Lane totals after this segment: core 228/280 = 81.4% done, 52/280 = 18.6% owed.
Owed breakdown: 18 held characters' gaps = 44 steps (A 1, B 3, C 3, D 3, Hex 1, Aeon 1, Mochiko 2, Moms 16, trainers 8, antagonists 6) + unnamed 35th character 0/8 = 8 steps. 44 + 8 = 52. Admins separately 0/80 = 0% done.
Batch skin-tone count this segment (12 characters): light 3 (Hoshino, Flame, Junkyard), medium/light-brown 6 (Lin, Cowboy, Lab Assistant, Hacker, Champion, Logo), dark/Black 3 (Terra, Racing, Castagnoli) — balanced, not all-white, not all-non-white.
Three-quarter: still 25/26 = 96% done, racing owed, BLOCKED — the three-quarter racing generation was NOT retried this segment (prior fd-passing failure stands; see THREEQUARTER-BATCH-2026-10-26.md and the segment report). Step-8 racing sheets are a different, independent request and do not change three-quarter status.

MARS UPDATES 2026-10-26 ~14:15 CDT — applied/flagged (full note in in-game-sheets/mars-updates-2026-10-26-1415-applied.md):
- Technical call RESOLVED, roster wins: 003 = AquariiOS (hyphen out), 005 = Chromejaww (Chromedile = old name, not a separate evolution), 039 = Shellguard (Sproutle -> Shellguard -> Dreadtoise), 040 = Dreadtoise, Sproutle stats = HIGHER roster 55/68/64/45/55/31, Bug Catcher Rick = Squirmite (016), NOT Razorgater. Grep of all in-game-sheets/*.json found ZERO old values (Aquari-OS, Chromedile, Razorgater) — nothing needed correcting; no staged file in this slice references the resolved IDs either.
- Iwao: Earth + Chrome, placement OPEN. Region 1 slots: Core = Lin, Aero = Falk, Chrome = Tetsu, Strike = Kenji, Umbral = Phantom, Water = Shizuku, Flame = Homura, Mythic = Luigi. No slot is labelled Earth; Core (nearest earth analogue) is locked to Lin. Iwao is NOT assigned to any slot here and no locked leader is displaced. FLAG: earlier "Iwao placement open" notes above are superseded by this Earth+Chrome line.
- Presets E-H and Champion: handled by SEPARATE new slices, NOT duplicated here. FLAG: the "E-H AWAITING_MARS" and "Champion-after-Elite unresolved" notes above are superseded — E-H and Champion work lives in those slices, not this one. This slice leaves E-H untouched and does not re-decide Champion (its Champion Mythar data file's "conflict unresolved" line is flagged as superseded by the separate Champion slice).
- No names/dialogue/identities invented for Mars-only characters in this segment (admins, presets E-H, parents P1-P4, nurse, representation untouched here).

DIALOGUE RULE, STANDING (Mars, 2026-10-26 ~16:56 CDT, Human Characters lane — do NOT re-ask him about dialogue again):
- Muse writes ALL dialogue for every character, from Pokemon decomp files as structure/template PLUS Mars's own writing in his other repos (Off The Top Rope, Wizard Gang, Cape Jones, Tripped Production Studio, God Molecule, Western Heart, Bannon) PLUS Mochiichao canon, in Mars's voice.
- Dialogue already drafted is LOCKED as written unless Mars himself says a line needs changing — then change only that line.
- This rule is also recorded in ~/MEMORY.md (standing entry + 16:56 decision pack, item 3). Any dialogue worker spawned from this lane gets this rule in its brief.
