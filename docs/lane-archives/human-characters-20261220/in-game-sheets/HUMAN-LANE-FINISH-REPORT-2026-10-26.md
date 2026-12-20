# Human-lane finish report — 2026-10-26 (DRAFT, STAGED ONLY, SHOW-FIRST)

Nothing in this report is committed, pushed, PR'd, wired, or live.
Nothing Mars has seen was overwritten; every new file has its own dated name.
Mars eye-check is owed on EVERY new sheet below — worker eye-check is draft only.
Generation throughout: reference image first + visible attributes only, or
text-only attributes where no panel crop existed; NEVER a character name in
any generation prompt, no franchise reference, no real brand names
(proprietary brands only: MOCHI SUPPLY, MAINFRAME, SCRAPWEAR, NEON SECTOR, kanji).
Outfits: 2-3+ layers/colours, a pattern, 2+ accessories, no single-colour outfits.

GPU route, stated plainly: generation went through the media pipeline
(the GPU-able equivalent path available to this worker; live-browser Kaggle
work was not available to this worker, so no Kaggle job is claimed here).
Atlas cuts are small-PNG CPU work (256x256, run detection) — GPU cannot
help that step. No local Blender was installed or stalled on.

Version-lock check: no docs/locked-versions.json or .md was found under
mochiichao-work/docs/ in this workspace, so no registry entry was reused
or contradicted here. Assets used were the current versions verified
visually in this run (Garden Keeper walk v2-b braid, Dojo battle-front v2
cyan capsule); superseded variants (Garden walk v1 silver curls, Dojo
battle-front v1 red/white ball capsule) were kept on disk, NOT deleted,
and NOT used for any new sheet.

## 1. Carried gaps — 5 items verified/landed

- Garden Keeper braid walk — ALREADY ON DISK, reconciled, not regenerated.
  File: in-game-sheets/media-generation-garden-keeper-walk-frames-v2-b-0-554d5f9b-9c9c-4d98-a34e-274a359ce5f5.webp
  Eye-checked this run: older Latina woman, grey-streaked braid (not silver
  curls, not round glasses), green apron, watering can, fruit pouch, chibi,
  8 frames. It is ALREADY the walk source in garden-keeper-atlas-manifest.json.
  The step-8 note saying "braid owed" is stale against the file on disk.
  Reconciliation value: +1 step for Garden Keeper (6/8 held -> 7/8 on disk),
  pending parent confirmation of the held-count method.
- Dojo Student prop correction — ALREADY ON DISK, reconciled, not regenerated.
  File: in-game-sheets/media-generation-dojo-student-battle-front-full-0-66ffc5ec-1d47-4700-847b-478735b7b043.webp
  Eye-checked this run: young Black woman, short black curls, white/red gi,
  black belt, CYAN glowing data-capsule on belt (not red/white ball-like),
  NO red wristbands (bare fists). It is ALREADY the battle source in
  dojo-student-atlas-manifest.json. The step-8 flag describes battle-front
  v1, not this v2. Reconciliation value: +1 step (6/8 held -> 7/8 on disk),
  pending parent confirmation.
- Liberation full-size front — NEW this run (existing front was chibi).
  File: in-game-sheets/media-generation-liberation-front-battle-front-0-cd5f1d64-b2f3-494a-be17-4f916bb38aa0.webp
  Eye-check PASS as draft: light skin, spiky black hair with blue streaks,
  grey-blue eyes, olive-green jacket, black shirt, yellow armband, ripped
  blue jeans, black boots, red/white megaphone raised (v2 holds it at the
  side — Mars decides). 6/8 held -> 7/8 on disk.
- Player B full-size battle back — NEW this run (existing back was chibi).
  File: in-game-sheets/media-generation-player-b-battle-back-fullsize-0-16d5981a-f1ad-4b74-80fc-fc23121ce566.webp
  Eye-check PASS as draft with FLAG: tall slim build, long black ponytail,
  navy jacket with teal/green circuit pattern, dark trousers, trainers,
  wrist device, glowing cyan capsule raised. FLAG (not hidden): the
  generator added a tech backpack with two glowing cubes that was NOT in
  the reference — Mars decides keep vs re-render. 5/8 held -> 6/8 on disk.
