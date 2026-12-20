# Teams + Mythar pick — LOCKED 2026-10-26 ~16:56 CDT

Status: STAGED ONLY. New dated lock file. No main-repo file edited, nothing
committed, no Mars-seen file overwritten. Mars delegated teams ("Mars does
not care about teams, Muse chooses them") and the Mythar pick specifically;
nothing here was asked of Mars. Do NOT re-ask.

## Dojo 8 team — LOCKED (Mars confirmed)

- Leader: Luigi Castagnoli (Dojo 8, Silicon Town return, as Mysterious
  Figure until reveal — reveal canon unchanged by this file).
- Team, in order: 046 Lv45, 003 Lv46, 002 Lv46, 028 Lv47.
  (Roster names for reading only: 046 Yogiferno, 003 AquariiOS,
  002 Tiidebiite, 028 Krakenox. IDs are the lock; names are the roster
  reading of those IDs.)
- Badge: Final Fragment. Reward: 4000.
- This matches the lane Final Fragment team in DOJO8-TEAM-PICK-2026-10-26.md
  (same IDs, levels, badge, reward). The island single (Oblivirex #009
  Lv48, Island Key, 5000) stays a staged rematch/showcase variant only,
  not the Dojo 8 gate team, per that file.

## Hex team — LOCKED (Mars confirmed)

- Champion, first (Region 1, after Elite Four seats Umi, Gin, Hono, Yoru
  in order, no skipping).
- Team, in order: 006 Lv55, 009 Lv55, 003 Lv56, 012 Lv56, 021 Lv57,
  046 Lv57.
- Reward: 10000.
- Then Mythar (below). Losing to Hex returns the player to before Hex;
  Mythar stays locked (champion-sequence spec, staged default, unchanged).

## Mythar pick — Muse-picked within canon (delegated, NOT asked)

- Fight: single creature #331 Mythar, fought immediately after Hex is
  beaten. No party of six; the battler IS Mythar #331 itself (creature form
  is the battler, human form is the speaking form, per the champion-sequence
  spec). Mythar's locked line "I am Mythar. The end of all challengers."
  is unchanged and is not re-quoted as a new line here.
- Level: 65.
- Moves (4, all verified in the existing game move list
  fresh-start/src/lib/moves.ts, MOVES_DB, 36 moves total — no move invented):
  1. Mind Blast — PSYCHIC, Special, bp 90, acc 100, pp 10, may lower Sp.Def.
  2. Dragon Claw — DRAGON, Physical, bp 80, acc 100, pp 15.
  3. Shadow Pulse — GHOST, Special, bp 80, acc 100, pp 15, may flinch.
  4. Solar Blast — GRASS, Special, bp 120, acc 100, pp 10, charge turn,
     then fires a beam.
  Note, stated plainly: MOVES_DB contains no MYTHIC-type move, so no
  Mythic-typed move is claimed for Mythar here. The four moves above are
  the closest verified in-list coverage for a celestial/origin creature:
  mind (PSYCHIC), origin-beast claw (DRAGON), void (GHOST), and charged
  celestial light (GRASS Solar Blast). If a native Mythic move is authored
  later, it replaces one slot by a new dated file; this pick does not
  invent one.
- Reward: 15000.
- Roster basis (verified from global_roster.json): #331 Mythar, element
  Mythic, base stats 100 / 100 / 100 / 100 / 100 / 100 (total 600). That
  100-all stat line is why a single creature at Lv65 is a final fight
  rather than a pushover.

## Reasoning for the Mythar pick (required, in full)

1. Above Hex: Hex tops at Lv57. Mythar at Lv65 is +8 over Hex's top
   creature, a clear step up for a final fight, not a sideways move.
2. Below / near the R5 Grand Champion, with real headroom: the staged R5
   Grand Champion team is Lv100 (six creatures, reward 20000). Lv65 is 35
   levels below that, so the R1 final does not eat the R5 final's scale.
   A Lv80+ R1 Mythar would have left only 20 levels of headroom and would
   have blurred the two finals; a Lv58-60 Mythar would have been only
   +1 to +3 over Hex and would have relied entirely on its 100-all stats
   to feel final.
3. Single-creature handicap: Hex fields six creatures at Lv55-57. One
   creature, however strong its stats, can be worn down, statused, and
   outlasted by a full party. Lv65 compensates for that 1-vs-6 shape
   without needing an invented move or an inflated level.
4. Reward ladder: Dojo 8 4000, Elite seats 5000-6500, Hex 10000, Mythar
   15000, R5 Grand Champion 20000. Each step rises, none ties the next
   tier, and Mythar's 15000 sits exactly between Hex and the R5 final.
5. Canon compliance: Mythar #331 is not placed in any admin, dojo, or
   elite team (Mythar ownership rule: only Hoshino + Grand Champion Mythar
   may own it as a party creature, and this fight is the creature itself,
   not a party slot). No other locked team is copied or displaced.

## Rules kept as staged (Mars confirmed / staged default)

- Losing to Mythar re-runs Hex = NO. Losing to Mythar returns the player
  to before Mythar only; Hex does not need to be re-beaten.
- Player-creature-faint swap trigger stays DISABLED. Mythar's staged
  mid-battle triggers remain the HP-threshold set (75% / 50% / 25%) and the
  defeat return to human form, per the champion-sequence spec; no new
  trigger is enabled by this file.
- R1 Mythar vs R5 Grand Champion kept as staged separate fights. This
  file does not decide whether they are the same entity returning or a
  distinct final ascent; it only keeps them separate, as staged.

## Counts

- Dojo 8 team locked: 4/4 creatures, 1/1 badge, 1/1 reward.
- Hex team locked: 6/6 creatures, 1/1 reward.
- Mythar pick locked: 1/1 level, 4/4 moves (all verified in-list),
  1/1 reward, 1/1 fight shape (single #331).
- Teams in this file: 3/3 locked (Dojo 8, Hex, Mythar).
