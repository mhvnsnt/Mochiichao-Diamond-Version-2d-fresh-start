# Daily repo + deploy watch — Thu 2026-11-05 09:07 CST

## GitHub (custom.github-api, user mhvnsnt)
- Main SHA: c8da5562fc2961c3338004e3049d9921221a5351
- Main head: "Merge pull request #323 from mhvnsnt/feature/gapfill-s14slice225-20261105" (gap-fill S14 slice 225: garden outing bundle + research summary for species), committed 2026-11-05T14:37:09Z (08:37 CST). PR #323 merged today.
- Open PRs: 14 — #312 (orchestrator Tier 2 pre-flight close, 2026-11-05), #223, #58, #57, #56, #55, #54, #53, #52, #51, #50, #49, #48, #47. None is an extraction batch.

## Pending-file check (step 2)
All 10 listed files already on main (Contents API, blob SHA + size):
- src/lib/generated/decomp_firered_tmhm_learnsets.json — e6d8c9f82dce, 775,630 B
- src/lib/generated/decomp_firered_tutor_learnsets.json — e07f734600b7, 69,792 B
- src/lib/generated/decomp_black2_species.json — 07ee0b55cca9, 376,844 B
- src/lib/generated/decomp_black2_moves.json — 8abb15459d1c, 174,462 B
- src/lib/generated/decomp_black2_learnsets.json — 5a3eda742e76, 1,263,918 B
- src/lib/generated/decomp_black2_evolutions.json — 75d6559e8cd1, 47,552 B
- src/lib/generated/PROVENANCE.md — 1a0879dc38ec, 2,393 B
- tools/extract_firered_tmhm_tutor.py — 17a370cba66a, 4,076 B
- tools/extract_black2.py — 86af53c46a01, 2,364 B
- tools/extract_black2_moves_learnsets.py — 19ddb7c1f1e8, 4,507 B
Step 3 skipped per body (nothing pending). No branch created, no PR, no merge attempted.

## Live site (step 4) — BLOCKED
- https://mochiichao-fresh-start.netlify.app/ — browser.open failed HTTP 503 (3 attempts, 09:07 CST).
- Live-browser read 09:08–09:09 CST (browser-task:197dc555-a7fe-51c9-82d4-723b0a98cd88): page loads but shows Netlify placeholder "Site not available" — "This site was paused as it reached its usage limits. Please contact the site owner for more information." No Mochiichao title screen, content, or app elements. No HTTP status visible in browser view.
- This is a deploy/site failure per the body's stop conditions: report once and wait for the user. No upgrade or payment attempted (needs Mars's explicit approval). Netlify site endearing-scone-b3d816 untouched, as required.
- Note: main merged PR #323 at 08:37 CST today, but the site pause is a Netlify account usage limit, not a build failure from that merge — the placeholder is served instead of any build output.

## Outcome
- Repo healthy: main current, 14 open PRs, extraction batch fully on main (10/10 = 100%).
- Site DOWN (paused, usage limits) — reported to Mars via this run's result; awaiting his call on Netlify plan/billing.
