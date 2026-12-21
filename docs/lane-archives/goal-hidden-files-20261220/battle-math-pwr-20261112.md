# Battle-math PWR remainder — progress checkpoint, 2026-11-12 ~21:50 CST
## Run interrupted by cron timeout BEFORE PR opened. No external side effects committed: no branch, no file upload, no PR. All work below is read-only investigation + this checkpoint file.

## Main head (verified this run via GitHub API): cdce0625b77e4e0c1c472f0a26b1a19ccc174f60 (PR #411 merged 2026-11-13T03:29:33Z)

## STEP 1 — PWR display source: FOUND, live on main
- Source: `src/world/WorldEngine.tsx:3509` — `{mType} | PWR {mPower || '-'}` in the inline battle menu.
- `mPower = mResolved?.power ?? mDef?.power` (line 3501); `mResolved = resolveBattleMove(mName)` (3499).
- "PWR -" appears iff `resolveBattleMove` returns null AND `GAME_DATA.moves[mName]` is undefined.
- `resolveBattleMove` (WorldEngine.tsx:210) delegates to `resolveWorldMove` in `src/lib/worldMoveBridge.ts:253` — 4 branches: (1) MOVES_DB by id, (2) legacy alias `"Quick Attack" -> QUICK_ATTACK`, (3) GameData island native (30 registered specs), (4) MOVES_DB by display name. Branch 1 returns null if `getMoveAnimation(id)` is null — but `moveAnimation.test.ts` locks every MOVES_DB id to a profile, so branch 1 cannot null for a live id.
- Coverage is LOCKED by existing tests on main: `worldMoveBridge.test.ts` asserts `validateWorldMoveCoverage() === []` over every reachable key (GameData moves + starters/mochiichao lists + FULL_WORLD moves + MOVES_DB ids/names + aliases), plus `"Vine Lash" -> power 45`, `"Quick Attack" -> QUICK_ATTACK`, `"QUICK_ATTACK" -> power 40 / "Swift Movement"`.
- Starter keys verified: Lv5 Sproutle = `createMochii("038", 5)` -> moves `[TACKLE, QUICK_ATTACK]` (learnsets-live.test.ts locks this; JSON learnset 038: TACKLE@1, QUICK_ATTACK@5, VINE_LASH@6). Both resolve in MOVES_DB (bp 40/40) and in the bridge. No starter key hits the `unknownMove` path; `buildLegacyMoveTable()` (battleWiring.ts) converts ALL MOVES_DB entries.
- `doBattleAction` (WorldEngine.tsx:2902-2909) already has the v5.3 fix: an unresolvable click logs visibly ("could not be resolved — no damage dealt") and stays in the menu — the v5.2 silent no-op cannot recur.
- No "PWR" string anywhere else: grep of BattleView, battleResolver, moves, battleWiring, hudCustom, worldBattleCore, worldMoveBridge, battle-math, engine = 0; GitHub code search for PWR repo-wide = 0. `ppTypeLine` (hudCustom.ts) renders `TYPE · PP x/y` only — BattleView never showed PWR.
- CONCLUSION step 1: PWR- mechanism fully traced; every reachable starter/wild/trainer/GameData key resolves on current main. NO code fix needed for PWR. The v5.2 report predates the bridge + v5.3 fix.

## STEP 2 — Wild-battle damage path: VERIFIED, with one correction to the task premise
- CORRECTION: the LIVE wild-battle path is NOT BattleView. `App.tsx:42-43`: `view === 'BATTLE'` -> BattleView, but `setBattleEnemy` is passed to WorldEngine and NEVER called anywhere in WorldEngine.tsx (full-file grep: 1 occurrence, the props destructure at line 284). Live wild encounters go: `WorldEngine.triggerWildBattle` (line 1062, `setScreen("battle")`) -> inline battle UI -> `doBattleAction` -> `worldBattleHit` (src/lib/worldBattleCore.ts:336) -> `worldBattleDamage` -> battle-math `calculateDamage`. BattleView's `resolveTurn` call (line 559) is real but on the unreachable route; both routes converge on the same `calculateDamage`.
- Live path already uses `createMochii` level-scaled stats for wild mons (v5.2 fix in triggerWildBattle comments; the old raw-base-stats route was removed in v5.3).
- Hand-computed REAL encounter numbers (Lv5 Sproutle instance: atk 12/def 12/hp 21; wild Lv5 Mochii flat: atk 10/def 10/hp 20; formula levelTerm 4):
  - Player TACKLE/QUICK_ATTACK (bp 40, no STAB, neutral type — live path passes neutral multipliers, Draco-gated): base 5 -> roll 92% = 4, roll 85% = 4, roll 100% = 5. Range 4-5.
  - Wild Mochii TACKLE vs Sproutle (def 12): base 4 -> roll 92% = 3, roll 85% = 3, roll 100% = 4. Range 3-4.
  - Both directions land inside the audit acceptance 3-6. The v5.2 "damage 0-1" report is dead on current main (it predates the resolver wiring AND the createMochii wild-stat fix).
  - Note: `calculateDamage` floor is 1 (battle-math.ts lines 629/647/653); the 3-6 band comes from the real stats, not a floor.