- Player C full-size battle back — NEW this run (existing back was chibi).
  File: in-game-sheets/media-generation-player-c-battle-back-fullsize-0-d19152cb-5200-406e-9b9d-a4f8a8b4c24f.webp
  Eye-check PASS as draft: plus-size build, long dark brown side braid,
  orange/cream windbreaker, denim shorts, black/orange boots, fingerless
  gloves, multicolour capsule belt, glowing capsule raised. 5/8 held -> 6/8.
- Skin-tone count, carried batch (3 new sheets): light 2 (Liberation,
  Player B), medium warm tan 1 (Player C). The two reconciled sheets
  (Garden Keeper medium-brown, Dojo Student medium-brown) were not
  regenerated and are not counted as new art.

## 2. Ferry Captain — already complete, NOT redone

Verified on disk: ferry-captain-step8-2026-10-26b.json counts 4/8 -> 8/8
(world views, walk frames, atlas+manifest, special N/A). Files exist:
world media-generation-ferry-captain-world-views-v1-2-0-2e911a23-6c02-46e6-931e-1a7632169c15.webp,
walk media-generation-ferry-captain-walk-frames-v1-2-0-83556323-76ff-4119-8662-92f89d9f98cb.webp,
ferry-captain-atlas-64x64.png + ferry-captain-atlas-manifest.json.
The task's "4/8, world/walk/atlas owed" line describes the earlier
ferry-captain-step8-2026-10-26.json (4/8), superseded by the b-file.
Mars eye-check still owed (including the b-file's flag: generator-added
held captain's cap + small belt device). +0 new steps this run.

## 3. Presets E-H — COMPLETE on art steps this run (one preset at a time)

Each preset: model (pre-existing) + data (pre-existing) + world + walk +
battle back + portrait + atlas (new this run) + special N/A = 8/8.
E-H total: was 8/32 = 25% done, 20/32 = 62.5% owed, 4/32 = 12.5% N/A.
Now: 28/32 steps done + 4/32 N/A = 32/32 = 100% on art steps, 0 owed.
All 8 presets (A-D checkpoint 22/32 + E-H 32/32): 54/64 = 84.4% done
on the same basis (A-D counts are checkpoint counts, not re-verified here).
Presets E-H proposed identities remain SHOW-FIRST, not locked canon,
until Mars approves them; parents P1-P4 remain open (not touched here).

- Preset E (warm deep-brown, golden undertone; maroon/gold pattern):
  world media-generation-preset-e-world-views-v1-2026-1-0-d57acd4c-dee8-4505-bd36-16f9b712ba0c.webp (4 views, correct order),
  walk media-generation-preset-e-walk-frames-v1-2026-1-0-f2aa6f57-b5e2-42e6-a6fc-b97aa34fd547.webp (8 frames),
  battle back media-generation-preset-e-battle-back-v1-2026-1-0-6365678d-dd9a-461f-8680-db4d64834fb7.webp (capsule reads gold, not cyan — minor flag),
  portrait media-generation-preset-e-portrait-v1-2026-10-2-0-82ef7c52-4427-488b-adf2-ad3e4aed16e0.webp,
  preset-e-atlas-64x64.png + preset-e-atlas-manifest.json (14 cells, verified order). 2/8 -> 8/8.
- Preset F (olive to light-brown, warm olive undertone; sand-tan overshirt, teal tee, patterned scarf):
  world media-generation-preset-f-world-views-v1-2026-1-0-f42e05f4-bdd1-48a3-b7f7-29a25c818195.webp,
  walk media-generation-preset-f-walk-frames-v1-2026-1-0-af21a2e0-4afe-481a-ad9b-ed61ba5d483e.webp,
  battle back media-generation-preset-f-battle-back-v1-2026-1-0-9cd818e9-a66d-43a7-b8ee-a1415918fbf4.webp,
  portrait media-generation-preset-f-portrait-v1-2026-10-2-0-ba06fdb4-3f90-49a1-81ca-d6d5990ce8e1.webp,
  preset-f-atlas-64x64.png + preset-f-atlas-manifest.json.
  FLAG (not hidden): world sheet side views BOTH face right; the atlas
  world_left cell is a second right-facing view, not a true left view.
  Walk sheet left/right are correct. Mars decides re-render. 2/8 -> 8/8 on files.
- Preset G (warm golden-tan; coral/white racing jacket, dark bob):
  world media-generation-preset-g-world-views-v1-2026-1-0-d56634c1-199d-4706-834a-d2c2dd25f4c5.webp (runs on disk: front, LEFT, BACK, right),
  walk media-generation-preset-g-walk-frames-v1-2026-1-0-493474c7-6401-4d45-9e0b-5a91f43f8901.webp,
  battle back media-generation-preset-g-battle-back-v1-2026-1-0-a53e33eb-da9f-4c0e-abb8-5dc9d4a11f80.webp,
  portrait media-generation-preset-g-portrait-v1-2026-10-2-0-3cb902e2-1f81-4c59-8dbe-4410188d1c56.webp,
  preset-g-atlas-64x64.png + preset-g-atlas-manifest.json (atlas cells
  1/2 swapped after cut so names read front/back/left/right; recorded in
  the manifest). 2/8 -> 8/8.
- Preset H (warm brown, reddish undertone; ocean-blue wave shirt, khaki):
  world media-generation-preset-h-world-views-v1-2026-1-0-9e51ec85-2553-461f-94d9-e07dde2f7188.webp,
  walk media-generation-preset-h-walk-frames-v1-2026-1-0-3db64807-b48a-4eb5-b431-583ed0557117.webp,
  battle back media-generation-preset-h-battle-back-v1-2026-1-0-6692935a-d4b9-485c-a923-e5ae90cd7075.webp,
  portrait media-generation-preset-h-portrait-v1-2026-10-2-0-04b842ba-e308-4cd4-aaa2-4993b60c98c6.webp,
  preset-h-atlas-64x64.png + preset-h-atlas-manifest.json.
  FLAG (not hidden): same world-side duplication as F (both side views
  face right); walk left/right correct; portrait wave pattern is faint
  at the top of the crop. Mars decides re-render. 2/8 -> 8/8 on files.
- Skin-tone count, presets batch (4): warm deep-brown 1 (E), olive to
  light-brown 1 (F), warm golden-tan 1 (G), warm brown with reddish
  undertone 1 (H). No two presets share a tone; gender E female, F male,
  G female, H male (as proposed). Balanced, not all one tone.

## 4. Racing three-quarter — alternative route used, set now filed 26/26

Route used (NOT the failed request): the verified v2 reference file was
copied locally to in-game-sheets/racing-threequarter-v2-reference-local-copy-2026-10-26.webp
and passed as the reference for a fresh generation — the failed kanji v3
file was NOT passed, and no fd-passing request was repeated.
New file: in-game-sheets/media-generation-threequarter-racing-v2-stripes-0-2cdb8292-f8b9-4333-9200-1a9f04c593a3.webp
Eye-check PASS as draft: dark brown skin, short black curly fade haircut,
lime-green shirt with black sleeve stripes and diagonal black/white
checkered racing band, grey cargo trousers, white trainers, full-body
three-quarter battle pose.
Count: three-quarter sets 25/26 = 96% -> 26/26 = 100% ON FILES.
DESIGN FLAG (not hidden): this is the v2 stripes/checkered design, NOT
the kanji v3 design the blocked attempt was for. Mars must confirm
whether v2 is acceptable for the three-quarter set, or whether a kanji
v3 three-quarter is still owed. Do not treat the design question as
settled until Mars says so.

## 5. Dojo / Elite — 1 of 9 completed this run

Method change, stated plainly: the queued prompts file said to pass each
character's grid panel as reference, but no panel crops exist on disk,
so this run used text-only attribute prompts from that file (no names,
no franchise reference) to avoid identity bleed from a multi-character grid.
Tetsu (light skin; steel-grey riveted jacket, dark trousers, steel-grey
boots, iron pendant, belt pouch):
  world media-generation-dojo-elite-tetsu-world-views-v-0-d22ee2d3-1e1e-450e-9ba9-47e89b6d6d96.webp (runs on disk: left, front, back, right),
  walk media-generation-dojo-elite-tetsu-walk-frames-v-0-74065972-07fb-4785-b599-08e35d9ead3b.webp (8 frames, correct order),
  battle front media-generation-dojo-elite-tetsu-battle-front-0-afe0c43b-9127-4ad2-afe6-4f39f52b3e19.webp,
  portrait media-generation-dojo-elite-tetsu-portrait-v1-2-0-66c95bbf-e68a-4f28-8e85-d21c5d25a837.webp,
  tetsu-atlas-64x64.png + tetsu-atlas-manifest.json (world mapping
  recorded: 0:1=front, 0:2=back, 0:0=left, 0:3=right).
  Eye-check PASS as draft on all four. 2/8 -> 8/8 (model draft + data +
  world + walk + battle + portrait + atlas + special N/A).
Dojo/elite total: was 18/72 = 25% done. Now 24/72 = 33.3% done
(Tetsu 8/8 + 8 others at 2/8 each = 16), 40/72 = 55.6% owed as art steps
(world, walk, battle, portrait, atlas x 8), 8/72 = 11.1% N/A (special for
the other 8). Owed characters: Kenji, Phantom, Shizuku, Homura, Umi, Gin,
Hono, Yoru — 5 steps each, 40 total. Their attribute blocks remain queued
in dojo-elite-step8-2026-10-26/dojo-elite-step8-prompts-2026-10-26.md.
Mars eye-check owed on the Tetsu model grid AND on these four new sheets
(text-only Tetsu may differ from the grid panel — Mars decides which is canon).

## 6. Admin art — 0/80 = 0%, untouched this run

The ten admin fills exist as show-first prose in SYNDICATE-ADMINS-2026-10-26.md
(2 per Region 1-4 + 2 central/roving), but no admin model sheet, world,
walk, battle, portrait, data-sheet, or atlas was generated here, and no
admin attribute block was invented for generation. Admins remain
0/80 = 0% done, 80 steps owed. Next step, in order: one admin at a time,
model sheet first, Mars eye-check before any in-game sheet (same rule as
presets E-H).

## 7. Held core gaps — still owed after this run

Baseline core: 228/280 = 81.4% done, 52 owed. This run's verified items:
3 genuinely new (Liberation front, Player B back, Player C back) + 2
reconciled already-on-disk items (Garden braid, Dojo correction) = 5.
IF the parent accepts the reconciliation, core moves to 233/280 = 83.2%
done, 47/280 = 16.8% owed. The held baseline itself is unchanged until
the parent confirms the counting method — this file does not rewrite
any held step-8 json.
Owed breakdown (47): Player A 1, Player B 2, Player C 2, Player D 3,
Hex 1, Aeon 1, Mochiko 2 (subtotal 12); Moms x4 16 (subtotal 28);
trainers 6 (Dojo 1, Garden 1, Tech Tinkerer 2, Shopkeeper 2 — the exact
remaining item per trainer still needs parent itemisation, since the
held files list gaps only in aggregate) (subtotal 34); antagonists 5
(Krix 2, Syndicate Grunt 2, Liberation 1 — same itemisation caveat)
(subtotal 39); unnamed 35th character 8 (total 47).
The 35th character is UNNAMED — no identity was invented for it. 0/8.

## 8. What needs Mars eye-check (all DRAFT, nothing final)

1. All 3 carried-gap sheets (Liberation front, Player B back incl. the
   added backpack flag, Player C back) + the 2 reconciled files
   (Garden braid walk, Dojo cyan-capsule battle front).
2. Ferry Captain full set (pre-existing b-file flag: added cap + belt device).
3. Presets E, F, G, H full sets — including the F/H world-left duplication
   flags and the E gold-capsule flag — plus approval of the E-H proposed
   identities themselves (still show-first, not locked).
4. Racing three-quarter v2 design — accept v2 stripes, or still owe kanji v3?
5. Tetsu four new sheets + atlas, and whether text-only Tetsu or the
   earlier grid panel is canon.
6. Nothing here is wired, PR'd, or live. No repo edits, no commits, no
   pushes, no subagents spawned.
