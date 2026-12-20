# Syndicate Admins — Structure + Per-Admin Fill (show-first proposal, NOT canon yet)

Date: 2026-10-26. Status: STAGED ONLY — no commit, no PR, no repo edits.
Order: Mars, 2026-10-26 ~14:05 CDT — fill in the Syndicate admin structure and
EXPLAIN FULLY, in prose (what the player sees, what happens, why), not a bare list.

Locked canon this proposal respects, and does not change:

- Syndicate admins = 10 named mid-bosses between grunts and boss, in different
  towns/regions. Count locked at 10 by Mars.
- Overall Hacker/Syndicate leader = Luigi Castagnoli. Decoy leader in front =
  Jax (ghost/poison/metal themes, Jesse+James mix, comedic surface, genuinely
  dangerous, actually competent). Luigi is the real leader behind the decoy.
- Syndicate arc = Regions 1–4. Region 4 is the most organised Syndicate region:
  it calls itself a research institute and is trying to open the Rift.
  Liberation Front in full = Region 5.
- Dojo leaders Lin, Falk, Tetsu, Kenji, PHANTOM (Umbral samurai oni mask, NOT
  Kage), Shizuku, Homura, Luigi. Elite: Umi, Gin, Hono, Yoru. Nurse: Faye.
- Roster: `~/workspace/mochiichao-work/fresh-start/src/lib/global_roster.json`
  (47 entries: 001–046 plus 331 Mythar). The roster has NO Ghost or Poison
  element — Umbral is the dark/ghost analogue, Chrome is metal, and poison is
  name-based only (Toxitacle). Admin themes below use Umbral/Chrome and the
  other roster elements, never an invented Ghost or Poison element.
- Cowboy/Falk/Lin teams are locked separately and are NOT admin teams. No admin
  team below copies one of those teams as a whole, and no admin team uses the
  Falk Aero line (019–021) or the Lin Flora/Chrome line (038–040) at all, so
  there is no mistaking an admin fight for a dojo fight.
- Roster typos noted, NOT edited (this file does not touch the roster):
  line 14, Tiidebiite's attack stat is written `"atk: 63` (missing closing
  quote, which breaks strict JSON parsing of the file); line 266,
  Pebblefist's HP is written `4-5`, not a single number. Pebblefist appears
  in one admin team below; that inclusion does NOT set its HP — the HP
  number stays a Mars-only item, exactly as in the Jax fight-teams proposal.

## 1. The Pokémon comparison — what the decomp files actually support

The brief's comparison set, checked where the decomp files enumerate it:

- Rocket: 4 executives. VERIFIED in the decomp in this pass:
  `pokeheartgold/src/trainer_data.c` names four executive trainer classes —
  Ariana, Archer, Proton, Petrel. (FireRed's `trainers.h` also carries an
  Ariana entry, consistent with the same four-executive shape.)
- Aqua 2, Magma 2, Galactic 3 base / 4 in Platinum, Plasma 7 sages plus a
  separate 3-person shadow group, Flare 5 scientists, Star 5 bosses: taken as
  the brief's comparison set. They were NOT re-derived from decomp code in
  this pass, because those games' admin classes are not enumerated the same
  way in the files checked, and this proposal does not invent a decomp
  citation for them. The point they establish does not depend on any single
  one of them being exact: no Pokémon game puts 10 named mid-bosses in one
  region. The largest single-region counts cluster at 4–7, and even Plasma's
  7 sages are spread across a whole region's story, not stacked in one town.

The lesson for Mochiichao is therefore not "copy a number" but "copy a
shape": a named mid-boss works because the player meets them rarely, in a
place that belongs to them, doing a job only they do, with a team that is
harder than the grunts around them and clearly weaker than the boss above
them. Ten of them only read that way if each one owns a different place and
a different job. Ten in one region would read as a crowd; ten spread across
a whole arc read as an organisation.

## 2. Recommended structure: (b) — 2 per Region 1–4, plus 2 central/roving = 10

RECOMMENDATION: option (b). Eight regional admins, two in each Syndicate
region, plus two central/roving admins who belong to the organisation as a
whole rather than to any one region. That is 2 + 2 + 2 + 2 + 2 = 10.

### What the player sees, region by region

