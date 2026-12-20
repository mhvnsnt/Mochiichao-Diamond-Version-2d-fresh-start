# Other-repos canon search — 2026-10-26
## Status: READ-ONLY, staged report only. NO commit, NO PR, NO publish, NO private access bypassed.
## Task: Mars, 2026-10-26 ~12:10 CDT, is pretty sure he wrote canon for Dojo leaders, Elite Four personas, and Syndicate admins in ANOTHER Mochiichao repo, even if unnamed — characteristics, personalities, and who they are based off of.

## 1. Repos checked

### 1a. All mhvnsnt repos listed via GitHub API — 139 total
- Method: `github_api.py list-repos --per-page 100` (page 1, 100 repos) plus a same-credential paginated fetch (page 2, 39 repos; page 3, 0 repos). Total: 139 repos. Private: 93. Public: 46.
- Name/description scan for `mochi`, `dojo`, `elite`, `syndicate`, `chao` across all 139 found exactly 2 Mochiichao-named repos under mhvnsnt:
  1. `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` — PUBLIC, current repo, already searched in the earlier deep canon search (CANON-FILL-2026-10-26.md). Not re-counted as an "other" repo.
  2. `mhvnsnt/Mochiichao-Diamond-Version-2d--mirror` — PRIVATE, description: "Private mirror of mfluidmusic/Mochiichao-Diamond-Version-2d- (backup)".
- No other mhvnsnt repo name or description mentions Mochiichao, a dojo, an Elite Four, or the Syndicate. Other game repos checked by name/description only (not contents, because nothing ties them to Mochiichao): `Combat-RPG-prototype-`, `Core-blueprint-game`, `M-Hero-Simulator-`, `western-heart`, `Brutalfist*`, `Dream-Infinite-World`, etc. — none is a Mochiichao repo on its face.

### 1b. GitHub repository search for "Mochiichao" (public search, all owners)
- Total: 3 repos. The two above, plus 2 under `mfluidmusic` (the owner named in the mirror description):
  3. `mfluidmusic/Mochiichao-Diamond-Version-2d-` — PUBLIC, "Mochiichao 2d diamond version pokemon style game", default branch `main`, 48 files in tree, size 117. This is the pre-rename original of the fresh-start repo. READ and searched in full (public raw files, no private access).
  4. `mfluidmusic/M.-OS-Mochiichao-Chrome-Version-` — PUBLIC, "Mochiichao 3d Chrome Version", default branch `main`, 54 files in tree, size 168. READ and searched in full (public raw files, no private access).
- Search for "Mochii" returned 160 repos, none of them Mochiichao (unrelated projects named Mochii, Mochitest, etc.). Not counted.

### 1c. Repos NOT readable under this task's rule — list only, contents NOT read
- `mhvnsnt/Mochiichao-Diamond-Version-2d--mirror` (private). NOT cloned, NOT fetched, NOT read, per the task instruction (private repos: list only, do not bypass access). Its description says it is a backup of repo 3 above, so the public original was searched instead — but that is NOT a claim that the mirror's contents were verified, and if the mirror has diverged from the original, Mars pointing to it is still the one place this search could not check.
- All other 92 private mhvnsnt repos: listed by name/description only, contents NOT read, same rule. Two private repos whose names could in principle hide old game notes, but which were NOT read and are NOT claimed either way: `mhvnsnt/box-orphans` ("Box orphan backups 2026-10-14 (no-remote repos and loose folders)") and `mhvnsnt/google-drive-repo` ("Overflow and backup home for Google Drive contents"). If Mars's canon lives in a backup repo, one of these is the most likely shape — but this report does NOT claim they contain it, because they were not read.

### 1d. Local workdirs on this machine
- `~/workspace/mochiichao-work/` — the work clone `fresh-start/` and dozens of staging/clone dirs (`pages-build/`, `title-bg-work/`, `human-characters/`, `sprite-art/`, etc.) are all copies/clones of the same fresh-start repo or its staging work, NOT a separate older repo. The fresh-start clone's branches are PR/feature branches of the fresh-start repo (e.g. `feature/human-atlas-batch-1`, `feature/creature-mode-pass2`), not older canon branches.
- `~/workspace/goals/mochiichao-fresh-start-repo/files/` — goal canon/design docs, including `mochiichao-five-region-canon.md`, `trainer-teams-all-regions.md`, `story-fill-region1.md`, `story-fill-regions2-5.md`. Searched for personas below; these give progression structure (towns, dojo order, Syndicate HQ tower, Plateau) but no personal leader/Elite/admin personas beyond what CANON-FILL already reported.

