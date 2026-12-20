# Canon fill — Human Characters lane Mars-only questions — 2026-10-26

Read-only search, staged report only. NO commit, NO PR, NO repo edits, nothing invented.
Rule applied throughout: a name / team / dialogue only counts as FILLED if it is in
the game's own files. A lane doc's placeholder, a Pokemon character, a fan guess,
or a plausible fit does NOT count. Where canon is silent, contradictory, or only
implies something, that is stated plainly and the question stays Mars-only.

## Headline answer to Mars's 2026-10-26 ~11:46 CDT belief

Mars is PARTLY right, and the file he is probably remembering is real:
`~/workspace/goals/mochiichao-fresh-start-repo/files/trainer-teams-all-regions.md`
(World Builder lane, 2026-10-25) DOES list, for all 5 regions, dojo themes,
badge names, creature teams (species IDs + levels + rewards + AI profile),
Elite Four themes / teams / order, and a long trainer-class list.
BUT it does NOT fill the Mars-only questions, because that same file says,
in its own header (lines 45-51):

- "KEEP = trainer already in `FullWorldMaps.ts`" / "REPLACE = existing
  placeholder team replaced"
- "Route trainer personal names are original placeholders, not canon —
  main may rename them without changing the team."
- "Dojo leader, Elite, and Champion names that are not canon are
  [NAME GAP], not invented canon."

So: themes, badges, and teams are in that file for most leaders/Elite.
Names and full dialogue are NOT in it — they are [NAME GAP] / ROSTER GAP
in that file itself. Nothing in this report promotes a placeholder,
a lane-written line, or a Pokemon name into Mochiichao canon.

## What was searched (deep + older)

1. `~/workspace/mochiichao-work/fresh-start/` — the work clone of
   `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` — current
   `src/world/FullWorldMaps.ts`, `src/world/GameData.ts`,
   `src/lib/species.ts`, `src/lib/global_roster.json`, plus the
   earliest history in that same repo: Initial commit `e595fb6d`
   (2026-05-11) and project init `62a6f5dc` (2026-05-11), which
   already contain `FullWorldMaps.ts` with Lin, Falk, Castagnoli,
   Champion Mythar, and Center Nurse (see citations below).
   The fresh-start rename did NOT create a separate history: the
   repo history runs 2026-05-11 → 2026-10-14 rules → 2026-10-23/24
   decomp submodules → 2026-10-25 work. There is no older
   Mochiichao repo history on this machine beyond that.
2. `~/workspace/mochiichao-work/human-characters/` — `CANON-HUMAN-CHARACTERS.md`,
   `CONVERSATION-LOG-2026-10-25.md`, `CHECKPOINT-2026-10-26.md`,
   `GAP-FILL-PACKAGE-2026-10-26.md`, `GAP-FILL-REPORT-2026-10-26.md`,
   `REPRESENTATION-CANON.md`, `GAP-STRUCTURES-2026-10-26.md`.
3. `~/workspace/goals/mochiichao-fresh-start-repo/files/` — all canon/design
   docs, especially `trainer-teams-all-regions.md`,
   `story-fill-region1.md`, `story-dialogue-regions2-5-full.md`,
   `mochiichao-five-region-canon.md`,
   `five-region-progression-wiring-master.md`,
   `implementation-values-canon-fill-plan.md`, `representation-canon.md`.
4. Other workdirs on this machine: `~/workspace/mochiichao-work/` was listed
   in full. Its other clones (`pages-build/main-clone*`, `*-clone`,
   `human-atlas-pr-clone`, etc.) are copies of the same fresh-start repo,
   not a separate older Mochiichao repo, and were not treated as new canon.
   GitHub API list (2026-10-26, authenticated as mhvnsnt) shows one
   other Mochiichao repo: `mhvnsnt/Mochiichao-Diamond-Version-2d--mirror`
   (private=True). It was NOT searched: the GitHub connector helper used
   here only lists repos, it does not fetch contents, and this task
   forbids bypassing access. If the detailed list Mars remembers lives
   in that mirror, or in notes outside this machine, Mars needs to point
   to it — it is not in any file searched here.
