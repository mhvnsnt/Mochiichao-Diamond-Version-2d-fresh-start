# Human System Wiring Batch 2 — drift reconciliation, 2026-10-26 ~15:45 CDT

STAGED NOTE ONLY. No staged file was edited in place. Originals untouched:
humanSystem.ts, humanSystemBatch2.ts, humanSheets.ts, dojo-elite-batch2.json,
validate-human-system.mjs, validate-human-system-batch2.mjs.

## Validators re-run this turn (exact)
- validate-human-system.mjs: 16/16 PASS, 0 FAIL, "ALL CHECKS PASS"
- validate-human-system-batch2.mjs: 50/50 PASS, 0 FAIL, "ALL BATCH2 CHECKS PASS"
- Total: 66/66 PASS, 0 FAIL.
- TypeScript strict (tsc --noEmit --strict, staged modules): PASS, exit 0.
- Repo lint script is `tsc --noEmit` (package.json); a full-repo lint/build
  was NOT run from the dirty work clone (branch feature/unified-data-sprites-2.5d,
  modified App/BattleView/gameStore etc.) and is NOT claimed. The merger's gate
  must run the full build + full lint, or CI must pass, before any merge.
- Runtime smoke (transpiled copies in /tmp, originals untouched): 14/14 PASS —
  fixed dojo_5 team, fixed persisted / randomized ephemeral, dojo_8 awaiting,
  parents independent + fallback, save defaults, proportions Chibi/Full,
  Hex world-down-step cell 5, Hex opponent front null (not invented),
  Hex player back chibi cell 12, trainer-card 8 badges, 8 dojos, 4 elite.
- GPU: code/validator work is CPU-only. GPU genuinely cannot help TypeScript
  logic, validator counting, or JSON reconciliation. Stated plainly per task.

## Roster source checked
Local global_roster.json (names also confirmed on main via raw grep):
- 003 AquariiOS; 005 Chromejaww; 016 Squirmite; 038 Sproutle
  stats 55/68/64/45/55/31, evolves to 039 at level 18;
  039 Shellguard, evolves to 040 at level 32; 040 Dreadtoise.
- Old names checked: zero occurrences of Aquari-OS / Chromedile / Razorgater
  as a Bug Catcher creature in the staged wiring files (grep, this turn).

## Fixed-team inventory checked: 31/31 members
- Dojo fixed: dojo_1 1 + dojo_2 3 + dojo_3 3 + dojo_4 3 + dojo_5 3
  + dojo_6 3 + dojo_7 3 = 19; Elite fixed: 4 x 3 = 12; total 31.
- dojo_8 team null, 10 syndicate admins null, hacker leader null,
  Iwao team null, named healer team null — all AWAITING_MARS, unchanged.

## Reconciliation result: 0 stale IDs fixed, 0 files changed
- 003 appears in dojo_6 and elite_1 — matches roster 003 AquariiOS (Water
  theme fits). NOT stale.
- 005 appears in dojo_3 — matches roster 005 Chromejaww (Chrome theme fits).
  NOT stale.
- 038 Sproutle, 039 Shellguard, 016 Squirmite appear NOWHERE as numeric
  team members in staged wiring, so there is no stale numeric occurrence
  to fix. Sproutle stats (55/68/64/45/55/31) appear nowhere in the wiring
  files either — stats live in species data, not human wiring — so
  0 stat fixes apply in this slice.
- dojo_1 team entry is the NAME "Dreadtoise", level 14. That is the
  correct current roster species for 040 Dreadtoise, not a stale ID.
  The staged TS explicitly allows "roster id or in-code name" for the
  creature field, so the name form is valid as staged and was NOT
  rewritten to "040" here — normalising it is a follow-up option, not
  a drift fix, and it is not decided in this note.
- OBSERVATION (not a fix, not decided): roster evolution is
  Shellguard -> Dreadtoise at level 32, so a level-14 Dreadtoise in the
  carried in-code dojo_1 team sits below that evolution level. Carried
  over unchanged; Mars/coordinator to confirm whether that in-code
  team is intentional.
- CARRIED DISCREPANCY (not decided): batch2 JSON labels Iwao theme
  "Rock", while the step-8 Mars-updates note (2026-10-26 ~14:15 CDT)
  records Iwao as Earth + Chrome, placement open. Batch2 was NOT
  edited to pick one; see Mars-decisions list in the handoff report.

## Version-lock check
- docs/locked-versions.json and docs/locked-versions.md: both 404 on
  main (docs/ listing has no locked-versions file; locked-default-title-menu.md
  is a different document). Registry gap reported, not assumed.
- No Razorgater asset, take, or superseded version is referenced by any
  file in this batch, so no superseded asset was used.
- Per the 2026-10-26 ~15:43 CDT save rule, this note is a NEW dated
  file; no Mars-seen version was overwritten.

## PR mapping (to avoid clobbering)
- Staged humanSheets.ts is uploaded as src/lib/humanSheetsBatch2.ts,
  because src/lib/humanSheets.ts ALREADY EXISTS on main
  (sha 4c96796d7cb7, 17,314 bytes — the live game human loader).
  Overwriting it would clobber live game code and is NOT done.
- Other three paths are 404 on main at check time:
  src/lib/humanSystem.ts, src/lib/humanSystemBatch2.ts,
  src/lib/generated/human-system-batch2.json.
- The PR adds modules only; it does NOT import them into App/BattleView
  or any live view. Live wiring stays 0% until a separate wiring pass
  imports them, the PR merges, the site publishes, and the result is
  verified in the live game.
