# Playtest attempt 9 fix (v3) — checkpoint

- Attempt 9 baseline: live main f3febcf3, PR #132 build, JS index-Dg0XP6Cs.js. Steps (a) hold FAIL, (b) manual-save strict FAIL, (c) Hex prompt PASS, (d) Hex win PASS.
- Note: main had since moved to 5abfe2e (PR #133 merged 2026-10-26 05:25 CDT, persisted START OVER hold across reloads). This fix branches from 5abfe2e, it does not redo PR #133.
- PR #134: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/134 — MERGED, merge commit c2e7dc569a5a2ee177f446bc59356928265d6074, new main c2e7dc569a5a2ee177f446bc59356928265d6074. Branch feature/autosave-noop-dedupe-1, head 3dd81728ee5aee17f6eeccd4e5221c9b50ebe0a2.

## Culprit path(s) found (by code trace, not guessing)

- Full write-path inventory on current main (5/5 call sites, 1 writer function): the ONLY `mochii_saves_*` writer is `saveGame` in src/lib/saveSystem.ts, called from (1) WorldEngine 60s interval autosave, (2) WorldEngine map-change autosave, (3) WorldEngine F5 manual quicksave, (4) GameShell Pause Save (manual), (5) SaveMenu Create New Save (manual). Title/IntroSequence slots views and SaveMenu list views only READ (getSaves/getSlotSummaries). There is NO slots-view writer in the codebase.
- Therefore attempt 9(b)'s second-view stamp (manual 5:09:16 AM -> 5:10:51 AM) cannot come from viewing slots. It comes from a WorldEngine autosave firing after a load/re-entry (or a world visit between slots views) while the game state was unchanged since the last save: the autosave re-serializes the loaded state and stamps a fresh timestamp onto identical content. This matches both symptoms exactly (content preserved, timestamp advanced, no revert).
- Why PR #132/#133 did not close it: the START OVER hold covers the START OVER case only, and a manual save CLEARS the hold, so the hold cannot explain or close the manual-save case. PR #133 (persisted hold) helps (a) after reloads but is irrelevant to (b).

## Fix (1 file, +52/-0, 0 deletions)

- src/lib/saveSystem.ts only: an `auto` write whose serialized content is identical to the slot's latest entry (by timestamp) is refused outright (returns null, no entry, no timestamp change; the interval caller already suppresses the "Game Autosaved" notice on null, from PR #133). Comparison uses sorted-key stringify, so a load round-trip that reorders keys does not defeat it; functions/undefined are skipped exactly as JSON.stringify skips them at save time. Manual saves are never deduped: an explicit save always writes. Any real change (movement, battle, pickup, settings) still autosaves normally.
- Untouched: Hex prompt/win paths, battle code, manual/F5/Pause saves, hold logic. No held confirmation item decided (no stats, types, HP, or canon touched).

## Gates (clean clone of main 5abfe2e + fix, NOT the dirty work clone)

- tsc --noEmit (npm run lint): PASS, 0 errors.
- validate:reference: PASS (only pre-existing warnings: Species 039 STEEL type, Dorowani 147 / Gabu 148 sheets without species.ts entries).
- Vite build: PASS (local dist JS index-J-SJFA-S.js; this is a local build hash, not a Pages publish).
- Standalone dedupe check: identical after JSON round-trip + key reorder = refused; HP change = writes; null = no skip.
- Manual secret check on the changed file: clean (no keys/tokens). No gitleaks claim (never installed/run).
- Merge gate at merge time: mergeable True, mergeable_state clean, head commit status success (Netlify deploy-preview). Netlify site endearing-scone-b3d816 untouched.

## Still owed (do NOT claim fixed until this passes)

- Pages rebuild from new main c2e7dc569a5a2ee177f446bc59356928265d6074 + live re-playtest (attempt 10) of: (a) START OVER hold byte-identical through world/map/idle/quit/repeated views until manual save, (b) manual-save summary unchanged across quit/reload/repeated views, (c) Hex prompt regression, (d) Hex win regression. The autonomous cron owns that re-playtest; this worker does not run playtests.
