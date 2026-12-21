# Daily repo + deploy watch — 2026-12-05 09:07 CST

Job: mochiichao-daily-repo-deploy-watch
Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start
Work clone: ~/workspace/mochiichao-work/fresh-start
Live site: https://mochiichao-fresh-start.netlify.app/

## 1. GitHub main + open PRs (custom.github-api, user mhvnsnt verified)
- Authenticated user: mhvnsnt (id 197314870)
- Repo API: private=false, visibility=public, default_branch=main
  NOTE: API reports public; AGENTS.md canonical note says private standalone since 2026-10-28 swap. Recorded as observed from API, not resolved here.
- Main SHA: 4d43886e6b0122c8160409a41c6a2b096ec63fed
- Main message: Merge pull request #432 from mhvnsnt/docs/workshop-studio-system (Docs: workshop/studio system, 7 docs)
- Open PRs: 14
  - #429 Docs: pre-made parts first rule (Mars, 2026-11-20) head docs/premade-parts-first@4b8cd7c078
  - #428 Docs: sourcing rule (Mars, 2026-11-19) head docs/sourcing-rule@b021f6278e
  - #312 Orchestrator pre-flight close: Tier 2 prompt gap + quota re-check (2026-11-05) head orchestrator-tier2-preflight-20261105@708e1e8f05
  - #58 teardown-top10: programme ledger head teardown/top10-index-20261030@3064b29176
  - #57 teardown-skyrim-se T-K8+T-K10 head teardown/skyrim-place-marquee-20261030@ea12ce75b2
  - #56 teardown-bw2 T-B4 head teardown/bw2-habitat-20261030@0f518cf658
  - #55 teardown-fallout companion affinity head teardown/fallout-affinity-20261030@6dfecf3d12
  - #54 teardown-yakuza PR-Y3 head teardown/yakuza-help-table-20261030@3353b19fdb
  - #53 teardown-persona5 PR-P1+P3 head teardown/persona-register-schedules-20261030@1080200403
  - #52 teardown-spore T1/T2 head teardown/spore-part-grammar-20261030@c0e0d1a07e
  - #51 teardown-shadow-of-war N1/N2 head teardown/sow-rivalry-20261030@87d79d6433
  - #49 records: battle-payoff lane records (draft) head stage/battle-payoff-records-20261030@a199b1d1bd
  - #48 stage: 3D world full-tree snapshot (draft) head stage/world-3d-20261030@3ac3cf8794
  - #47 stage: traversal build full-tree snapshot (draft) head stage/traversal-build-20261030@b9073460b6

## 2. Pending-file check — 10/10 = 100% already on main (size + blob SHA match)
All files present locally in work clone AND on main with identical size and git blob SHA. Step 3 skipped per body.
- src/lib/generated/decomp_firered_tmhm_learnsets.json — 775630 B — e6d8c9f82dce2943271d44a5cfb17d095a594cf5 — MATCH
- src/lib/generated/decomp_firered_tutor_learnsets.json — 69792 B — e07f734600b717ad5b041140a91db168d9de3e62 — MATCH
- src/lib/generated/decomp_black2_species.json — 376844 B — 07ee0b55cca9855806502565e474bbdf3377ddf4 — MATCH
- src/lib/generated/decomp_black2_moves.json — 174462 B — 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2 — MATCH
- src/lib/generated/decomp_black2_learnsets.json — 1263918 B — 5a3eda742e76e148535fe4099b051a776c7034a3 — MATCH
- src/lib/generated/decomp_black2_evolutions.json — 47552 B — 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d — MATCH
- src/lib/generated/PROVENANCE.md — 2393 B — 1a0879dc38ec902e2c16b3dc34e5cc610aba209f — MATCH (root PROVENANCE.md absent locally and 404 on main — consistent; the file lives under src/lib/generated/)
- tools/extract_firered_tmhm_tutor.py — 4076 B — 17a370cba66ad3f121ddccc54fa9e377865e6377 — MATCH
- tools/extract_black2.py — 2364 B — 86af53c46a013329b2c0d7e05a8e684f26d8b02f — MATCH
- tools/extract_black2_moves_learnsets.py — 4507 B — 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f — MATCH
Counts: in-repo 10/10 = 100%, needs-Mars-input 0, still-owed 0 for this listed batch.
No branch, upload, build, or merge performed this run. Pebblefist HP guess untouched.

## 4. Live Netlify site — BLOCKED (private, title screen not verifiable publicly)
- browser.open text fetch: HTTP 401 upstream rejected.
- browser.browse live check (task e6a6f6d9, 9:08 AM CST): URL redirects to Netlify team-protection page (app.netlify.com/edge-access, site_id aae373f3-59b1-4037-8e25-2c44c2cfca5e), title "Team protection | Netlify". Visible: "This site is private" / "Sign in with an invited Netlify account to view it." No Mochiichao title screen or game content visible. Not 404, not blank.
- Result: cannot confirm title screen loads without an invited Netlify account sign-in or owner disabling team protection. No login attempted, no other site touched (endearing-scone-b3d816 untouched).
- Per body: report once as blocked, wait for user, do not keep retrying.

## Outcome
Check completed. Nothing pushed or merged this run because the listed extraction batch is already fully on main. One blocker to surface: Netlify site is private behind team protection, so the title-screen check cannot pass publicly.
