# Sprite Art show-and-tell run — 2026-10-26 ~21:06–21:20 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-2105.md (recorded main f62d8f0c, PR #244 merged, #245 draft open, open PRs 21).

Checks this run: authenticated GitHub API (gh-check.py: main + open PRs), MEMORY.md diffs (21:13–21:15), lane-log mtimes, CHECKPOINT-COORDINATOR.md (03:37, unchanged), CHECKPOINT-V2-VERIFICATION.md (03:32, unchanged), bake counts (not re-counted; no bake dir changed), direct subagents (none), dorowani-hurtfix dir, aimfix-rename dir, opponent code-true dir, _sweep-tools code_true results.

## NEW since 21:05 — Sprite Art lane

### 1. PR #247 MERGED -> NEW MAIN HEAD 5257a34c — MYTHAR V6 SHIPPED, LANE CORE 15/15 = 100%
- Verified via gh-check.py this run: MAIN 5257a34c9e8ae6396131c4ffdd62c3f690ca0078 = "Merge pull request #247 from mhvnsnt/feature/mythar-leg-v6-20261026".
- Per MEMORY (21:15, recorded by the shipping worker): exactly 1 file modified (src/assets/title/mythar-walk-cutout.png <- v6, same-path replacement), 0 deletions, no other creature/code/audio touched; post-merge blob 1266a9d59 = v6 exact, parent-verified on current main (mythar 434x350, md5 d475d54ca4b6c9bf6c36980fc45874a1). Gates in a fresh depth-1 clean clone: build PASS 3m43s; lint 3 errors all pre-existing GardenView.tsx, 0 in changed files; validate 4 Dorowani/Gabu sheet-PNG errors proven pre-existing via stash comparison (same as PR #232 precedent).
- NOT live until Pages rebuild (gh-pages still 5f8034b per gh-check; Pages build from main 615c59aa, PR #230).
- LANE CORE 15/15 = 100% per Mars's 'call it done' framing (cutouts 10/10, shadows 2/2, blink 1/1, cries 100 files confirmed, gate merged + activated). Remaining items are EXTRAS only (see Next-plan draft below) — this run does NOT claim the whole game/lane extras at 100%.

### 2. AIMFIX RENAME DONE + VERIFIED (21:11–21:13 CDT, staging only, 0 deletions)
- Report: sprite-art/animation/expanded-scope/articulation-vfx-origin-fix-20261026/AIMFIX-RENAME-20261026/AIMFIX-RENAME-REPORT-20261026.md.
- Mars order ~21:05 CDT (confirmed 51/51 aimfix sets, "all of those look better"): old flat-right 1,225 media -> `-obsolete` (1,174 PNG + 51 GIF); new aimfix 1,231 media -> `-use-these` (1,180 PNG + 51 GIF). Counts before = after per tree (OLD 1,227, NEW 1,235 incl. manifests/scripts).
- Verification: media bytes + MD5 multiset identical before/after (manifests grew by design with new index keys only); all 2,456 images open (2,354 PNG + 102 GIF); all manifest refs resolve (OLD 1,225, NEW 1,231); 0 unreferenced; 0 deleted, 0 overwritten, no cross-suffix contamination. Manifests + reports + build scripts kept unrenamed by design; dir names unchanged.
- Aimfix PR spawned next per MEMORY (use-these files only, obsolete files NOT shipped) — NOT open yet in this run's gh-check (open PRs 20, no aimfix PR listed). Do NOT spawn a duplicate; the spawned worker owns it.

### 3. DOROWANI OLD HURT FRAME DELETION — DONE + RECORDED (21:13 CDT)
- Record: sprite-art/animation/expanded-scope/dorowani-hurtfix-20261026/DELETION-RECORD-20261026.md + DOROWANI-HURTFIX-CLEANUP-20261026.md (21:13).
- This closes the 21:05 run's open item ("ordered deletion NOT verified"). Exactly 1 file deleted: sprite-art/animation/expanded-scope/dorowani-non-tpose-20261026/C_tpose_reaction_recover/C_tpose_reaction_recover-frame01-N_hurt.png (4,567 bytes, md5 89c5ed8d8cb3043b975aa32448c40819, sha-256 1a62de8e...). It was byte-identical to the hurt source file before deletion.
- Explicitly NOT deleted, re-hash verified: animation/hurt/dorowani/dorowani_hurt_cell_00.png (archive copy, same md5), dorowani atlases cell_10 / cell_06, mochiodex purged-main cell_00. No other file in the non-T-pose dir touched: C dir now holds frame00/02/03 (3 files); A/B/D dirs, show sheet, GIFs, manifest, audit doc byte-untouched.
- Replacements standing: dorowani_hurt_fixed_lightblue-20261026.png (486 tan px -> light blue) and dorowani_hurt_likeness-20261026.png (0 new colours), plus C_clean_fixed / C_clean_likeness (4 frames each + GIFs). Mars verdict on cleaned sets + hurt-variant pick still owed.

### 4. OPEN PR COUNT 21 -> 20
- #244 closed (21:05 run), #245 still open DRAFT (human battle backs confirmed 24/24, head feature/human-battle-backs-20261026, DO NOT MERGE), #247 opened + merged between runs (not in the 21:05 open list). Net: 20 open. #240 (Black 2 stage2) still open, fix-then-merge still owed.

### 5. OPPONENT CODE-TRUE — FILES GREW, CLOSE-OUT STILL OWED (VFX-lane owned, counted not duplicated)
- Opponent code-true dir: 880 files (21:05 run) -> 1,056 files this run (+176), new subdir articulation-v2-rework-v3_batch-c (21:10), batch-b cells rewritten with `-codetrue20261026` names after 21:05.
- _sweep-tools/code_true_results.json updated 21:14 (192 entries) — sweep verification data, not a closing manifest/report.
- Closing manifest/report still 19:45/19:46, so close-out still owed. Progress happened this run, so no spawn under the 2+-run rule (and it belongs to the VFX lane).

### 6. CROSS-LANE (from MEMORY, not sprite art): TRUE ELEMENTS LOCKED AT 19
- Mars answered 'A' ~21:13 CDT: Deep stays a SEPARATE mystical legendary (way-underground primordial Groudon-like depth force; NOT Ground, NOT Psychic itself, NOT renamed); Clairvoyant stays Psychic; count 19 STANDS, no fold. Update doc: work/true-elements-decisions-20261026-update3.md. Still owed: Deep + new-element matchup values, then True chart wiring (list locked; matchups owed). Reported here only because MEMORY is a listed source; True Elements work itself is not this lane's.

## UNCHANGED / STILL OWED
- Lane logs: root sprite-art-lane-log.md 19:48; sprite-art/sprite-art-lane-log.md 20:56 — unchanged this run. CHECKPOINT-COORDINATOR.md 03:37, CHECKPOINT-V2-VERIFICATION.md 03:32 — unchanged.
- Bake renders: not re-counted (no bake dir mtime change found); last known Dorowani 27, Gabu 24, v2-proof 67.
- Aimfix PR: spawned, not yet open — watch next run, do not duplicate.
- Mars verdicts owed: Dorowani cleaned sets + hurt-variant pick; opponent VFX ship pick; #245 draft stays DO NOT MERGE.
- #240 fix-then-merge; deploy + live playtest (LAST, not started).
- No worker spawned by this run. No direct subagent children. Nothing met the 2+-run-no-progress spawn rule in spawnable form.

## NEXT-PLAN DRAFT (triggered: lane core 15/15 = 100% — DRAFT only, nothing decided)
Next producer steps beyond lane core, in order: (1) aimfix PR open -> merge gate -> main; (2) opponent VFX close-out + ship pick; (3) #245 human-backs draft decision (merge vs hold); (4) #240 fix-then-merge; (5) True Elements matchup values + True chart wiring; (6) game wiring (BattleView True chart swap, Dex/cry wiring); (7) playtest + balance; (8) QA lock; (9) Regions 2-5; (10) deploy + live playtest LAST. Extras carried, not dropped: editor blink match-or-leave, phone live check, Pages rebuild after #247.

## ADDENDUM — checked again before closing (~21:2x CDT)
- Main moved again during this run: now 5939230a89719ae58b98366110d424f71a45f0fc = "Phase A: Cave -> Neon link (#248)" (World builder lane, NOT sprite art): 1 file (FullWorldMaps.ts), +8/-1, 0 deletions; Cave (11,27) STAIRS_DOWN -> neon_city (18,35), Neon (18,37) -> cave_of_echoes (11,27). Open PRs still 20; aimfix PR still not open. The 5257a34c head above was correct at first check; 5939230a supersedes it.
- Mars order ~21:18 CDT (MEMORY): remaining extras to be done with Pokemon files — two workers spawned by another lane, NOT by this run, so no duplicate spawn here: (1) True Elements matchup chart derived from Pokemon decomp tables (Deep row/column TBD, nothing invented) + STAGED wiring diff only, diffed against resolver-based BattleView (battleResolver PR #107), never replacing the resolver — BattleView swap to battle-math.ts CANCELLED (would clobber resolver crit/multi-hit behaviour); (2) editor blink matched to FireRed title_screen.c (60-first/30-on/30-off), StartScreenCreator.tsx preview only, gate-checked PR, game title untouched. Phone live check remains Mars's step (after Pages rebuild + black-title fix).
- Next-plan draft item (5) updated accordingly: True Elements wiring worker in flight (staged only); editor blink worker in flight.

## FOR THE MAIN AGENT (new since 21:05, Sprite Art lane — present with actual files, not description alone)
- Merged: PR #247 (Mythar leg v6 cutout, merge 5257a34c = new main head, 1 file, 0 deletions) — LANE CORE 15/15 = 100%; NOT live until Pages rebuild.
- Rename verified: .../articulation-vfx-origin-fix-20261026/AIMFIX-RENAME-20261026/AIMFIX-RENAME-REPORT-20261026.md — aimfix sets now `-use-these`, flat-right saved as `-obsolete`, 0 deletions; aimfix PR in flight, not yet open.
- Dorowani deletion done: .../dorowani-hurtfix-20261026/DELETION-RECORD-20261026.md — exactly 1 old hurt frame deleted (hashes recorded), archive copy preserved; Mars pick between lightblue vs likeness hurt variant still owed.
- Opponent code-true grew 880 -> 1,056 files (VFX lane); close-out manifest/report still owed.
- Cross-lane: True Elements locked at 19 (Deep separate, option A) — matchups + wiring still owed.
