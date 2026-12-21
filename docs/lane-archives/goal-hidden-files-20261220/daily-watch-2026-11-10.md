# Daily repo + deploy watch — Tue 2026-11-10 09:07 CST

## GitHub (custom.github-api, verified user mhvnsnt)
- Main SHA: cce252c3206926b2e8202c35a6dcce063b837ea7 (unchanged from 2026-11-09; merge PR #406, 2026-11-09T09:06:05Z, "gap-fill S14 slice 304: garden outing bundle + job-labour-status reading")
- Open PRs: 12 (#312, #58, #57, #56, #55, #54, #53, #52, #51, #49, #48, #47) — same set as 2026-11-09; none is the extraction batch; no merge action taken.

## Step 2 — pending files check (all 10 already on main; step 3 skipped)
Verified via Contents API on main, size + blob SHA:
- src/lib/generated/decomp_firered_tmhm_learnsets.json — e6d8c9f82dce2943271d44a5cfb17d095a594cf5, 775630
- src/lib/generated/decomp_firered_tutor_learnsets.json — e07f734600b717ad5b041140a91db168d9de3e62, 69792
- src/lib/generated/decomp_black2_species.json — 07ee0b55cca9855806502565e474bbdf3377ddf4, 376844
- src/lib/generated/decomp_black2_moves.json — 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2, 174462
- src/lib/generated/decomp_black2_learnsets.json — 5a3eda742e76e148535fe4099b051a776c7034a3, 1263918
- src/lib/generated/decomp_black2_evolutions.json — 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d, 47552
- src/lib/generated/PROVENANCE.md — 1a0879dc38ec902e2c16b3dc34e5cc610aba209f, 2393 (root PROVENANCE.md 404, matches local layout)
- tools/extract_firered_tmhm_tutor.py — 17a370cba66ad3f121ddccc54fa9e377865e6377, 4076
- tools/extract_black2.py — 86af53c46a013329b2c0d7e05a8e684f26d8b02f, 2364
- tools/extract_black2_moves_learnsets.py — 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f, 4507
No branch created, no upload, no PR, no merge — nothing pending.

## Step 4 — live site check (STILL DOWN, unchanged from 2026-11-09)
- https://mochiichao-fresh-start.netlify.app/ does NOT load the title screen.
- browser.open: HTTP 503 after 3 attempts.
- Live browser read 09:08–09:09 CST (load + reload): Netlify "Site not available" page — "This site was paused as it reached its usage limits. Please contact the site owner for more information." Directs owner to Netlify Billing docs / log in to upgrade plan. No title-screen content visible.
- This is the same Netlify usage-limits pause already reported on 2026-11-09. Per stop conditions: reported once, no retry, waiting on Mars (owner action: Netlify account / plan upgrade). Did NOT touch site endearing-scone-b3d816.

## Outcome
Repo side healthy, nothing to push/merge. Live site still DOWN (paused, usage limits) — no change since yesterday's alert; no new alert sent.