5. NOT searched as Mochiichao canon: Pokemon decomp trainer files
   (e.g. `decomp_heartgold_trainers.json`, which contains Pokemon's
   Falkner — a Pokemon character, not a Mochiichao answer), and
   unrelated Mars repos (e.g. western-heart, wrestling-game).

## Per-question verdicts

### 1. Dojo leaders 2–7 — PARTIALLY FILLED (theme / badge / team in a lane doc; name + full dialogue still Mars-only)

- FILLED from game code, Dojo 2 only: `src/world/FullWorldMaps.ts`,
  `DOJO_2` ("Aero Dojo — Wind Wing"), `master_falk` at line ~660 in
  the current file and line 629 in the 2026-05-11 init commit
  `62a6f5dc`: name "Master Falk", dialog ["The winds favor the swift!"],
  reward 1500, badge "Wind Fragment", `isDojoBoss: true`.
  WARNING — team is a placeholder in that same code entry: single
  creature 038 Sproutle, Grass, Lv20, move Razor Leaf. That is the
  wrong theme for an Aero dojo, and `trainer-teams-all-regions.md`
  line 112 marks it "(REPLACE placeholder)" with a replacement Aero
  team: 019 Lv18, 020 Lv19, 021 Lv20, reward 1500. The replacement
  team is lane data, NOT Mars-confirmed as final, and Falk's full
  before/after dialogue is only in the lane-written
  `story-fill-region1.md` Beat 4 ("Wind does not ask permission.
  Neither do I." / "Take the Wind Fragment. The sky is a road too…"),
  not in game code. So Dojo 2 = name + theme + badge + 1 dialogue
  line in code; team + full dialogue still need Mars's confirmation.
- FILLED from lane doc only, Dojo 3–7 (NOT game code, names are gaps):
  `trainer-teams-all-regions.md` R1-041, R1-044, R1-047, R1-050, R1-053:
  - Dojo 3 Chrome, badge Neon Fragment, team 005 Lv23, 033 Lv23, 034 Lv24, reward 2000 — leader "[NAME GAP: Neon]"
  - Dojo 4 Strike, badge Strike Fragment, team 029 Lv29, 030 Lv30, 031 Lv30, reward 2200 — leader "[NAME GAP: Market]"
  - Dojo 5 Umbral, badge Umbral Fragment, team 043 Lv33, 028 Lv33, 009 Lv34, reward 2400 — leader "[NAME GAP: Central]"
  - Dojo 6 Water, badge Water Fragment, tech Wave-Ride, team 023 Lv37, 025 Lv37, 003 Lv38, reward 2600 — leader "[NAME GAP: Harbor]"
  - Dojo 7 Flame, badge Flame Fragment, team 012 Lv41, 045 Lv41, 046 Lv42, reward 2800 — leader "[NAME GAP: Ember]"
  - Acolytes for each dojo are also listed in that file (e.g. Volt/Alloy,
    Jab/Kick, Shade/Dusk, Tide/Surf, Cinder/Blaze), but the file's own
    header says personal names there are placeholders, not canon.
  - Dojo 1, for reference, IS in game code: `FullWorldMaps.ts` DOJO_1,
    Master Lin, Dreadtoise 039 Lv14, badge Core Fragment, reward 1500.
- STILL MARS-ONLY for Dojo 3–7: name, full dialogue (intro / defeat /
  after). Dojo 2 team + full dialogue also still need Mars's yes.
  Count: 1/6 leaders near-filled (Falk, name/theme/badge), 5/6
  theme/badge/team only, 0/6 with a Mars-confirmed full dialogue set.

### 2. Elite Four, 4 seats in order — PARTIALLY FILLED (theme / team / order in a lane doc; names + dialogue still Mars-only)

- FILLED from lane doc only: `trainer-teams-all-regions.md` R1-057 to
  R1-060, Mainframe Plateau, in order:
  - Elite 1 Water: 003 Lv50, 025 Lv50, 028 Lv51, reward 5000
  - Elite 2 Chrome: 006 Lv51, 034 Lv51, 023 Lv52, reward 5500
  - Elite 3 Flame: 012 Lv52, 046 Lv52, 045 Lv53, reward 6000
  - Elite 4 Umbral: 009 Lv53, 043 Lv53, 028 Lv54, reward 6500
  All four are "[NAME GAP]" in that file. Regions 2–5 Elite teams are
  listed the same way in that file (R2-040 to R2-043, R3-038 to R3-041,
  R4-039 to R4-042, R5 Elite tables), also all [NAME GAP].
- Dialogue in `story-fill-region1.md` Beat 8 is generic and unnamed
  ("I guard the door…" / "I guard the stairs…" / "I guard the hall…" /
  "I guard the champion's door…"), with the file itself saying
  "names are ROSTER GAP except Hex — Mars to name the four, do not
  invent them here." That is lane-written placeholder dialogue, NOT
  Mars canon, and it does not fill any Elite name.
- CONFLICT, not resolved here: after the Elite Four,
  `trainer-teams-all-regions.md` R1-061 and `story-fill-region1.md`
  Beat 8 name Champion Hex (6-creature team, Lv55–57, reward 10000),
  while game code `FullWorldMaps.ts` has `champion_mythar`
  (single Aquari-OS 003 Lv65, reward 10000, badge "Champion",
  dialog "I am Mythar. The end of all challengers.") and
  `trainer-teams-all-regions.md` R5-047 names "Grand Champion Mythar"
  (331 Lv100 + 003/046/043/028/021 Lv100, reward 20000). The lane's
  later canon (Human Characters lane, 2026-10-26) treats Grand
  Champion Mythar as the true final, NOT a Region 1 Elite Four
  member. Which Champion follows the Region 1 Elite Four is therefore
  still a Mars decision — this report does not pick one.
- STILL MARS-ONLY: all 4 Elite names, all 4 full dialogue sets,
  and the Champion-after-Elite conflict above.

### 3. Hacker leader — STILL MARS-ONLY

- Searched, nothing found: game code has only "Hacker Grunt"
  (`FullWorldMaps.ts`: Kittember 010 Lv12, reward 350, dialog "The
  woods belong to the Liberation Front now!"). `story-fill-region1.md`
  Beat 4 has a Hacker cell at the docks that is dialogue-only there
  ("The docks are ours now…"), battle later, no leader, no name,
  no leader team. `trainer-teams-all-regions.md` has Hacker Grunt
  and Hacker Grunt — Vex, no leader entry. No file names a Hacker
  leader, gives a leader team, or gives leader dialogue.
  Do NOT promote a grunt into a leader.

### 4. Named nurse / healer — PARTIALLY FILLED (role + heal dialogue in code; personal identity still Mars-only)

- FILLED from game code: `FullWorldMaps.ts` MOCHIIPLEX_1, `healer_1`,
  present since the 2026-05-11 init commit (line 183 there):
  name "Center Nurse", sprite, `isHeal: true`, dialog
  ["Welcome to the MochiiPlex!", "Let me heal your Mochiichao…",
  "All done! Take care!"]. `five-region-progression-wiring-master.md`
  lines 173, 203 and 429 confirm the pattern: MochiiPlex interior,
  nurse + clerk, "Heal NPC: nurse, full heal, no battle."
  `story-fill-region1.md` Beat 3 gives a longer lane-written nurse
  line ("Welcome to the MochiiPlex. Your team is tired? Rest here.
  It is free, and it is always free.") — lane wording, not game code.
- STILL MARS-ONLY for a NAMED nurse character: no personal name
  anywhere searched ("Center Nurse" is a role title, not a person),
  no face/hair, no outfit beyond the role sprite, no location list
  beyond the one MochiiPlex, and no team — the heal NPC explicitly
  does not battle. Mom is a separate healer role in code
  (`FullWorldMaps.ts` mom, `isHeal: true`), not the named nurse.

### 5. Dojo 8 team — PARTIALLY FILLED, WITH A CONFLICT (two candidate teams, neither labelled Luigi's Dojo 8 team)

- Candidate A, island team, in game code since 2026-05-11:
  `FullWorldMaps.ts` CASTAGNOLI_ISLAND, `luigi_castagnoli`:
  single Oblivirex 009 Lv48, move Crush, reward 5000,
  badge "Island Key", `isVillainBoss: true`, dialog "Ah, the famous
  trainer. I've heard SO much about you." The indoor copy
  (`luigi_indoor`, Luigi's Mansion) is identical.
- Candidate B, separate Dojo 8 team, in lane doc only:
  `trainer-teams-all-regions.md` R1-056, "Syndicate Boss —
  [NAME GAP: Silicon return]", Dojo 8 Mythic, badge Final Fragment,
  opens Victory Route, team 046 Lv45, 003 Lv46, 002 Lv46, 028 Lv47,
  reward 4000, plus acolytes Cipher (044/002 Lv43) and Rune
  (045/003 Lv44) at R1-054/R1-055. Rematch version R1-076:
  003 Lv67, 046 Lv67, 002 Lv68, reward 4500.
- Why this does NOT answer the question: neither candidate is
  labelled as Luigi Castagnoli's Dojo 8 team. Candidate B's leader
  is a [NAME GAP], and it predates / does not mention the
  2026-10-26 locked reveal (Luigi as Mysterious Figure at Dojo 8,
  two dialogue branches, comeback out of retirement, in
  `CANON-HUMAN-CHARACTERS.md` lines 90-99). `story-fill-region1.md`
  Beat 7 gives Dojo 8 Syndicate-boss dialogue (before: "You have
  followed us across the whole Mainframe… Now you will stop, here…";
  after: "Take the last badge. Victory Route is open. The Plateau
  is waiting. Hex is already there.") — again unnamed, lane-written.
- STILL MARS-ONLY: does the island team carry over to Dojo 8, or
  is Candidate B (or a third team) Luigi's Dojo 8 team? Mars must
  confirm; this report does not assume carry-over.

### 6. Syndicate admin count / names / themes / teams / dialogue — PARTIALLY FILLED (one HQ Commander team slot + operative placeholders; count + names still Mars-only)

- No canon admin count anywhere searched. No file labels anyone
  "Syndicate Admin".
- Closest in lane doc: `trainer-teams-all-regions.md` R1-022,
  "HQ Commander — [NAME GAP]", Central HQ Top, Aggressive,
  team 006 Lv34, 043 Lv34, 027 Lv34, reward 1200 — a team slot with
  no name, no theme, no dialogue. That is a slot, not an admin.
- Operatives in that file (Rook, Slate, Onyx in Region 1; Kest, Nyx
  in Region 2; others in later regions) are personal names that the
  file's own header says are placeholders, not canon, and they are
  called "Syndicate Operative", not "Admin". They do NOT fill the
  admin question, and their names must not be promoted to canon.
- Game code has no Syndicate admin / operative / commander NPC at
  all (grep of `FullWorldMaps.ts` for admin/commander/operative
  returns nothing; Syndicate presence in code is only via Luigi's
  `isVillainBoss` flag and Hacker Grunt dialogue).
- STILL MARS-ONLY: admin count, admin names, themes, teams, dialogue.

### 7. Cowboy Farmer Kid / Bob party — PARTIALLY FILLED (shape only; species still Mars-only)

- FILLED on shape: `CANON-HUMAN-CHARACTERS.md`, "COWBOY FARMER KID —
  THE LIAR" (Mars, 2026-10-25, identity locked 2026-10-26): comedic
  character, claims 30 / looks 10, battle has "REALLY STRONG
  creatures…, ALL his party slots filled, all well trained, and he
  is HARD to defeat." Name/identity locked: Cowboy Farmer Bob
  before defeat, Cowboy Farmer Kid after, with the allusion-only
  story (never stated explicitly in dialogue).
- STILL MARS-ONLY, explicitly: that same canon section says
  "Party species NOT yet chosen — do not invent them here; they go
  in his data entry when Mars picks them." No species list for
  Cowboy appears in game code (grep of `src/` for cowboy returns
  nothing), in `trainer-teams-all-regions.md`, or in any canon doc
  searched. The representation-canon transcript (2026-10-26) also
  records Mars saying "Cowboys party we haven't talked about."

### 8. First representation character pick — STILL MARS-ONLY

- Rules are LOCKED (`REPRESENTATION-CANON.md`, status LOCKED by Mars
  2026-10-26; copied to `goals/.../files/representation-canon.md`):
  two tracks only (really generic background NPC who just exists,
  OR really cool named character), trait lives in visual identity /
  design / team / dialogue style / relationships, NEVER diagnosed
  straight up in spoken dialogue, never one token per trait, no
  stat penalty, no cure as reward. Scope categories are listed
  (non-binary, androgynous, gay/lesbian, asexual, disabled /
  prosthetic / wheelchair / amputated, skin-disorder, mental-disorder).
- No pick anywhere searched: no file names a first representation
  character, a track, a trait, or a role/job for that character.
  The canon doc's checklist ends with "Sheet shown to Mars first"
  (unchecked). This is a Mars decision, not something canon fills.

### 9. New player presets beyond A/B/C/D — STILL MARS-ONLY

- FILLED on the current system: `representation-canon.md` lines
  77-82 — Pokemon-files way, Mom follows the player pick
  (A Black, B East Asian, C Latina, D White), no separate
  parents-race selector; "Adding more races means adding more
  player presets, with Mom following the preset, not a new parents
  menu — and only presets Mars names."
- No new preset is named anywhere searched. Mars's own quoted words
  in that file are undecided ("I don't know how we should do that…
  black white and Hispanic is kind of covering most of the skin
  tones"). So: stay at 4, or name new presets — still Mars's call.

## Trainer classes / ranger types (Mars's "type of trainer / ranger" point)

- The detailed class list Mars may be remembering is in
  `trainer-teams-all-regions.md`: Youngster, Lass, Hiker, Bug Catcher,
  Woods Walker, Hacker Grunt, Dockhand, Miner, Cave Runner, Tunnel
  Guard, Tower Keeper, Syndicate Operative, Market Vendor, Arcade
  Runner, HQ Guard, HQ Commander [NAME GAP], Preserve Ranger,
  Lab Guard, Ruins Runner, Veteran, Acolyte, and region variants.
  Again, per that file's header, personal names attached to those
  classes are placeholders, not canon — EXCEPT the KEEP trainers
  already in game code: Youngster Jay (038 Lv5), Lass Amy (001 Lv4),
  Hiker Dan (007 Lv6), Bug Catcher Rick (current code: 004 Squirmite
  Lv3; trainer-teams file lists 016 Lv3 — ID difference noted, not
  resolved here), Hacker Grunt (010 Lv12), Acolytes Ken (007 Lv8),
  Ren (004 Lv9), Shin (001 Lv10), Ryu (038 Lv11), Junk Warlord Krix
  (005 Lv24), Capt. Neri (boat captain, dialogue only).
- No file gives a leader a "ranger" trainer class, or an Elite member
  a trainer class, beyond the Elite AI profile in the trainer-teams
  file. "Preserve Ranger" is a route-trainer class in that file
  (Wren/Ash in Region 1, lane placeholders), not a leader type.

## Counted summary (per Mars's percentage rule)

Questions counted as the 9 grouped Mars-only questions above:

- FILLED FROM CANON: 0/9 = 0%
- PARTIALLY FILLED: 6/9 = 67% — Dojo leaders 2–7, Elite Four,
  named nurse (role only), Dojo 8 team (two conflicting candidates),
  Syndicate admins (one HQ Commander team slot only), Cowboy party
  (shape only: full, strong, hard)
- STILL MARS-ONLY: 3/9 = 33% — Hacker leader, first representation
  character pick, new player presets beyond A/B/C/D

Sub-counts that matter more than the headline: Dojo leaders
1/6 near-filled (Falk, name/theme/badge in code, team + full
dialogue unconfirmed), 5/6 theme/badge/team only in a lane doc,
0/6 with a Mars-confirmed full dialogue set; Elite Four 0/4 named,
0/4 with a Mars-confirmed dialogue set; Cowboy species 0 chosen.

## What Mars still needs to give (and what he does NOT need to re-give)

- DOES NOT need to re-give: Dojo 2 name/theme/badge (Falk, Aero,
  Wind Fragment, in code since 2026-05-11); Dojo 3–7 themes/badges/
  teams as listed in `trainer-teams-all-regions.md` IF he accepts
  that lane doc's teams as final — he only needs to confirm them,
  not invent them again; Elite Four themes/teams/order as listed
  there, same confirmation-only caveat; Cowboy party shape (full,
  strong, hard); Center Nurse role + heal dialogue in code.
- DOES need to give: Dojo 3–7 names + full dialogue; Dojo 2 team
  confirmation (code Sproutle placeholder vs lane Aero team) +
  full dialogue; Elite Four names + full dialogue + the
  Champion-after-Elite conflict (Hex vs Champion Mythar vs Grand
  Champion Mythar); Hacker leader name/theme/team/dialogue;
  named nurse personal name/face/hair/outfit/locations/team-or-no-team;
  Dojo 8 team confirmation (island carry-over vs Candidate B vs new);
  Syndicate admin count + names/themes/teams/dialogue;
  Cowboy party species list; first representation pick
  (track + trait + role/job); new presets, if any, or "stay at 4".
- If Mars points to the private mirror
  (`mhvnsnt/Mochiichao-Diamond-Version-2d--mirror`) or to notes
  outside this machine as the place he wrote the detailed list,
  that source was NOT searched here (see "What was searched" §4)
  and should be checked next — it is the one place this search
  could not reach.

## Files searched (for audit)

Game code: `fresh-start/src/world/FullWorldMaps.ts`,
`fresh-start/src/world/GameData.ts`, `fresh-start/src/lib/species.ts`,
`fresh-start/src/lib/global_roster.json`, and those files at init
commit `62a6f5dc` (2026-05-11); git history of the fresh-start repo
(2026-05-11 → 2026-10-26, 5413 commits reachable, rename did not
fork history). Lane canon: `human-characters/CANON-HUMAN-CHARACTERS.md`,
`CONVERSATION-LOG-2026-10-25.md`, `CHECKPOINT-2026-10-26.md`,
`GAP-FILL-PACKAGE-2026-10-26.md`, `GAP-FILL-REPORT-2026-10-26.md`,
`REPRESENTATION-CANON.md`, `GAP-STRUCTURES-2026-10-26.md`,
`gap-fill/*.json`. Goal docs: `goals/.../files/trainer-teams-all-regions.md`,
`story-fill-region1.md`, `story-dialogue-regions2-5-full.md`,
`story-fill-regions2-5.md`, `mochiichao-five-region-canon.md`,
`five-region-progression-wiring-master.md`,
`implementation-values-canon-fill-plan.md`,
`representation-canon.md`, `verified-100pct-audit.md` (grep only).
Not searched as canon: Pokemon decomp trainer JSONs (Pokemon names),
private mirror contents, any repo outside this machine.