- MISSING (the actual PR work): NO test on main exercises REAL low-level wild-encounter inputs. `worldBattleCore.test.ts` uses only synthetic flat fixtures (atk 10/def 10, e.g. "no STAB: base 5 -> roll 92% = 4"); `battle-math.test.ts` has only synthetic L50 cases. No wild-encounter test exists.

## PLANNED PR (not opened — timeout hit first)
- Branch: `feature/battle-math-pwr-fix-20261112` from main cdce0625.
- 1 file changed, 0 deletions: `src/lib/worldBattleCore.test.ts` — new describe block "live wild encounter (v5.2 acceptance: wild Mochii damage 3-6)" using REAL inputs: `createMochii("038", 5)` player instance + wild Lv5 Mochii flat shape exactly as `triggerWildBattle` builds it, through `worldBattleHit` (live path -> calculateDamage), deterministic rngs:
  - player TACKLE roll 92 -> 4; roll 85 -> 4; roll 100 (sequence rng) -> 5; assert `>= 3` and in 3-6.
  - player QUICK_ATTACK roll 92 -> 4 (same bp, priority move acts).
  - wild TACKLE vs player roll 92 -> 3; roll 85 -> 3; roll 100 -> 4.
  - Lv6 Sproutle VINE_LASH (STAB, neutral type) roll 92 -> 8 (above the neutral 3-6 band, expected for a STAB hit; assert `>= 3` + acts).
