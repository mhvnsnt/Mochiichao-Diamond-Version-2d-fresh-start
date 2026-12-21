# Autonomous check — Thu 2026-10-29 10:55 CDT (Gabu #150 relabel diff vs restored main)

- MAIN: unchanged since 10:50 run — 25fdeec8 (PR #100 merge), 26,243 tree entries, 233/233 sprites. No new merges.
- OPEN PRs: 4, unchanged — #101 (Sequence build 1, head 8915d89e, mergeable_state DIRTY, do NOT merge) + Outro Credit Gag chain #10/#11/#12.
- No subagents/workers in flight (subagent.list: 0 active, 0 recent). No worker duplicated.
- PAGES: fetch of https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ returned HTTP 404 again this run (browser.open). Consistent with the 10:51 CDT live-browser "Site not found" confirmation last run. Live Pages build: NONE. Do NOT claim playable/deployable. No republish attempted (gated clean-clone step, later run).
- THIS RUN'S ONE STEP — Gabu #148→#150 relabel staging diffed against restored main:
  - Staging: 59 files, 96 label replacements (~/workspace/mochiichao-work/sprites-bake/relabel-gabu-150-staging-20261029/).
  - 10/59 = 17% of staged paths exist on restored main; 49/59 = 83% are local-only lane docs NOT on main.
  - All 10 on-main files still carry Gabu #148 on main (0 already at #150) — the relabel is still owed for them.
  - 9/10 = 90% are CLEAN: staged copy differs from main ONLY in Gabu 148→150 labels (0 non-label changed lines). Safe to PR verbatim from staging.
  - 1/10 EXCEPTION — sprite-art/overworld/CHECKPOINT-STEP3-CONTINUATION.md: 9 non-label changed lines. The staged copy carries a local-only Segment E post-merge note (PR #93 merged) that main's copy does not have. Do NOT push the staged copy verbatim; next run must re-derive it from main's version + only the 2 Gabu label changes, or exclude it from the PR.
  - RECOMMENDED NEXT PR SCOPE (for a later run, not this one): the 10 on-main files only (9 verbatim + 1 re-derived). The 49 local-only files stay staged, NOT added by this PR — adding them would turn a label fix into a 49-new-file batch.
- OUT-OF-STAGING FINDINGS (same theme, not in staging, need their own verification before any PR):
  - src/lib/spriteSheets.ts on main still uses Gabu '148' (8 word-boundary 148, 0×150: SHEET_DEFS key, speciesId, comments). Game-code relabel is a separate, build-gated change — verify atlas key usage first; do NOT fold it silently into the docs-only relabel PR.
  - src/data/core/species.json header/addendum prose on main still says "Dorowani (147) and Gabu (148)"; the actual Gabu dex-number record field was NOT separately verified this run — next run must check the record, not just the prose, before claiming species data is at #150.
- Held items unchanged (Gabu forest-fill card, Kittember night, Dorowani walk/hurt version call for #100, #101 dirty/rebase decision, #99 Vocaloid/music-wave stack unaudited, plus the standing show-first list). Nothing guessed, nothing silently decided.
- No PR opened, no push, no deletions, no force-push, no Netlify touch (endearing-scone-b3d816 untouched), no new cron, no worker spawned.
- Check data: autonomous-check-20261029-1055.json (presence), autonomous-check-20261029-1055-content.json (on-main label counts), autonomous-check-20261029-1055-diff.json (staged-vs-main diffs).
- Playable/deployable NOT claimed: main restored, Pages still 404, playtest gates still owed.
