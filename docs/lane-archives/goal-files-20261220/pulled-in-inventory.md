# Pulled-in inventory + creation starter pack

Saved 2026-10-25 after Mars said: remember all of that, pull in everything useful,
from the game files and from open source / whatever is out there, so creation can start.
Direction: Pokemon-style, Nintendo-based, 2D/2.5D — NOT voxel, NOT Minecraft.

## A. Mars's own material — remembered and saved (source of truth)
- Uploaded file: `~/workspace/user/files/mochiioteca_2_g8f0.txt` (628 lines) —
  the full Mochiioteca history: 12 True Elements, roster, items, landmarks,
  draft manifests #004–#013, canon manifests #010–#019, #020–#031, #032–#040,
  starter bases, starter evolutions (original + reforged), Batch 04 Logbook
  Discoveries (#041–#046, #331), and the A.L.I.F.E. / wrong-chat-box note.
  Do NOT overwrite this file; manifests below are derived from it, not replacements.
- Goal files derived from it (all SPEC, no art generated yet):
  asset-manifests-batch-001-010.json, -011-020.json, -021-031.json,
  -032-040.json, -starters-and-final.json — together these cover ALL 47 canon
  entries (001–046 + 331) with concept, colors, appendages, VFX, search tags.
- Earlier goal files: chao-garden-conversion.md, mochiichao-proprietary-systems.md,
  art-datasets-50.md, stacks-50.md, pull-list-50.md / -part2 / -part3,
  open-source-pulls.md, repo-complete-versions-audit.md,
  notepad-manifests-batch03-partial.md (superseded by batch-032-040.json for
  Gorokappa onward — the partial file's truncation note no longer applies to
  Gorokappa, which is now complete), unification-map.md, cheat-console-spec.md,
  garden-mode-spec.md.

## B. Already in the repo on main (PR #7 / #8) — ready to use
- `tools/`: rot.js, FastNoiseLite, WFC core + samples/tilesets, DSDecmp, ndstool,
  extractor scripts, fetch-full-tools.sh. Use: procedural world / Garden data
  (WFC, FastNoiseLite, rot.js) and decomp extraction (DSDecmp, ndstool).
- `src/lib/generated/`: FireRed 386 species / 354 moves / 4,052 level learnsets /
  184 evolutions / 8,927 TM-HM / 2,388 tutor; HeartGold 507 species / 247 evolutions /
  738 trainers; Black 2 652 species / 560 moves / learnsets / 321 evolutions.
  Use: stat / move / learnset SHAPES only. Never as the Mochiichao roster.
- Game code itself: React/Vite/TypeScript, CSS 2.5D world, turn-based battle,
  Roster / Shop / World views, Mochiimind chat, Luigi Cubes / Mend Patches / Credits,
  landmarks Sector 0 / Binary Woods / Cave of Echoes / Neon City / Scrap Junkyard /
  Mauveville Arena.
- Live build: https://mochiichao-fresh-start.netlify.app/ (last verified at PR #6
  commit; PR #7/#8 deploys not yet verified).

## C. Open-source / academic pulls — what is safe, what is flagged
From open-source-pulls.md (web search only, public sources only):
- SAFE TO PORT (rules/metrics/model, not copied code where noted):
  Boids.jl (MIT) — flocking rules for Garden Critters / ambient wildlife.
  nvjob-boids (MIT) — many flocks, one system, danger/flee reaction.
  fish-schooling-simulation (MIT) — polarization / spread / nearest-neighbour /
  speed metrics for Garden races and swarm encounters.
  Godot Engine (MIT) — node/part composition MODEL for creature parts
  (body / ears / wings / tail / aura / accessories as composable nodes).
- VERIFY LICENCE FILE BEFORE VENDORING: EvolvedVirtualCreaturesRepo (zlib per
  listing), ALIEN (GPLv3 vs BSD 3-Clause conflict), Lenia (unconfirmed),
  Simsulator (unconfirmed), Genesis (unconfirmed), Swatchsmith (unconfirmed),
  anyCreature (unconfirmed).
- DESIGN REFERENCE ONLY, DO NOT VENDOR: Framsticks (proprietary platform),
  Miconi/Channon (GPL — copyleft, design schema only),
  Bunbons (CC BY-NC-SA 4.0 — NonCommercial bars a game that may later be sold).
- Swatchsmith WORKFLOW (not its code): one base sprite + palette-mapping JSON +
  region masks = Bright / Neutral / Umbral and element colorways without
  repainting frames. Build Mochiichao's own mapping in that format.

## D. NOT pulled in — and not to be pulled in
- Official Pokemon / Digimon / Sonic code, art, music, sprites, ROMs.
- Leaked internal Nintendo / Game Freak files, unreleased source code.
- Purchased Steam game files (no Steam login saved; Steam open stack is
  licence-check + sign-in gated, and even then only free/open-licence items).
- Paid tools whose licences forbid redistribution; >100 MB binaries GitHub rejects.
These stay out of the public repo. Mars's standing ROM boundary also stands:
no downloaded ROMs, only a dump he uploads himself, kept private and local,
never in the public repo.

## E. Creation starter pack (what creation actually starts with)
1. Sprite template (from earlier sprite research, not yet in code):
   64x64 cell, locked palette, ground line, origin point, atlas + JSON manifest,
   front + back views, walk frames — human QA required for back views / walk drift.
2. Palette-mapping template: base sprite + palette JSON + region masks
   (Swatchsmith workflow model, Mochiichao's own implementation).
3. Parts list (design only, from the Modular Vault note): base skeletons
   (biped, quadruped, serpentine, floating sphere, arachnid, blob), heads,
   limbs, wings/tails, textures — as a manifest, not as .glb files.
   No 3D engine is planned; these parts translate to 2D/2.5D sprite layers.
4. Creation order: (1) roster unify, (2) PR #9 lands, (3) starter base sprites
   first (Mochii / Razorgater / Tyrage — settled, no naming conflict),
   (4) Garden Forms via palette/overlay/aura, (5) Kaggle GPU training ONLY
   after an original-art dataset is defined in kaggle-run.md (gated, no guessed
   dataset, no paid run without explicit approval).
