# MAIN-LANE PORT TO M1 + CRYSTAL — audit, 2026-10-30 ~20:30–21:00 CDT

Mars order 2026-10-30 ~20:24 CDT: work to m1 and Mochiichao Crystal, 100% done.
Scope: MAIN LANE ONLY. No pushes made by this worker — see blocker below.

## Re-verified targets (API, this run)
- Fresh-start: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, private=False, fork=False
  (flagged, contradicts 2026-10-28 private=True swap record; not assumed, not used as a push reason),
  main 52ce76b677a2d674dbbb82b8b952b5148980188e, tree 21,553 blobs, open PRs 13 (#58-#47 + #6).
- Crystal: mhvnsnt/Mochiichao-Crystal-Version-2d, private=True, fork=False, ~1.1 GB, has_pages=False,
  Pages API 404, gh-pages branch EXISTS at 1d4e5b78 but no Pages site — Pages status reported, no live build claimed.
- Crystal main at audit start a7c0f977 (tree 26,615); MOVED during audit to 47326175
  (merge PR #152, port P04 Cast-gaps, 2026-10-31T01:34:50Z), tree 26,700. Audit re-run against 47326175.
- Crystal m1: feat/m1-playable-start bd0fdc8a, feat/m1-dojo1-playthrough 652408e1,
  feat/m1-cover 652408e1 (identical tree to dojo1). Chain: #126 playable->main, #129 dojo1->playable.
- Crystal open PRs now 16 (was 15): new #154 "Owner directive: M1 ONLY — all game work to M1 + Crystal"
  plus #143, #141, #140, #130, #129, #128, #127, #126, #125, #124, #123, #122, #121, #108, #102.
- Fresh-start m1 (secondary audit only, NOT push targets): feat/m1-playable-start 1a3b06fd,
  feat/m1-dojo1-playthrough e60576ff.

## Audit method
Full recursive tree diff, blob SHA + size, fresh main 52ce76b6 vs each Crystal destination.
Crystal main (a7c0f977): missing 277, differ 121, extra-on-Crystal 4,351, identical 19,150.
Crystal main (47326175, re-audit): missing main-lane 77 unchanged, differ 116.
Crystal m1-playable / dojo1 / cover: missing 337 each, differ 134/136/136.
Crystal is NOT a stale copy of fresh: it is a parallel lineage with 4,351 extra files
(dialogue-kit, Era-3 full tree). Differ files are NOT safe blind overwrites — examples:
cries 229-335k on Crystal vs 24-51k on fresh; WorldEngine 111,342 B Crystal vs 203,486 B fresh;
species.json 42,185 B Crystal vs 110,608 B fresh; music.ts 7,648 B PR #104-era on Crystal
vs 10,502 B fresh (Title Music lane: deliberately not ported); audio-system 28,233 B Crystal
vs 41,274 B fresh (World Builder lane: deliberately not ported).

## Main-lane missing (the port set) — additions only, 0 deletions
- Crystal main 47326175: 77 files, 2,963,728 bytes (incl. fullMovePool.json 2,006,630 B).
  List: mainlane-port-missing-crystal_main.json (77).
  Breakdown: src/lib 58 impl+tests (after excluding 6 other-lane files below),
  src/lib/generated 3, src/data/core 16, src/components/game 3 (BattlePayoffSequence,
  BattleSceneBackdrop, CheatCodesPanel). Excluded from the 77: .orig x2 (junk).
- Crystal m1-playable / dojo1 / cover: 101 files each (77 above + 24 docs/tests/workflow,
  after removing show/production/rigs/RIG-AND-SHEET-SPEC.md to the rig lane).
  Extra 24: .github/workflows/ci-budgets.yml, CANON.md, GAME-BIBLE.md, docs DOSE-LEDGER,
  MOMENTS, PROGRESSION-PLAN, THE-RULE, WIRING-LAW, ci-budgets x2, design x3, narrative x3,
  tests bundle-budgets.json, check-bundle-budget.mjs, ci-budgets.test.ts, dialogue-structure.test.ts,
  e2e/gates.spec.ts, opponent-direction.test.ts, tiled-map-gates.test.ts, type-chart.test.ts.
  Lists: mainlane-port-final-crystal_m1_playable.json, mainlane-port-final-crystal_m1_dojo1.json
  (cover identical to dojo1).
- Import audit (main set): 0 real missing imports. One false positive (gapfillS0 test string).
  Only test reading differ files from disk: gapfillS0.test.ts (WorldEngine.tsx, main.tsx).
- Differ-dependent split-out: gapfillS0.test.ts — PROVEN to fail on Crystal as-is:
  Crystal WorldEngine lacks the PR #27 speciesId catch/wild writes and Crystal main.tsx lacks
  the restoreSavesFromIndexedDB import + slots 1-3 call. Porting it alone would go red.
  It is 1 file, held with the differ decision, not in the 76-file push set.
  Push set if authorised: 76 files (77 minus gapfillS0).

## Other-lane / excluded files (left to their lanes, NOT pushed here)
- Crystal main missing 277 = main 77 + world tiles bw2/hgss 89 + audio 18 + human model sheets/hands 77
  + show docs 3 + sprites/human assets 4 + show episode 1 + garden/creature/cries/sprites lib 6 + .orig 2.
- M1 missing 337 = main 101 + tiles 89 + audio 18 + human 77 + show-rigs 8 + sprites/human 9
  + show docs 25 + show episode 1 + other-lane lib 6 + .orig 2 + rig spec 1 (counted in show-rigs here).
- Differ files 116-121: all held, no overwrites. Includes CANON.md, cries, sprite atlases/manifests,
  species.json, WorldEngine, App/main, gameStore, battleResolver/combatPhase3/moves, music.ts, audio-system.

## BLOCKER — why no PR was created (plainly)
Crystal already has an active, in-order port programme in docs/PORT-CHECKLIST.md
("Diamond -> Crystal", one PR per piece, dependencies first, each PR checks its piece off).
P01 (bible/canon/docs), P02 (show research), P03 (CI/budgets), P04 (cast-gaps) MERGED tonight.
Pending pieces cover exactly this worker's main-lane set:
P05 core data, P06 base systems, P07 move train, P11 battle maps & payoff, P12 cheats/ranger,
P13 item-meaning, P14 host integration (incl. S6 + world clock + differ files).
A parallel 76-file main-lane PR from this worker would duplicate P05-P14, break their
check-off method, and conflict with the P05 worker in flight. The first push attempt
aborted safely on the Crystal main head move (a7c0f977 -> 47326175, P04 merge); no branch,
no commit, no PR was created. Nothing was deleted anywhere.

## Decision needed from parent / Mars (do not silently decide)
(a) Let Crystal P05-P14 run in dependency order (this audit feeds it: file lists + SHAs in
hidden_files, 76-file push script mainlane-port-push-crystal-main.py is ready but UNRUN
against the new head — it must be re-pointed to 47326175 before any use), OR
(b) Authorise this worker to override P-order with a single main-lane PR that also updates
docs/PORT-CHECKLIST.md (P05/P06/P07/P11/P12/P13 check-offs) in the same PR.
Until one is chosen: main-lane port to Crystal = audit complete, 0 files pushed.

## Held, unchanged (needs Mars, never silently decided)
- Gabu #150 relabel: AUDIT ONLY, no merge. 10-file scope (2026-10-29 diff) is present 10/10
  and BYTE-IDENTICAL on Crystal main, playable, dojo1, cover AND fresh main.
  Crystal versions still carry Gabu #148 in 8/10 by pattern search (2 files' 148 format differs
  from the search pattern). CHECKPOINT-STEP3-CONTINUATION.md must still be re-derived, not
  pushed verbatim (local-only Segment E note). spriteSheets.ts 148->150 via generated
  locked-atlas source only, never hand-edit — still owed.
- Dorowani walk/hurt version call (Mars-only); Dorowani 147 / Gabu 150 baseStats/dexText (nulls);
  title second-action shots 0/10; walk frames 15/50 = 30%; Pages publish (Crystal gh-pages
  branch exists but Pages API 404 — serving gap, not a rebuild alone); proprietary /
  private-conversion hold unchanged (nothing proprietary to Crystal until Mars decides
  mirror vs pokebw2-private-reference).

## Per-destination summary (main-lane missing only)
- Crystal main 47326175: in-repo 0/77 pushed by this worker (audit only) — 77 still-owed,
  0% pushed; differ 116 held; other-lane 200 still-owed to their lanes.
  Counting ALL fresh-main files: identical 19,150/21,553 = 88.9% already on Crystal main
  (a7c0f977 basis; re-audit basis 47326175: main-lane missing unchanged).
- Crystal m1-playable bd0fdc8a: main-lane 101 still-owed, 0 pushed.
- Crystal m1-dojo1 652408e1: main-lane 101 still-owed, 0 pushed.
- Crystal m1-cover 652408e1: main-lane 101 still-owed, 0 pushed (same tree as dojo1).
- Fresh-start m1 branches: heads verified only, no port attempted.

## Files
- Audit script: hidden_files/mainlane-port-20261030-audit.py (+ .out, .json)
- Trees: hidden_files/mainlane-port-tree-{fresh_main,crystal_main,crystal_m1_playable,crystal_m1_dojo1,crystal_m1_cover,crystal_main2}.json
- Missing lists: hidden_files/mainlane-port-missing-crystal_main.json (77),
  hidden_files/mainlane-port-final-crystal_m1_playable.json (101),
  hidden_files/mainlane-port-final-crystal_m1_dojo1.json (101)
- Import audit: hidden_files/mainlane-port-import-audit.py, hidden_files/mainlane-port-import-issues.json
- Unrun push script (DO NOT run as-is — head changed): hidden_files/mainlane-port-push-crystal-main.py