- RNG mechanics verified from battle-math.ts: `rollAccuracy`: `floor(rng()*100)+1 <= threshold` (acc 100 always hits for rng 0.5/0.99); `rollCrit` stage 0: `floor(rng()*16) === 0` (0.5/0.99 = no crit; 0.0 = crit, avoid as constant); damage roll `100 - floor(rng()*16)`; `worldBattleHit` consumes accuracy roll first, then crit roll, then damage roll — constant rngs work, sequence rng [0.5, 0.5, 0.0] gives roll 100.
- The test must be RUN locally before opening the PR (test script: `npm run test` = `vitest run src/lib`). No usable node_modules found yet: work clone `~/workspace/mochiichao-work/fresh-start` is dirty + on old commit 11e9a3b (do NOT commit from it); pages-build/main-clone does not exist at `~/workspace/mochiichao-work/pages-build/main-clone`. Next run needs a clean main-head checkout + `npm ci` (or reuse an existing clean clone with node_modules) to run `vitest run src/lib/worldBattleCore.test.ts`.
- PR pattern to use: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261112-1820-open-pr.py` (dynamic_credentials + Contents API + POST /pulls). Do NOT merge the PR; report number/URL/checks/mergeable state.
- HELD, untouched: blackout 30%, Draco-gated type chart (live path passes neutral multipliers — do NOT fill the chart in this PR), slots 047-146.

## Fetched main copies in hidden_files/ (all from live main this run)
battle-main-BattleView.tsx, battle-main-battleResolver.ts, battle-main-battleWiring.ts, battle-main-hudCustom.ts, battle-main-moves.ts, battle-main-species.ts, battle-main-battle-math.ts, battle-main-battle-math.test.ts, battle-main-engine.ts, battle-main-worldBattleCore.ts (as .ts2), battle-main-worldBattleCore.test.ts, battle-main-worldMoveBridge.ts, battle-main-worldMoveBridge.test.ts, battle-main-moveAnimation.ts, battle-main-moveAnimation.test.ts, battle-main-learnsets-live.test.ts, battle-main-WorldEngine.tsx, battle-main-App.tsx, battle-main-package.json, battle-main-vite.config.ts, battle-math-pwr-20261112-fetch.py

## Other observations for parent
- Live Pages site is DOWN: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ returns HTTP 404 ("Site not found"), confirmed twice this run and already recorded 18:20 (gh-pages branch: None). A live re-playtest of wild damage 3-6 is therefore BLOCKED on a Pages rebuild/publish, not on code.
- GitHub code search returned total_count 0 for both "PWR" and "setBattleEnemy" even though setBattleEnemy IS in App.tsx on main — the search index is stale/unreliable; all "nothing calls X" claims above rest on direct full-file greps of fetched main files, not on code search.

## PR RUN 2026-11-12 ~22:05 CST (this run) — test written + run green locally
- Main head re-verified via API: cdce0625b77e4e0c1c472f0a26b1a19ccc174f60 (unchanged). Open PRs 12, none is this PR. Live Pages still 404 (parent-verified; not re-checked this run).
- Clean test checkout: tarball endpoint 404s under this credential, so fetched the minimal closure (20 files) via Contents API into ~/workspace/mochiichao-work/battle-math-pwr-clone (FETCH-MANIFEST.json with blob SHAs). Base test file sha256 matches the 21:40 fetched copy exactly.
- CORRECTION 1 (checkpoint was wrong): Lv6 Sproutle VINE_LASH roll 92 = 9, NOT 8. The 8 is the Lv5 atk-12 value; VINE_LASH is learned at 6, Lv6 atk is 14: base 5 -> +2 = 7 -> STAB 10 -> roll 92% = 9. Test asserts 9 and it PASSES.
- CORRECTION 2 (checkpoint was wrong): sequence rng [0.5, 0.5, 0.0] does NOT give roll 100 under forceCrit: false — calculateDamage uses `opts.forceCrit ?? rollCrit(...)`, so an explicit false short-circuits the crit roll and worldBattleHit consumes accuracy then damage only. First run: 2 failed (roll-100 cases got roll 92). Fixed to seq [0.5, 0.0] -> roll 100; comment in the test records why.
- npm ci BLOCKED by disk quota: two attempts failed with TAR_ENTRY_ERROR Unknown system error -122 (EDQUOT) on /home/hatch, incl. the retry failing on ~/.npm/_logs writes. Workaround (read-only reuse, nothing written to quota): symlinked node_modules from ~/workspace/mochiichao-work/title-creatures-9/repo/node_modules (same repo, vitest 3.2.7 / vite 6.4.2, satisfies package.json ranges ^3.2.4 / ^6.2.3; has @vitejs/plugin-react, tailwindcss, @tailwindcss/vite, typescript). Full `npm run test` (= vitest run src/lib) could NOT be run — only the minimal closure was fetched, so only this file's suite ran. The PR's CI will run the full gate.
- LOCAL TEST RESULT: vitest run src/lib/worldBattleCore.test.ts — 59/59 PASS (51 pre-existing + 8 new). tsc --noEmit on the changed file (esnext/bundler/es2022/resolveJsonModule/skipLibCheck) — exit 0. Diff vs main: +150 lines, 0 removed lines, 1 file.
- Next: open the PR via Contents API (branch feature/battle-math-pwr-fix-20261112 from cdce0625). Do NOT merge.

## PR RUN 2026-11-12 ~22:10 CST — PR #412 OPENED (parent run, no worker)
- Main head re-verified via API: cdce0625 (unchanged). Open PRs 12 -> 13.
- Diff re-verified vs live main before upload: main blob f66c6cef50a11545d102386bac53efc14fb7c927 (515 lines) -> clone 663 lines, +148 added, 0 removed. (Checkpoint's "+150" was approximate; exact is +148.)
- Branch feature/battle-math-pwr-fix-20261112 was absent (404) before creation; created from cdce0625.
- PR #412: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/412, head deffe674ba92514ec2e85914e1ba32466d0b4d24, 1 file, +148/-0.
- PR state at 22:13 check: open, mergeable true, mergeable_state unstable, budgets + guard in_progress.
- NOT merged this run. Next run: re-check gate green + mergeable clean, then gate-checked merge; verify on main by blob SHA.
- Live Pages still HTTP 404 (curl this run) — live re-playtest still blocked on Pages rebuild.