## 2. Per-character findings — other repos only

A persona counts ONLY if the source actually describes characteristics, personality, or a basis. A name + a team + a badge is NOT a persona. No Pokemon name, art, or dialogue was used as an answer. No placeholder was promoted.

### 2a. Dojo leaders — 2 thin partial personas found, 0 full personas, in the pre-rename original only

**FINDING 1 — Master Lin, alternate older version (PARTIAL persona, but NOT the fresh-start Dojo 1 and NOT Dojos 2–7).**
- Source: `mfluidmusic/Mochiichao-Diamond-Version-2d-`, file `src/world/Maps.ts`, map `"binarywoods"`, line 206 (in the fetched copy; the file's own `masterlin` entry).
- Exact text: "I am Master Lin, keeper of the Binary Woods Dojo." / "The silk weavers and data-spinners are my domain." / "Defeat me and earn Root.Chop — then these brambles shall part before you!"
- Battle data in the same entry: `isDojo: true`, badge `"Silk Badge"`, team Cocoonode (id 17, Bug) + Squirmite (id 4, Bug), reward 1200.
- Why this is only partial: it gives a place (Binary Woods), a domain (silk weavers / data-spinners), and a gate (brambles part), but no personality trait, no basis ("based off of"), no intro/defeat/after set, and no link to Dojos 2–7. It also CONFLICTS with fresh-start Dojo 1 (Master Lin, Core Fragment, Dreadtoise 039 Lv14, Silicon Town) — different badge, different team, different dojo name. Treat this as an older alternate Lin, not as fresh-start canon, unless Mars says otherwise.

**FINDING 2 — Master Terra, Crag-Peak Dojo (PARTIAL persona, thin).**
- Source: `mfluidmusic/Mochiichao-Diamond-Version-2d-`, file `src/world/Maps.ts`, map `"cragpeak"`, lines 253–260 (in the fetched copy; the `masterterra` entry).
- Exact text: "Welcome to Crag-Peak Dojo." / "Our Mochiichao hit like an earthquake!"
- Battle data in the same entry: `isDojo: true`, badge `"Quake Badge"`, team Duneclaw (id 8, Earth, moves Earthquake / Crunch), reward 2000.
- Why this is only partial: it gives a place (Crag-Peak City, built into the mountain's data blocks, per the Climber NPC in the same map), a style (earthquake hits), and a badge, but no personality trait, no basis, no dialogue set, and no dojo number. Terra is NOT in the fresh-start repo's Dojo 1–8 list, and "Terra" in the human lane is a different character (Terra, current = Warp A) — do NOT merge them on name alone.

**NOT personas — same original repo, for the record:**
- `src/world/FullWorldMaps.ts`, lines 266 and 629 (fetched copy): Master Lin (Dojo 1, "You've come far, young trainer." / "Let us begin.", Dreadtoise, Core Fragment) and Master Falk (Dojo 2, "The winds favor the swift!", Sproutle placeholder, Wind Fragment) — these are the SAME entries as fresh-start, already known, not new canon from another repo. Falk's full dialogue was separately approved by Mars on 2026-10-26; that approval is not from this repo.
- `src/world/FullWorldMaps.ts`, line 571: Champion Mythar ("I am Mythar. The end of all challengers.", Aquari-OS 003 Lv65) — same as fresh-start, not an Elite Four persona.
- `src/world/Maps.ts`, line 179: Hacker Grunt ("The Dojos are CHAINS. We're breaking them ALL." / "The H is freedom. You'll understand... or you'll lose!") — a grunt, not a leader, not promoted.
- `src/world/Maps.ts`, line 232: Hacker Block ("Stop! This route is under Syndicate lockdown!") — a one-line guard, not a leader, not an admin.

**FINDING 3 — Flora Master Lin, Chrome version (name + role only, NOT a persona).**
- Source: `mfluidmusic/M.-OS-Mochiichao-Chrome-Version-`, file `Chrome_v2/src/components/Interiors.tsx`, `FloraDojo` function, lines ~107–115 (fetched copy).
- Exact data: NPC name "Flora Master Lin", role `"Dojo Leader"`, archetype `"Elite"` (in this codebase `Elite` means hostile/challengeable, per `ModularNPC.tsx` line 23: `isHostile = archetype === "Elite"` — it is NOT the Elite Four), with two acolytes: Acolyte Ren ("Flora Dojo Student") and Acolyte Lin ("Flora Dojo Defender"). Interior: forest, green sparkles, no dialogue lines, no team, no personality, no basis in the file.
- Why this is NOT counted as a persona: a forest dojo, a title, and a challenge flag are not characteristics or a basis. "Flora Master Lin" also shares the name Lin with Master Lin — do NOT merge them on name alone; Chrome's Lin has no badge, no team, and no dialogue to compare.

**FINDING 4 — Shaman Master Dhir, Chrome version (NOT a dojo leader, NOT Elite Four, NOT an admin).**
- Source: same Chrome repo, `Interiors.tsx`, `ShamanSanctuary` function, lines ~160–165 (fetched copy).
- Exact data: name "Shaman Master Dhir", role `"MochiiMaster"`, archetype `"Elite"` (same hostile-flag meaning as above), with Occultist Rae ("Numerologist") and Mystic Zinn ("Astrologer") nearby. No dialogue, no team, no personality, no basis.
- Recorded only so it is not mistaken for an Elite member later: a "Master" title in Chrome is not an Elite Four seat.

### 2b. Elite Four — 0/4 personas found in any other repo
- No file in either mfluidmusic repo contains "Elite Four", an Elite Four seat, an Elite member name, an Elite theme, or an Elite team. The word "Elite" in Chrome is only the NPC archetype flag above.
- `mochiichao-five-region-canon.md` (goal files) mentions "Elite Four, then Champion" and "Mainframe Plateau — Elite Four, then Champion" as progression structure (lines 7, 145, 197, 255, 302 in that file), with no names, themes, teams, or personas. That is structure, not a persona, and is not counted.
- The fresh-start lane file `trainer-teams-all-regions.md` (Water / Chrome / Flame / Umbral, levels 50–54, all "[NAME GAP]") remains the only Elite Four team source, and it is lane-written, not Mars-written canon — see CANON-FILL-2026-10-26.md.

### 2c. Syndicate admins — 0/10 personas found in any other repo
- No file in either mfluidmusic repo labels anyone "Syndicate Admin", "Admin", "Commander", or "Executive", and no file gives an admin name, theme, team, or dialogue.
- Syndicate mentions found, none of which is an admin persona:
  - Original repo, `src/components/views/ShopView.tsx` line 10 and `HubView.tsx` line 72: "Syndicate Kiosk" / "A sketchy syndicate-brand capture device" (Luigi Cube shop branding) — a shop label, not a person.
  - Original repo, `Maps.ts` line 232: "Stop! This route is under Syndicate lockdown!" (Hacker Block) — a lockdown line, not an admin.
  - Chrome repo, `App.tsx` line 986: "Phase 49: The Syndicate Safari Zone (Exterior Biome - Escapist Tag)" with biome `castagnoli_exterior` — a biome tag, not a person.
  - Goal file `mochiichao-five-region-canon.md`: Syndicate HQ tower in Central City, Syndicate occupying a memorial tower in Pale Town, Syndicate as the Region 1–4 antagonist arc — structure, not a person.
- The fresh-start lane file's "HQ Commander — [NAME GAP]" (team 006/043/027 Lv34) and Operatives Rook/Slate/Onyx (placeholders, not canon) remain the only admin-adjacent slots, and they are lane-written — see CANON-FILL-2026-10-26.md.

### 2d. Hacker leader — 0 personas found in any other repo
- Only Hacker Grunts and the one-line Hacker Block above. No hacker leader name, team, dialogue, or personality in either other repo. Mars's direction for the hacker leader (sinister, evil, competent mix of Jesse and James tropes, original character, not a copy) is new Mars input from 2026-10-26 ~12:10 CDT, not found in any repo searched. Name help for this character is in section 4 below.

### 2e. Trainer personas / "based off of" notes — none found
- No file in either other repo contains "based off", "based on", "inspired by", or a "persona" field for a dojo leader, Elite member, or admin. The only "based" hit in the original repo is a code comment in `SaveMenu.tsx` line 21 ("Generate a Skyrim-like label based on location") — a UI label, not a character basis.
- No file in either other repo gives a character's basis (e.g. "based off of X") for any trainer, leader, or admin.

## 3. Counted summary
- Dojo leaders with a FULL persona in other repos: 0/8 = 0%.
- Dojo leaders with a THIN PARTIAL persona in other repos: 2 (Master Lin alternate version, Master Terra) — neither maps cleanly onto fresh-start Dojos 2–7, neither has a personality trait or a basis, neither has a dialogue set. Counted as partial only, not as filled.
- Dojo leaders with name + role only in other repos: 1 (Flora Master Lin, Chrome) — NOT counted as a persona.
- Elite Four members with a persona in other repos: 0/4 = 0%.
- Syndicate admins with a persona in other repos: 0/10 = 0% (count 10 is Mars's 2026-10-26 lock; no admin persona exists for any of the 10 in other repos).
- Hacker leader with a persona in other repos: 0/1 = 0%.
- Total personas found in other repos that Mars could adopt as-is for Dojos 2–7 / Elite Four / admins: 0. Total thin partial sketches that could inspire a Mars decision: 2 (Lin alternate, Terra), both flagged above as older/alternate, not fresh-start canon.
- Bottom line, plainly: Mars's memory of writing detailed leader/Elite/admin personas is NOT confirmed by any readable other repo. The only other Mochiichao repos that exist on GitHub are the pre-rename original (48 files, mostly the same game as fresh-start) and the Chrome 3D version (54 files, a different engine, almost no trainer canon). The one place not checked is the private mirror (and, by name only, the private backup repos `box-orphans` and `google-drive-repo`) — if Mars wrote the personas somewhere, and they are not in his own notes outside this machine, those private backups are the remaining place to point to.

## 4. Name help — OPTIONS ONLY, NOT canon, NOT locked

### 4a. Hacker leader — 7 original name options
Direction (Mars, 2026-10-26 ~12:10 CDT): sinister, evil, competent mix of Jesse and James tropes — flamboyant showmanship and a partner-style double act energy, but actually effective, not bumbling — as an ORIGINAL Mochiichao character, not a copy. None of these names is a Pokemon character name, and none is locked. Mars asked for help coming up with names for unnamed characters; these are options for him to pick, change, or reject.
1. **Vex Kade** — "Vex" is short, sharp, and sounds like a glitch or a taunt; "Kade" gives it a surname a boss would actually use. Fits a hacker who enjoys annoying the player and then wins anyway.
2. **Silas Vane** — "Silas" reads cold and patient, "Vane" reads like a weather vane / a direction-setter. Fits a competent planner who is always one step ahead, not a comic henchman.
3. **Marlowe Quinn** — "Marlowe" has a noir showman feel, "Quinn" is quick on the tongue. Fits the Jesse-and-James performance side — a leader who talks a big game and can back it up.
4. **Jett Corbin** — "Jett" is fast and sleek, "Corbin" is harder and more corporate. Fits a Syndicate-adjacent hacker who moves fast and leaves clean code behind.
5. **Vesper** — one name, no surname needed, evening/shadow connotation. Fits a sinister figure who shows up after dark, in the "pop up" style Mars likes, and whose name alone sounds like a warning.
6. **Locke Ferrum** — "Locke" is a lock (and a lock-breaker), "Ferrum" is iron. Fits a security-breaker boss: he does not just hack, he breaks into systems and holds them.
7. **Ryn Vale** — short, sleek, and easy for a nameplate and for dialogue ("Ryn" reads in one beat). Fits a younger, sharper hacker leader who is underestimated until the fight starts.
- Names deliberately NOT used, to avoid collisions with existing canon/lane placeholders: Cipher, Rook, Slate, Onyx, Nyx, Kest (all appear as lane placeholder operatives/acolytes), Hex (existing character), and any Pokemon character name.

### 4b. Named nurse — 3 original name options
Mars proposed Nurse Faye or Nurse Jen (2026-10-26 ~12:10 CDT). Pokemon's nurse is Nurse Joy — Joy is NOT proposed here, do not use it. Mars said "whatever three letter name works": Jen is 3 letters, Faye is 4 letters, so the count matters if Mars wants a strict 3-letter name.
1. **Nurse Jen** — Mars's own proposal, 3 letters, fits the strict 3-letter note, clean, easy on a nameplate, no collision with existing canon. If Mars wants a 3-letter name, this is the direct fit.
2. **Nurse Faye** — Mars's own proposal, 4 letters, softer sound, fits if Mars does not mind breaking the 3-letter note. If Mars picks Faye, the "three letter" note is dropped for this character.
3. **Nurse Ada** — an extra original option, 3 letters, fits the strict 3-letter note, no collision with existing canon, and a different sound from Jen if Mars wants a second 3-letter choice. NOT a Mars proposal — offered only as an alternative.
- None of these is locked. Final pick (Jen vs Faye vs Ada) is still Mars's, and the nurse's face/hair, outfit, locations, and team-or-no-team decision are still open and are NOT covered in this report's name options.

## 5. What this report does NOT cover, by task instruction
- Representation characters: Mars said he will do representation in his next message. No representation character, track, trait, or role is discussed in this report.
- No repo edit, no PR, no publish, no private clone, no private content read. All "other repo" findings above are from the two public mfluidmusic repos, fetched as public raw files, with file and line citations in the fetched copies.
- No name in section 4 is canon. No persona in section 2 is claimed as fresh-start canon unless Mars adopts it.

## ADDENDUM — correction to section 2d (found on re-check of the Chrome grep, 2026-10-26)
The first Chrome grep missed the faction-lore comment block in App.tsx because it was outside the first file set searched. This does NOT change the Dojo / Elite / admin counts (still 0 full personas there), but it DOES add one antagonist persona that section 2d incorrectly reported as 0:

**FINDING 5 — Hacker faction leader persona: Luigi Castagnoli (Chrome version, antagonist basis, NOT the new Hacker leader).**
- Source: `mfluidmusic/M.-OS-Mochiichao-Chrome-Version-`, file `Chrome_v2/src/App.tsx`, lines 540–541 (fetched copy).
- Exact text: "FACTION LORE: 'The Hackers' are a hostile organization marked by a stylized 'H' logo (electric bolts with painted ends). They are led by Luigi Castagnoli, an Italian cartel-boss archetype. Luigi is a twisted anti-hero; he preaches that Mochiichao are enslaved by the government and players, and must be 'liberated'. However, his hypocrisy is that he captures the rarest Mochiichao and traps them on his private, high-class poacher island for billionaires to hunt."
- Narrative pacing in the same block (line 541): if Badges = 0 and Has seen Branded = false, act normal; if Badges = 0 and Has seen Branded = true, NPCs whisper rumors of animal abuse and missing Mochiichao; if Badges >= 1, Hackers aggressively step out of the shadows and their dialogue reflects anger that the player is participating in the 'enslavement' system; late-game lore reveals the dark truth of Luigi's island.
- Why this matters and why it does NOT fill the Hacker leader slot: this is a basis/personality for Luigi as the Hacker faction's leader in the Chrome version — Italian cartel-boss archetype, twisted anti-hero, liberation preacher, poacher-island hypocrite — which matches the fresh-start locked canon that Luigi is the Syndicate boss / island former boss. It is NOT a persona for the NEW, separate Hacker leader Mars asked for on 2026-10-26 (sinister, evil, competent Jesse+James-tropes leader, name still open, section 4a options still stand). Do NOT promote this into the Hacker leader slot, and do NOT treat it as an Elite or admin persona.
- Corrected count: antagonist faction-leader personas found in other repos: 1 (Luigi, Chrome). Dojo leaders with a full persona: still 0/8. Elite Four with a persona: still 0/4. Syndicate admins with a persona: still 0/10. New Hacker leader with a persona: still 0/1.
