# Daily repo + deploy watch — 2026-11-04 09:07 CST (final)

## 1. GitHub (custom.github-api, verified user mhvnsnt, id 197314870)
- Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start
- API on 2026-11-04: private=False, fork=False, default branch main
  (Note: this differs from standing AGENTS.md notes about a private standalone swap; the API response above is what was observed this run.)
- Main SHA: 92809ba2fc5d1f1c15c80c0ab202772c2c1195b6
- Branch endpoint returned protected=False for main this run.
- Open PRs: 13 — #223 (day/night per-menu variant table), #58, #57, #56, #55, #54, #53, #52, #51, #50, #49, #48, #47 (teardown/stage batches). No merge attempted by this watch; these are pre-existing open PRs, not the extraction batch.

## 2. Pending-file check — SKIP TO STEP 4 (all already on main, blob SHA + size match local)
Local work clone branch: feature/unified-data-sprites-2.5d (local clone has unrelated modified/untracked files; not touched by this watch).

| File | Main size | Main blob SHA | Local blob SHA | Match |
|---|---|---|---|---|
| src/lib/generated/decomp_firered_tmhm_learnsets.json | 775630 | e6d8c9f82dce2943271d44a5cfb17d095a594cf5 | e6d8c9f82dce2943271d44a5cfb17d095a594cf5 | yes |
| src/lib/generated/decomp_firered_tutor_learnsets.json | 69792 | e07f734600b717ad5b041140a91db168d9de3e62 | e07f734600b717ad5b041140a91db168d9de3e62 | yes |
| src/lib/generated/decomp_black2_species.json | 376844 | 07ee0b55cca9855806502565e474bbdf3377ddf4 | 07ee0b55cca9855806502565e474bbdf3377ddf4 | yes |
| src/lib/generated/decomp_black2_moves.json | 174462 | 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2 | 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2 | yes |
| src/lib/generated/decomp_black2_learnsets.json | 1263918 | 5a3eda742e76e148535fe4099b051a776c7034a3 | 5a3eda742e76e148535fe4099b051a776c7034a3 | yes |
| src/lib/generated/decomp_black2_evolutions.json | 47552 | 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d | 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d | yes |
| src/lib/generated/PROVENANCE.md | 2393 | 1a0879dc38ec902e2c16b3dc34e5cc610aba209f | 1a0879dc38ec902e2c16b3dc34e5cc610aba209f | yes |
| tools/extract_firered_tmhm_tutor.py | 4076 | 17a370cba66ad3f121ddccc54fa9e377865e6377 | 17a370cba66ad3f121ddccc54fa9e377865e6377 | yes |
| tools/extract_black2.py | 2364 | 86af53c46a013329b2c0d7e05a8e684f26d8b02f | 86af53c46a013329b2c0d7e05a8e684f26d8b02f | yes |
| tools/extract_black2_moves_learnsets.py | 4507 | 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f | 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f | yes |

Note on PROVENANCE.md: the body's bare "PROVENANCE.md" has no root copy locally and returns 404 on main at repo root. The copy that exists locally is src/lib/generated/PROVENANCE.md, and it IS on main with matching SHA/size. No new PR was created and nothing was merged by this run, per step 2's skip rule. No Pebblefist or roster data was touched.

## 3. Step 3 — not run (no pending files)

## 4. Netlify live site — BLOCKED / REPORTABLE (stop condition)
- https://mochiichao-fresh-start.netlify.app/ (endearing-scone-b3d816 NOT touched)
- browser.open text fetch failed with upstream HTTP 503 after 3 attempts.
- Read-only live browser check ran 09:08–09:09 CST: page loaded, but Netlify replaced the site with a "Site not available" notice stating the site was paused as it reached its usage limits, directing the site owner to Netlify billing / account upgrade. No game title screen content was visible. No clicks, sign-ins, or changes were made.
- Outcome: title screen does NOT load. Per the watch's stop conditions this is reported once and not retried on this run; it awaits Mars (Netlify account/billing decision). No deploy was attempted and no other site was touched.

## Verdict for this run
- Repo: healthy check, no action needed — extraction files already on main, no PR/merge by this watch.
- Deploy/site: BLOCKED — live site paused for usage limits. This is the reportable finding.
- No Pebblefist/roster guesses merged; nothing else changed.