In Region 1 the player has so far met grunts: interchangeable, funny or
menacing in the moment, forgettable the next route. Then, in Pale Town, the
tower is not held by another grunt. It is held by a named person who talks
like someone with a job to do, who knows what the tower is for, and who
fights with a team that has clearly been built rather than handed out. That
is the first time the story stops being "a gang" and starts being "an
organisation with posts". The player beats that admin, the tower opens, and
the story moves on — but the name sticks, because a name with a place
sticks in a way a grunt class does not.

Later in the same region, Central City, the HQ tower is the same lesson at
a larger scale. The player fights floor by floor through grunts, and at the
top there is not the boss — there is the tower's warden, the person who
actually runs the building day to day. Beating the warden frees the city,
and the player learns something important about how the Syndicate works:
the boss does not run the buildings. Named people do, and there are more
of them than the player has met. That gap — "I freed this city, but the
organisation is still out there" — is what carries the player into
Region 2, instead of the story feeling finished at the Region 1 credits.

Region 2 repeats the shape at a higher level, and that repetition is the
point. The player arrives in a new region expecting a new story, finds the
same organisation already dug in — a hideout in Mahogany, a broadcast tower
in Goldenrod — and meets two more named admins doing two different jobs.
The organisation is not following the player; it was already there. That
is how the player understands, without anyone having to explain it in a
cutscene, that the Syndicate is bigger than one region's plot.

Region 3 does the same thing on the frontier: a hideout admin who moves
goods and a power-city engineer who keeps the Syndicate's machines running.
By now the player is not learning "there are admins" any more; the player
is learning what kind of organisation this is — one that smuggles, builds,
broadcasts, archives, and researches, with a specialist for each function.
Each admin fight is also a small story payoff: clear the hideout and a
route opens; beat the engineer and a facility goes dark.

Region 4 is where the shape changes, deliberately. The Syndicate here does
not hide. It calls itself a research institute, it has a public face in
Jubilife City, warehouses in Veilstone, and a laboratory working on the
Rift. Its two regional admins are therefore not hideout bosses: one is the
institute's spokesman, the person who tells the public, with a straight
face, that everything is legitimate research; the other runs the warehouse
and sampling operation that feeds the Rift work. Fighting them feels
different from fighting a hideout boss, because the player is fighting
people who believe — or at least perform belief — that they are scientists,
not criminals. That is the most organised the Syndicate ever gets, and it
is the last thing the player sees before the two central admins close the
arc.

The two central/roving admins are the connective tissue that makes the
eight regional admins feel like one organisation instead of eight
unrelated bosses. The coordinator is the person who moves between the
regional posts, carries orders, and checks that the regional admins are
doing what the top of the organisation wants. The player hears his name
long before fighting him — regional admins mention him, grunts defer to
him — and when he finally fights, at the Rift gate, the player understands
the hierarchy: grunts, regional admins, coordinator, decoy leader Jax,
real leader Luigi. The roving Rift hunter is the other half of the same
idea: a field agent who is not tied to a town at all, who the player
glimpses or hears about in Regions 2 and 3 (a sampling site stripped
clean, a Rift trace that stops just ahead of the player), and who only
stands and fights at the Rift gate itself, as the last admin before the
boss arc. Between them, these two explain why the same organisation keeps
showing up in every region: somebody coordinates it, and somebody hunts
for it.

### How admins escalate

Escalation is visible to the player in four ways at once, so it never has
to be explained in dialogue:

- Team size grows: 2 creatures for the first admin, 3 for the next two,
  4 through the middle of the arc, 5 in Region 4, 6 for the two central
  admins. The player feels the organisation taking them more seriously.
- Levels rise with the region: mid-20s in Region 1, mid-40s in Region 2,
  mid-50s in Region 3, mid-60s to mid-70s in Region 4 and at the Rift gate.
  No admin is ever a pushover at their point in the story, and no early
  admin out-levels a later dojo.
- Places get harder to reach: a town tower, then an HQ top floor, then a
  hideout, then a broadcast tower, then a frontier hideout, then a power
  city, then an institute city, then a warehouse district, then the Rift
  gate itself. The player has to earn each meeting.
- Jobs get closer to the centre: archiving stolen data, running a tower,
  smuggling, hijacking a broadcast, moving frontier goods, powering
  machines, speaking for the institute, sampling the Rift, coordinating
  the whole network, hunting the Rift itself. The last two jobs are the
  organisation's real work; the first ones are its cover and its logistics.

