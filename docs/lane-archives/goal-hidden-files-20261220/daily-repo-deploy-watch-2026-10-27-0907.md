# Daily repo/deploy watch — 2026-10-27 09:07 CDT (job mochiichao-daily-repo-deploy-watch)

## GitHub (custom.github-api, verified user mhvnsnt, id 197314870)
- Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, public (private=False)
- Main SHA: ae1d97e33eb2020e0e490d744f2572e6ed75ae64
- Main message: Merge pull request #291 from mhvnsnt/feature/phase1-ship-dorowani-sheets-sweep-20261027
- Main branch protected: true
- Open PRs: 21 — 290, 282, 261, 260, 256 (draft), 249, 233, 215, 214, 212, 206, 199, 186, 167, 157, 155, 154, 153, 98, 96, 92
- Note: #288 and #289, open in earlier 2026-10-27 logs, are no longer open; this run did not merge them and does not claim them.

## Pending-files check (step 2) — all 10 already on main, step 3 skipped
Local blob SHA (git hash-object) matches the main Contents API blob SHA for every file, so the local copies are byte-identical to main. No branch created, no files uploaded, no PR created, no merge attempted.

| File | Size (bytes) | Blob SHA on main = local |
|---|---|---|
| src/lib/generated/decomp_firered_tmhm_learnsets.json | 775630 | e6d8c9f82dce2943271d44a5cfb17d095a594cf5 |
| src/lib/generated/decomp_firered_tutor_learnsets.json | 69792 | e07f734600b717ad5b041140a91db168d9de3e62 |
| src/lib/generated/decomp_black2_species.json | 376844 | 07ee0b55cca9855806502565e474bbdf3377ddf4 |
| src/lib/generated/decomp_black2_moves.json | 174462 | 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2 |
| src/lib/generated/decomp_black2_learnsets.json | 1263918 | 5a3eda742e76e148535fe4099b051a776c7034a3 |
| src/lib/generated/decomp_black2_evolutions.json | 47552 | 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d |
| src/lib/generated/PROVENANCE.md | 2393 | 1a0879dc38ec902e2c16b3dc34e5cc610aba209f |
| tools/extract_firered_tmhm_tutor.py | 4076 | 17a370cba66ad3f121ddccc54fa9e377865e6377 |
| tools/extract_black2.py | 2364 | 86af53c46a013329b2c0d7e05a8e684f26d8b02f |
| tools/extract_black2_moves_learnsets.py | 4507 | 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f |

Note on path: the task's "PROVENANCE.md" resolves to src/lib/generated/PROVENANCE.md in the work clone (no root PROVENANCE.md exists there); that is the file verified on main.

## Live Netlify site (step 4) — NOT VERIFIED, not claimed as failed
- Site checked (only site touched): https://mochiichao-fresh-start.netlify.app/
- browser.open failed: HTTP 401 upstream_access_rejected.
- browser.browse recovery attempted twice: both failed with runtime error "sqlx error: pool timed out while waiting for an open connection" — a browser-tool infrastructure failure, not a site result.
- Therefore the title screen was NOT confirmed loaded this run, and no deploy failure is claimed. This gap needs a retry on a later run; do not report it as a Netlify deploy failure.
- No other site touched; endearing-scone-b3d816 not touched. No Pebblefist HP 45 data merged or used.

## Actions taken
- Read-only GitHub checks only, plus local git hash-object verification.
- No branch, PR, upload, merge, build, or deletion performed.
- Per the task's step 4, no routine user-facing status message is due for the repo side (nothing pending, nothing merged by this run).
