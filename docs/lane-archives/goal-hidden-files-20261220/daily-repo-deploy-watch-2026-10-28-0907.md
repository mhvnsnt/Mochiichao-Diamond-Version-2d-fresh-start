# Daily repo/deploy watch — 2026-10-28 09:07 CDT (job mochiichao-daily-repo-deploy-watch)

## GitHub (custom.github-api, verified user mhvnsnt, id 197314870)
- Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, public (private=False), default branch main, main branch protected: true
- Main SHA: 084cb9754c3dd1cea4dbfa569572533860b214c7
- Main head commit message: Merge PR #488: Wielder production system landed at show/production/wielder/ (69 files, byte-exact)
- Repo pushed_at: 2026-10-28T14:13:48Z (09:13 CDT — main advanced during this run; this run merged nothing)
- Open PRs: 12 — 468, 465, 464, 456, 407, 372, 336, 322, 296, 282, 256, 186
- Note: open-PR count fell from 21 in the 2026-10-27 log to 12; the closures/merges since then were by other lanes, not this run, and are not claimed here.

## Pending-files check (step 2) — all 10 already on main, step 3 skipped
Local blob SHA (git hash-object) matches the main Contents API blob SHA for every file, so the local copies are byte-identical to main. No branch created, no files uploaded, no PR created, no merge attempted, no build run (not needed — nothing pending).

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

Note on path: the task's "PROVENANCE.md" resolves to src/lib/generated/PROVENANCE.md in the work clone (no root PROVENANCE.md exists there); that is the file verified on main. The root-path Contents lookup 404s, which is expected, not a missing file.

## Live Netlify site (step 4) — VERIFIED (correction, browser task returned after the first final write)
- Site: https://mochiichao-fresh-start.netlify.app/ — loads and shows the game's title screen. No sign-in required, nothing changed, gameplay not entered.
- Browser tab title: "My Google AI Studio App"
- Visible title-screen text: "MOCHII STUDIOS", "MOCHIICHAO", "DIAMOND VERSION", "▼ PRESS ANY KEY ▼", on a black background with a small glowing teal icon in the center.
- Note: an initial brief redirect to a Netlify edge-access page resolved on its own to the title screen; no load error on the final page. This also explains the earlier browser.open HTTP 401 — the fetch service hit the edge-access redirect, not a site outage.
- The earlier "NOT VERIFIED" section above is superseded by this verified result; no deploy failure occurred.
- No other site touched; endearing-scone-b3d816 not touched. No Pebblefist HP 45 data merged or used.

## Actions taken
- Read-only GitHub checks only, plus local git hash-object verification.
- No branch, PR, upload, merge, build, or deletion performed.
- Per the task's step 4, no routine user-facing status message is due (nothing pending, nothing merged by this run, site verified loading).

## Second confirmation (09:12–09:13 CDT status check)
- A follow-up status check re-confirmed the same result: the live site loads and shows the title screen, no error, no changes, no other site visited. No new information beyond the first verified check.