After the Rift-gate fights, the admin layer is done. The player has beaten
every named person between the grunts and the boss, and what is left is
Jax the decoy and then Luigi the real leader. That is the correct shape:
admins are the middle of the story, not its ending, and they end before
the boss arc begins, so the boss fights feel like a different scale.

### Why (b) beats (a) and (c)

Option (a), 2 per region across all 5 regions, fails on story ownership.
Region 5 belongs to the Liberation Front in full. Putting two Syndicate
admins there would either make the Syndicate overstay its arc — the player
would still be fighting the old enemy after the story has moved on — or
force the two Region 5 admins to be defectors, remnants, or cameos, which
is not a real admin job and would dilute the Liberation Front's own
introduction. The Syndicate arc ends in Region 4, at the Rift; its admins
should end there too.

Option (c), 5 pairs, fails on organisation shape. Pairs work for Aqua and
Magma because those are two rival teams mirroring each other; a pair is a
statement about rivalry. The Syndicate is one hierarchy, not two rivals.
Forcing ten admins into five pairs would either invent five artificial
twinships (two admins who happen to share a theme for no story reason) or
turn the structure into five mini-factions, which contradicts the whole
point: one leader, one decoy, one chain of command, many posts. Pairs also
waste the regional spread, because a pair can share one town and one job
between two people, and then the player has met ten names but only five
places.

Option (b) keeps every strength of the other two and none of their costs:
it keeps the clean regional spread of (a) for exactly the regions where
the Syndicate is the antagonist, and it adds the two roles a real
organisation needs and a purely regional spread cannot provide — someone
who coordinates across regions, and someone who works in the field
between regions. Two per region is also a pace the player can actually
remember: two names per region, eight across the arc, plus two whose names
the player hears everywhere before meeting them. Ten names total, each
with one place and one job, is a lot to remember; two per region is the
largest unit the player meets at once, and that is what makes ten
rememberable at all.

### What this structure deliberately does NOT do

- It does not make any admin a second boss. No admin fights the player
  twice with a rebuilt team in this proposal: each admin has ONE fixed
  default team below. (If Mars later wants rematches, that is a separate
  decision; it is not smuggled in here by giving anyone two teams.)
- It does not put an admin in Region 5, and it does not make the central
  pair a secret Region 5 pair. The coordinator and the hunter are fought
  in Region 4, at the Rift gate, before the Region 5 story begins.
- It does not reuse the lane placeholder operative names (Rook, Slate,
  Onyx, Kest, Nyx). Those were placeholders in `trainer-teams-all-regions.md`,
  explicitly not canon, and they are not promoted here. Every name below
  is new.
