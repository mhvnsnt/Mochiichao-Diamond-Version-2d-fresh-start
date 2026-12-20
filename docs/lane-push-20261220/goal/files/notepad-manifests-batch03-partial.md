# Notepad manifests — Batch 03 (#032–#040), as pasted by Mars 2026-10-25

Source: Mars's pasted notepad text, saved verbatim where it was complete.
This is direction / lore material only — NOT an engine spec. See the correction
note at the end of this file.

## Correction note inside the paste itself
The pasted text corrects an earlier hallucination: Sproutle and Mechapion were
wrongly placed in early slots in an earlier manifest. Canon placement is the
roster placement: Sproutle #038, Mechapion #033 (Gearkid's evolution).

## Goro-Kappa Line (Chrome / Core)

### #032 — Gearkid
- Concept: A small, metallic, childlike machine wrapping its metal fists in digital tape.
- API Search Tags: chibi robot, gear boy, boxing bot.
- Base Geometry: A small, blocky BoxGeometry torso with a round, cog-shaped head.
- Material/Color: Tarnished brass (#b5a642) and steel, with bright, glowing green (#00ff00) digital eyes.
- Appendages: Its fists are oversized, heavy metal cubes wrapped in glowing white data-streams. A large wind-up key turns slowly on its back.
- VFX: Emits a rhythmic, mechanical tick-tock sound and tiny gear-shaped particles when it attacks.

### #033 — Mechapion
- Concept: A larger, two-armed robotic champion with a glowing championship belt.
- API Search Tags: wrestling mech, robot champion, heavyweight cyborg.
- Base Geometry: A broad-shouldered, inverted-triangle chassis built for grappling.
- Material/Color: Polished chrome (#e0e0e0) with aggressive red (#cc0000) detailing.
- Appendages: Heavy, hydraulic-powered arms. Around its waist is a literal championship belt made of a massive, glowing golden polygon.
- VFX: When entering battle, it slams its fists together, creating a localized shockwave ring (refraction shader) and a shower of golden sparks.

### #034 — Gorokappa
- Concept: A massive, 4-armed wrestling cyborg with a mechanical turtle/kappa face and a heavy metallic shell.
- API Search Tags: four-armed cyborg, mecha kappa, robot wrestler.
- Base Geometry: A massive, hunched behemoth. Its back is covered by a thick, metallic dish-shaped shell.
- Material/Color: Deep aquatic gre [PASTE TRUNCATED HERE — the rest of this entry, and the Boulder-Turtle Line (#035–#037) and Warrior-Tank Turtle Line (#038–#040) entries, were not included in the paste. Do NOT invent them.]

## Roster cross-check (already verified)
- #032 Gearkid, #033 Mechapion, #034 Gorokappa, #035 Pebblefist, #036 Cragarm,
  #037 Terrapod, #038 Sproutle, #039 Shellguard, #040 Dreadtoise are all in
  `src/lib/global_roster.json` with those exact IDs.

## Direction correction (Mars, 2026-10-25)
- This game is NOT a voxel world and NOT a Minecraft-type world.
- It is a Pokemon-style, Nintendo-based game: 2D / 2.5D in the HeartGold /
  Black-White / X-Y style Mars described earlier, tile-based top-down world,
  turn-based battles, as the current React/Vite game already is.
- The notepad prompts (voxel chunks, Minecraft digging/building, Red Faction
  terrain, React-Three-Fiber 3D engine, MochiiCreate God Mode) are NOTES to
  borrow direction, lore, and creature ideas from — they are NOT the engine plan
  and must not be built as a voxel/R3F world.
- The voxel-world entry in art-sets.ts (`voxel-world`, SPEC) is therefore
  superseded by this correction: do not implement a voxel engine for this game.
