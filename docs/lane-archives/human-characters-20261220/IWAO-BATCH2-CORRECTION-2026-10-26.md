# Iwao Batch 2 correction — "Rock" to Earth + Chrome — 2026-10-26

Status: STAGED ONLY, NEW dated staged correction file. No main-repo file
was edited, no Batch 2 source file was edited in place, and nothing was
committed. A wiring worker applies the exact changes below to new dated
copies / the PR branch.
Lock: Mars 2026-10-26 ~16:56 CDT — Iwao theme = Earth + Chrome, NOT Rock.
Mars said rock only because he did not know our type names. Region-dependent:
more Earth in the first region met, more Chrome later.

## Source file 1: wiring-2026-10-26/dojo-elite-batch2.json

Exact current text (single line JSON, unplaced_leader object):

- Current: "unplaced_leader":{"name":"Iwao","note":"Region 1 has no pure
  Rock dojo","placement":"AWAITING_MARS","theme":"Rock"}
- Corrected: "unplaced_leader":{"name":"Iwao","note":"Region 1 has no pure
  Earth dojo; dual placement locked separately (Region 2 Dojo 3 Chrome
  Goldenrod first fight, Region 3 Dojo 1 Core Rustboro return fight)",
  "placement":"Region 2 Dojo 3 Chrome Goldenrod (first) / Region 3 Dojo 1
  Core Rustboro (return)","theme":"Earth + Chrome"}
- What changes: theme "Rock" -> "Earth + Chrome"; note's "Rock" wording ->
  Earth wording with the dual placement; placement "AWAITING_MARS" ->
  the dual placement (which was locked in
  show-sheet-iwao-revision-owed-2026-10-26.md / show-sheet-iwao-carryover
  material, not by this correction file inventing a placement).
- What does NOT change: the name "Iwao", and every other dojo/elite row in
  the file (Lin Core, Falk Aero, Tetsu Chrome, Kenji Strike, PHANTOM Umbral,
  Shizuku Water, Homura Flame, Luigi Mythic, Elite Umi/Gin/Hono/Yoru).

## Source file 2: wiring-2026-10-26/humanSystemBatch2.ts

Exact current text, lines 130-132:

- Current line 130 (comment): "// Unplaced locked leader: Region 1 has no
  pure Rock dojo, so placement stays open."
- Current line 132: 'id: "unplaced_rock", name: "Iwao", theme: "Rock",
  town: null, badge: null, reward: null, fixedTeam: null,
  teamStatus: "AWAITING_MARS",'
- Corrected line 130: "// Iwao: theme Earth + Chrome (not Rock). Dual
  placement locked: Region 2 Dojo 3 Chrome Goldenrod first fight, Region 3
  Dojo 1 Core Rustboro return fight."
- Corrected line 132: 'id: "iwao_dual", name: "Iwao", theme: "Earth +
  Chrome", town: null, badge: null, reward: null, fixedTeam: null,
  teamStatus: "DUAL_PLACEMENT_LOCKED",'
- Note on the id change: "unplaced_rock" embeds the superseded "Rock"
  label, so the id itself must change, not just the theme field; otherwise
  a grep for the old label would still hit the id. The new id
  "iwao_dual" carries no type label. If a wiring worker must keep the old
  id for compatibility, it must record that exception explicitly; the
  default in this correction is to change it.

## Region-dependent reading (as locked, with the flag from the lock sheet)

- Overall theme: Earth + Chrome.
- 16:56 phrasing: more Earth in the first region met, more Chrome later.
- Dual-placement framing used in the Ink revision (ink-dialogue-locked-
  2026-10-26.json, knot iwao_revised): Chrome-framed first fight in
  Goldenrod, Core-framed return fight in Rustboro. Core is the
  stone/earth-flavoured half of the return fight in that framing.
- Flag carried from HUMAN-LANE-LOCKS-2026-10-26-1656.md: the
  Earth-first/Chrome-later phrasing and the Chrome-first/Core-return
  placement read in opposite orders if taken literally. Both are Mars's
  words. This correction records the theme as Earth + Chrome and the
  placement as the dual placement, and does not silently resolve the
  ordering tension. A wiring worker that needs a single per-fight theme
  label must surface this flag, not pick one silently.

## Verification for the wiring worker

- After applying, grep the new copies for theme "Rock" attached to Iwao
  and for "unplaced_rock": both must return 0 hits for Iwao.
- "Rock" may still appear elsewhere in unrelated contexts (for example
  the word "rock" inside Iwao's own stone dialogue, "A rock does not
  hurry"); that spoken stone voice is kept and is not a theme label.
- Dojo 1 in dojo-elite-batch2.json keeps its Lv14 Dreadtoise row; that
  row is a documented explicit special case per the 16:56 verdicts, not
  something this correction changes.