- It does not use Mythar (#331) in any admin team. Mythar is champion /
  true-final material, not a mid-boss creature.

## 3. The ten admins

Team rules applied to every team below: no duplicate species, no two
species from the same evolution line in one team, species IDs and levels
appropriate to the placement point, and no team that copies a locked
Cowboy/Falk/Lin team. Cross-team reuse of a species by different admins is
allowed — admins draw from the same Syndicate pool, the way grunts do —
but no single team repeats a line. All teams are show-first proposals.
Dialogue lines are show-first drafts, written for this document, not
copied from any Pokémon game.

### Admin 1 — VOSS — Region 1, Pale Town Tower — the Archivist

Theme: memory and stolen records. Voss is the Syndicate's archivist: the
person who files what the organisation steals, in the memorial tower the
Syndicate is occupying in Pale Town. The player sees them first as a
quiet figure among the tower's records, not shouting, not posturing —
someone doing paperwork over something sacred, which is what makes the
occupation feel wrong. Voss treats the player's creatures as data to be
catalogued, and says so.

What the player sees: a tower interior where the memorial displays have
been pushed aside for filing cabinets and data terminals. Grunts guard
the stairs; Voss waits at the top, cataloguing, and only looks up when
the player is close. Beating Voss opens the tower properly and gives the
player the first solid piece of evidence that the Syndicate is not just
stealing creatures — it is stealing records, histories, what the
Mainframe remembers.

Dialogue direction: flat, precise, faintly polite, never loud. Voss
does not threaten; Voss files.

- Intro: "You are not in the catalogue yet. Stand still and I will fix
  that."
- Mid-battle (first creature down): "Noted. Your team deviates from the
  expected pattern. Interesting."
- Defeat: "File this under 'unexpected'. The tower is yours. The copies
  are not."
- After: "I keep the originals. You will find that matters, later."

Fixed default team (2 creatures):

- Inklet #026, Aqua/Umbral, Lv24
- Duneclaw #008, Core/Umbral, Lv25

Why this team: both Umbral-flavoured, fitting a tower of memory and
shadows, both early-stage lines (no evolved forms yet), small enough that
a Region 1 player with a first dojo badge can beat them, sharp enough
that the fight is not a grunt fight. This is the smallest admin team in
the arc, on purpose: it is the player's first named mid-boss.

### Admin 2 — FERREN — Region 1, Central City, Syndicate HQ tower top — the Warden

Theme: metal, machinery, and running a building. Ferren is the HQ tower's
warden: the person who actually keeps the Central City tower working —
its lifts, its locks, its creature pens — while the boss is elsewhere.
The player fights floor by floor through grunts to reach them, and Ferren
is the payoff for that climb: not the boss, but the person who made the
takeover function day to day.

What the player sees: a top-floor office that is also a workshop, tools
and parts everywhere, a warden who is annoyed at the interruption more
than afraid of the player. Freeing the city means beating Ferren, and
afterwards the tower visibly changes: doors unlock, the city's people
come back in. Ferren is the admin whose defeat has the most visible
effect on a place, which is why Ferren sits at the end of Region 1's
Syndicate story rather than at its start.

Dialogue direction: practical, impatient, a building manager who happens
to command creatures. Ferren talks about the tower the way a caretaker
talks about a boiler.

- Intro: "Do you know how long it takes to lock down a tower properly?
  And you just walk in."
- Mid-battle: "Fine. We do this the loud way. Everything in this
  building is louder than you think."
- Defeat: "Take the tower. It was never the point. The point is what it
  connects to."
- After: "Tell whoever sent you: the locks were the easy part."

Fixed default team (3 creatures):

- Gearkid #032, Chrome/Core, Lv32
- Finblade #022, Aqua/Chrome, Lv33
- Pebblefist #035, Core/Chrome, Lv34

Why this team: all Chrome-flavoured, the metal of a tower and its
machines, with a rising level shape (32–34) that matches the lane's old
HQ Commander slot level band (Lv34 at Central HQ Top) without copying
that slot's team. Pebblefist's HP number is NOT set by this inclusion
(see the roster-typo note at the top).

### Admin 3 — MARLOW — Region 2, Mahogany Hideout — the Smuggler

Theme: water routes and moving things quietly. Marlow runs the Syndicate's
smuggling through the Mahogany hideout: creatures, data, and parts moved
along water and back roads, under cover of a legitimate-looking depot.
The player meets Marlow after the Region 2 story has already shown the
Syndicate is back; Marlow is the proof that it never really left, it
just changed its shipping routes.

What the player sees: a hideout that looks like a warehouse, crates
labelled for somewhere else, a ledger Marlow is genuinely protective of.
Marlow is charming where Voss was flat and Ferren was impatient — a
smuggler has to be likable to stay in business — and that charm is the
tell: Marlow will offer the player a deal before the fight, and mean it
just enough to be tempting.

Dialogue direction: smooth, transactional, always one offer away from a
threat. Marlow never raises their voice; the prices do that.

- Intro: "Everything in this building is going somewhere. You, I
  think, are going to be a delay."
- Mid-battle: "I could have sold you a way out. I still could. The
  price just went up."
- Defeat: "Take the ledger. It is last month's. The current one left
  on last night's boat."
- After: "You will see my boats again. You just will not see me on
  them."

Fixed default team (3 creatures):

- Finblade #022, Aqua/Chrome, Lv43
- Toxitacle #027, Aqua/Umbral, Lv44
- Quakehound #015, Beast/Earth, Lv45

Why this team: water and earth, the smuggler's routes — a fast metal
water creature, the poison-named water creature (name-based only, per
locked canon), and a heavy earth creature for the warehouse floor.
Levels 43–45 sit in Region 2's established band, clearly above Region 1's
HQ fight, clearly below anything that would feel like a boss.

### Admin 4 — TAMSIN — Region 2, Goldenrod Radio Tower — the Signal Hijacker

Theme: broadcast, signal, and being heard. Tamsin has taken over the
Goldenrod Radio Tower's signal and is using it to broadcast Syndicate
messages, jam warnings, and — more quietly — to listen. Where Marlow
moves things, Tamsin moves information, and the player feels that
difference: the whole city hears Tamsin before the player ever meets her.

What the player sees: a tower full of broadcast equipment, the city's
normal programming replaced by a calm, reasonable voice explaining why
the Syndicate is helping. The fight happens in the broadcast studio, and
afterwards the normal signal comes back — the city literally sounds
different when Tamsin loses. That audible change is the reward, and it
is why a broadcast admin earns a place that a second hideout boss would
not.

Dialogue direction: broadcast voice — warm, clear, rehearsed, with the
rehearsal showing at the edges when she loses. Tamsin talks to the
player the way she talks to an audience.

- Intro: "Good, you are here. The city should hear this part too."
- Mid-battle: "You are interrupting a broadcast. Do you know how rude
  that is, technically?"
- Defeat: "Cut the feed. …Fine. Cut it. They heard enough."
- After: "A signal does not die because you switch it off. It waits."

Fixed default team (4 creatures):

- Mothrix #018, Bug/Silk, Lv45
- Astroleviathan #025, Aqua/Neon, Lv45
- Pixilite #041, Flora, Lv46
- Gearkid #032, Chrome/Core, Lv46

Why this team: signal and light — a silk/moth broadcaster, a neon
creature, a light-flora creature, and the machinery that carries the
signal. Four creatures, levels 45–46, a step up from Marlow's three: the
tower fight is the harder of Region 2's two admin fights, because it
takes back something the whole city uses.

### Admin 5 — CORVIN — Region 3, Lilycove Hideout — the Frontier Fixer

Theme: the frontier, and fixing problems permanently. Corvin is the
Syndicate's frontier fixer in the Lilycove hideout: when a regional
operation goes wrong, Corvin is sent to make it go right, by whatever
means are available. The player meets Corvin after hearing about a
hideout that other grunts are afraid of — not because it is heavily
guarded, but because Corvin runs it, and Corvin does not leave loose
ends.

What the player sees: a hideout that is cleaner and quieter than the
Region 1 and 2 hideouts, because Corvin has already dealt with whatever
was messy. Corvin does not boast and does not bargain; Corvin states
what will happen, and then tries to make it happen. That steadiness is
what makes Corvin feel like a step up from Marlow's charm and Tamsin's
performance: earlier admins performed their jobs, Corvin simply does his.

Dialogue direction: quiet, certain, economical. Corvin uses few words,
and every one of them is a statement, not a threat — which is worse.

- Intro: "You are the loose end. I am here to tie it."
- Mid-battle: "You are harder to tie than expected. Noted."
- Defeat: "Then you are not a loose end. You are a problem for
  someone above me. That is worse for you."
- After: "I will report exactly what happened. I do not embellish."

Fixed default team (4 creatures):

- Manticlaw #012, Beast/Flame, Lv52
- Megalochrome #023, Aqua/Chrome, Lv52
- Strikechamp #030, Core/Strike, Lv53
- Oblivirex #009, Core/Umbral, Lv54

Why this team: heavy, fully evolved lines, no gimmick theme — a fixer
brings the strongest available tools, not a themed set. Levels 52–54
mark the Region 3 jump: the player is now fighting fully evolved
creatures as a matter of course, and the admin teams show it.

### Admin 6 — ILSA — Region 3, Mauville — the Power Engineer

Theme: power, machines, and keeping the lights on for the wrong people.
Ilsa runs the Syndicate's power operation out of Mauville: the generators,
the charging rigs, and the machinery that every other Syndicate post in
the region depends on. Where Corvin fixes problems, Ilsa prevents them by
keeping the machines running — and the player only realises how much
depends on her when beating her darkens a facility the Syndicate was
using.

What the player sees: a power plant floor, humming, with Ilsa in the
middle of it like an engineer on a normal shift. Ilsa is proud of the
work in a way the other admins are not proud of theirs: she built
something that works, and she resents the player for breaking it. That
pride makes her the most sympathetic admin so far, and the most
dangerous to argue with, because she genuinely believes the machines
matter more than who they serve.

Dialogue direction: engineer's pride, technical, personal about the
machines. Ilsa talks to her creatures the way she talks to her rigs.

- Intro: "Do not touch anything. Half of this floor is holding the
  other half up."
- Mid-battle: "You are overloading the floor. Stop. You are going to
  break something that works."
- Defeat: "Fine. Take the floor. But you cannot unbuild what I built.
  Someone will switch it back on."
- After: "The machines do not care who runs them. Remember that when
  you are the one running them."

Fixed default team (4 creatures):

- Floatcalf #024, Aqua/Neon, Lv55
- Terrapod #037, Core/Chrome, Lv55
- Gorokappa #034, Chrome/Core, Lv56
- Kickmaster #031, Core/Strike, Lv57

Why this team: industrial weight — neon power, chrome machinery, and
strike force, levels 55–57, the hardest Region 3 admin fight. Ilsa's
team is deliberately all mid-to-late lines with no single theme element
dominating, because a power engineer uses whatever the plant needs.

### Admin 7 — ALDOUS — Region 4, Jubilife City — the Institute's Public Face

Theme: legitimacy, media, and the respectable front. Aldous is the
Syndicate institute's spokesman in Jubilife City, the media city: the
person who stands in front of cameras and explains, calmly and
plausibly, that the institute is doing research, that the Rift work is
safe, that the creatures in its care are volunteers in a manner of
speaking. The player does not fight Aldous in a hideout. The player
fights Aldous after exposing enough of the institute's work that the
respectable front can no longer hold, and Aldous drops the spokesman
voice for something colder.

What the player sees: first, Aldous on screens and in public — a press
event, a ribbon-cutting, a reasonable man with reasonable answers. Then,
in private, the same man without the audience, fighting to protect the
institute's reputation the way earlier admins fought to protect a
building or a ledger. The contrast is the point: Region 4's Syndicate
does not look like a gang, and Aldous is why.

Dialogue direction: two registers, and the player hears both. Public:
warm, reasonable, full of the word "research". Private: clipped,
contemptuous, done performing.

- Intro (public register, then the drop): "We welcome scrutiny. We
  always have. …No cameras now. Good. Then we can be honest."
- Mid-battle: "You have no idea what scrutiny costs. I do. I pay it
  every day."
- Defeat: "Print whatever you like. The institute will still be here
  tomorrow. That is what an institute is."
- After: "You have won a room. The building is still standing."

Fixed default team (5 creatures):

- Cocoonode #017, Bug/Silk, Lv62
- Quakehound #015, Beast/Earth, Lv62
- Cragarm #036, Core/Chrome, Lv63
- Pyromonk #045, Flame/Mythic, Lv64
- Krakenox #028, Aqua/Umbral, Lv63

Why this team: five creatures, levels 62–64, the first five-creature
admin team — Region 4's public face is not underpowered, because the
institute is not a hideout. The mix (silk, earth, chrome, mythic flame,
umbral water) reads as "specimens", which is exactly how Aldous would
describe his own team, and exactly what should unsettle the player.

### Admin 8 — MIREILLE — Region 4, Veilstone City warehouses / Rift sampling — the Sampler

Theme: the Rift itself, and what comes out of it. Mireille runs the
Veilstone warehouse operation and the Rift sampling teams: the people
who go to the cracks in the ground, take what leaks through, catalogue
it, and ship it to the institute. She is the admin closest to the Rift
work, and the first admin whose team looks wrong in a way the player can
feel — creatures chosen not for battle balance but because they survived
contact with something from the other side of a crack.

What the player sees: a warehouse full of sealed crates, Rift-trace
readings on every wall, and a sampling log Mireille is genuinely
excited about. She is not secretive like Voss or proud like Ilsa; she
is curious, and her curiosity is the danger. Beating her does not close
the Rift — it only stops one sampling operation — and Mireille says so,
cheerfully, which is worse than a threat.

Dialogue direction: bright, curious, scientific in the way a child with
a magnifying glass is scientific. Mireille loves her work, and her work
is the Rift.

- Intro: "Oh, good, a fresh sample. I mean — a visitor. A visitor
  who fights. Even better."
- Mid-battle: "Fascinating. Your team holds together under pressure.
  Mine was not built to. Mine was built to survive."
- Defeat: "Take the warehouse. The cracks are still there. They do
  not close because you won a fight."
- After: "Come back when you have seen the Rift properly. Then you
  will understand why I do this."

Fixed default team (5 creatures):

- Megalochrome #023, Aqua/Chrome, Lv66
- Astroleviathan #025, Aqua/Neon, Lv66
- Terrapod #037, Core/Chrome, Lv67
- Yogiferno #046, Flame/Mythic, Lv68
- Oblivirex #009, Core/Umbral, Lv68

Why this team: five heavy, fully evolved creatures, levels 66–68, the
strongest regional admin team — the Rift sampler brings the heaviest
specimens, including Yogiferno, whose scale (bigger than humans, large
yeti roar, NOT deity-tier, per locked canon) fits a warehouse full of
sealed crates. This is the last regional admin, and the team shows it.

### Admin 9 — CASSIAN — Central/roving, coordinator — the Coordinator

Theme: the network itself. Cassian is the Syndicate's coordinator: the
person who moves between the regional posts, carries orders from the top,
checks that regional admins are doing what they were told, and reports
back. The player hears Cassian's name from Region 1 onward — Voss files
a report "for Cassian", Ferren complains about "Cassian's schedule",
Marlow prices a delay "in Cassian's terms" — long before Cassian ever
appears in person. When he does, at the Rift gate in Region 4, the
player finally sees the shape of the whole organisation: not a list of
posts, but a network, with a person running it.

What the player sees: not a hideout or a tower, but a gate — the Rift
gate, the last checkpoint before the boss arc — held by a man with a
ledger, a schedule, and no interest in drama. Cassian does not perform
his job the way earlier admins performed theirs. He administers it.
Beating him does not feel like beating a boss; it feels like cutting a
wire, and the organisation visibly staggers afterwards, because the
person who kept it coordinated is gone.

Dialogue direction: administrative, tired, precise. Cassian has run
this network for years and is not impressed by the player, because the
player is one more item on a schedule — until the player beats him, at
which point the schedule breaks, and Cassian is, for the first time,
personally interested.

- Intro: "You are behind schedule. Everyone in this network is behind
  schedule, lately. You most of all."
- Mid-battle: "This was not on the schedule. I will have to revise
  the schedule."
- Defeat: "…The network will hold without me. It held before me. But
  it will not hold as neatly. That is something, I suppose."
- After: "Above me there are two people. One of them is a joke you
  have already met. The other is not a joke. Ask yourself which one
  you have actually been fighting."

Fixed default team (6 creatures):

- Mothrix #018, Bug/Silk, Lv70
- Cragarm #036, Core/Chrome, Lv71
- Astroleviathan #025, Aqua/Neon, Lv70
- Strikechamp #030, Core/Strike, Lv71
- Quakehound #015, Beast/Earth, Lv72
- Krakenox #028, Aqua/Umbral, Lv72

Why this team: six creatures, levels 70–72, the first full team in the
admin arc — a coordinator commands a full roster, because he can call
on any post's resources. The mix deliberately spans the regions the
player has crossed (silk, chrome, neon, strike, earth, umbral water),
so the team reads as "the whole network, in one fight".

### Admin 10 — SOREN — Central/roving, Rift hunter — the Hunter

Theme: the Rift, pursued on foot. Soren is the Syndicate's roving Rift
hunter: not tied to a town, not running a building, but tracking Rift
traces across regions, sampling cracks, and retrieving whatever comes
through them. The player glimpses Soren's work in Regions 2 and 3 — a
sampling site stripped clean just ahead of the player, a Rift trace
that stops where Soren stopped — and only fights him at the Rift gate,
alongside Cassian's gate, as the last admin in the arc. Soren is the
field half of the central pair: where Cassian coordinates the network,
Soren does the work the network exists for.

What the player sees: a hunter's camp at the Rift gate, minimal, packed
to move at a moment's notice, and a person who has spent so long
tracking the Rift that he talks about it the way other people talk
about weather. Soren is the only admin who is not defending a place:
he is defending a pursuit. Beating him ends the admin layer, because
there is nobody left between the player and the boss arc except the
decoy and the real leader — and Soren says so, plainly, which is the
last piece of the hierarchy falling into place.

Dialogue direction: spare, outdoors, certain. Soren does not explain
himself, because he does not think he needs to; the Rift explains him.

- Intro: "You tracked me here. Good. Most people track the Rift and
  lose it. You tracked me and found it."
- Mid-battle: "The Rift does not fight fair. Neither do I. That is
  the only honest thing about this work."
- Defeat: "Take the gate. Behind it there is no more network. There
  is a joke, and then there is the man who told it."
- After: "If you go through the Rift, do not expect it to make sense.
  It never has. Not for me either."

Fixed default team (6 creatures):

- Manticlaw #012, Beast/Flame, Lv74
- Megalochrome #023, Aqua/Chrome, Lv74
- Terrapod #037, Core/Chrome, Lv75
- Krakenox #028, Aqua/Umbral, Lv75
- Yogiferno #046, Flame/Mythic, Lv76
- Oblivirex #009, Core/Umbral, Lv76

Why this team: six creatures, levels 74–76, the strongest admin team in
the arc — the last admin before the boss arc must be the hardest
mid-boss the player has faced, without reaching boss scale. Fully
evolved lines throughout, Rift-adjacent weight (mythic flame, umbral
core, chrome machinery, umbral water), and no line repeated within the
team. Soren's team is the ceiling of the admin layer; anything stronger
belongs to Jax and Luigi, not to an admin.

## 4. Summary table (for reference only — the prose above is the fill)

| # | Admin | Placement | Job/theme | Team size | Level band |
|---|-------|-----------|-----------|-----------|------------|
| 1 | Voss | Region 1, Pale Town Tower | Archivist, Umbral records | 2 | 24–25 |
| 2 | Ferren | Region 1, Central City HQ top | Warden, Chrome machinery | 3 | 32–34 |
| 3 | Marlow | Region 2, Mahogany Hideout | Smuggler, water/earth routes | 3 | 43–45 |
| 4 | Tamsin | Region 2, Goldenrod Radio Tower | Signal hijacker, neon/silk | 4 | 45–46 |
| 5 | Corvin | Region 3, Lilycove Hideout | Frontier fixer, heavy generalist | 4 | 52–54 |
| 6 | Ilsa | Region 3, Mauville | Power engineer, industrial | 4 | 55–57 |
| 7 | Aldous | Region 4, Jubilife City | Institute public face, specimens | 5 | 62–64 |
| 8 | Mireille | Region 4, Veilstone warehouses | Rift sampler, heavy specimens | 5 | 66–68 |
| 9 | Cassian | Central/roving, Rift gate | Coordinator, whole network | 6 | 70–72 |
| 10 | Soren | Central/roving, Rift gate | Rift hunter, Rift pursuit | 6 | 74–76 |

Counts: admins 10/10 = 100%. Teams: 42 creature slots total
(2+3+3+4+4+4+5+5+6+6). Within-team duplicate species 0, within-team
repeated evolution lines 0 (verified line by line against the roster
evolution chains). No admin team uses Mythar #331, the Falk Aero line,
or the Lin Flora/Chrome line. No admin team copies a locked
Cowboy/Falk/Lin team.

## 5. Open item — NOT decided by this work

Champion-after-Elite conflict (Hex vs Mythar vs Grand Champion Mythar)
is UNRESOLVED and is not decided by this work. Nothing in this document
names a Champion after any region's Elite Four, and no admin team or
dialogue line above assumes an answer to it. That decision stays owed
to Mars, separately from the admin structure.

## 6. Sources and checks

- Decomp check: `pokeheartgold/src/trainer_data.c` — four executive
  classes (Ariana, Archer, Proton, Petrel); `pokefirered-leafgreen/src/data/trainers.h`
  and `src/data/text/trainer_class_names.h` — Rocket/Aqua/Magma trainer classes.
- Staged docs: `trainer-teams-all-regions.md` (regional locations, HQ
  Commander Lv34 slot at Central HQ Top, lane placeholder operative names
  NOT promoted here); `mochiichao-five-region-canon.md` (Region 1 Pale Town
  Tower / Central City HQ / Market City hideout, Region 4 institute and
  Rift, Region 5 Liberation Front); `JAX-FIGHT-TEAMS-PROPOSAL-2026-10-26.md`
  (Jax mainstays and level bands, for hierarchy placement below the boss).
- Name check: all ten admin names (Voss, Ferren, Marlow, Tamsin, Corvin,
  Ilsa, Aldous, Mireille, Cassian, Soren) were checked against the roster
  species names and the locked character names (Luigi Castagnoli, Jax,
  Hex, Mythar, Lin, Falk, Tetsu, Kenji, PHANTOM, Shizuku, Homura, Umi,
  Gin, Hono, Yoru, Faye) and against Pokémon character names in the
  comparison set (Archie, Maxie, Cyrus, Ghetsis, Lysandre, and the Rocket
  executives). None matches. Dialogue lines are original drafts for this
  document, not Pokémon dialogue verbatim.
