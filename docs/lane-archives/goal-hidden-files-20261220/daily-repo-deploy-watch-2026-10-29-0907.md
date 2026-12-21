# Daily repo/deploy watch — 2026-10-29 09:07 CDT (job mochiichao-daily-repo-deploy-watch)

## GitHub (custom.github-api, verified user mhvnsnt, id 197314870)
- Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start
- NOTE — repo state changed since the task body was written: repo is now private=True, fork=False
  (private standalone canonical repo from the 2026-10-28 swap), NOT the public fork the body describes.
  Old PR numbers / public-fork main do not carry over.
- Main SHA: 93114e0dd7729c7032dc0992b44cad6866d6d745
- Main head commit message: "Restore full FREE-STACK-PRODUCTION-NOTES.md including Vocaloid/Yamaha/Avanna and DSP method references"
- Main commit date: 2026-10-29T03:35:37Z (22:35 CDT 2026-10-28); parents: [] — orphan root, still.
- Main tree holds only docs/FREE-STACK-PRODUCTION-NOTES.md on current main (0 sprite files, 0 game files).
- Open PRs: 6 — 101, 100, 99, 12, 11, 10
  - #101 "Sequence build 1 — SEQUENCE-PLAN + Sequences 1–2 playable", head feature/sequence-build-1, base main, mergeable True, mergeable_state clean
  - #100 "Restore fork-only Dorowani runtime frames (walk + hurt) onto restore line", head feature/fork-dorowani-frames-restore-20261028, base feature/restore-full-tree-from-orphan-20261028
  - #99 "Restore full repo tree on top of current main + staged Vocaloid / music-wave stack", head feature/restore-full-tree-from-orphan-20261028 (220850ee589fd8dee5f787369d477e735157d953), base main, mergeable True, mergeable_state UNSTABLE (not clean — gate not passed)
  - #12/#11/#10: Outro Credit Gag v4/v3/v2 chain, stacked on feature branches, not main

## Pending-files check (step 2) — NOT on current main, but already staged on restore PR #99 — NO new PR created
- On current main (ref=main), all 10 listed paths return 404 via Contents API.
  (PROVENANCE.md at repo root 404s; the work-clone file is src/lib/generated/PROVENANCE.md — see yesterday's log.)
- On PR #99's branch (feature/restore-full-tree-from-orphan-20261028), all 10 files are present,
  byte-identical to the local work-clone copies (blob SHA match):
  - src/lib/generated/decomp_firered_tmhm_learnsets.json — 775630 bytes — e6d8c9f82dce2943271d44a5cfb17d095a594cf5
  - src/lib/generated/decomp_firered_tutor_learnsets.json — 69792 bytes — e07f734600b717ad5b041140a91db168d9de3e62
  - src/lib/generated/decomp_black2_species.json — 376844 bytes — 07ee0b55cca9855806502565e474bbdf3377ddf4
  - src/lib/generated/decomp_black2_moves.json — 174462 bytes — 8abb15459d1cfb94b98e9b2f66b0b6227ee22eb2
  - src/lib/generated/decomp_black2_learnsets.json — 1263918 bytes — 5a3eda742e76e148535fe4099b051a776c7034a3
  - src/lib/generated/decomp_black2_evolutions.json — 47552 bytes — 75d6559e8cd17cf0fbd093a574b30d07fe5bc80d
  - src/lib/generated/PROVENANCE.md — 2393 bytes — 1a0879dc38ec902e2c16b3dc34e5cc610aba209f
  - tools/extract_firered_tmhm_tutor.py — 4076 bytes — 17a370cba66ad3f121ddccc54fa9e377865e6377
  - tools/extract_black2.py — 2364 bytes — 86af53c46a013329b2c0d7e05a8e684f26d8b02f
  - tools/extract_black2_moves_learnsets.py — 4507 bytes — 19ddb7c1f1e8d66b05b97fad8fc1b4b8deef855f
- Local work clone: ~/workspace/mochiichao-work/fresh-start, branch feature/unified-data-sprites-2.5d,
  local copies present with the same sizes (PROVENANCE.md only under src/lib/generated/, not at root).
- DECISION — step 3 NOT executed, per the task's stop rule: creating a new branch from the orphan
  main and uploading only these 10 files would duplicate PR #99's restore work, diverge from the
  restore line, and would not restore the game. PR #99 is the vehicle that already carries them,
  and its mergeable_state is unstable, so its merge gate has NOT passed. No branch created, no files
  uploaded, no PR created, no merge attempted, no build run (nothing new to build), no deletions.
- Blocker to report: main remains the orphan root 93114e0d; restore PR #99 is open but UNSTABLE,
  so the extraction files (and the rest of the tree) are not on main yet. Recovery/merge of #99 is
  a Mars/other-lane decision, as recorded 2026-10-28 — this watch did not merge it.
- No Pebblefist HP 45 data merged or used. No other site touched; endearing-scone-b3d816 not touched.

## Live Netlify site (step 4)
- Site: https://mochiichao-fresh-start.netlify.app/
- browser.open text fetch: HTTP 401 (same edge-access pattern as 2026-10-28, which then resolved in the live browser).
- Live browser task completed 09:09–09:10 CDT (runtime-measured), read-only, no sign-in, no settings changed.
  VERIFIED: site loads and shows the game title screen. Tab title: "My Google AI Studio App".
  Visible title-screen text: "MOCHII STUDIOS", "MOCHIICHAO", "DIAMOND VERSION", "▼ PRESS ANY KEY ▼",
  on a black background with a small glowing teal icon. Not blank, no error page, no visitor password prompt
  in the final view. A Netlify site-tools toolbar is visible at the bottom right but did not block the title screen.
  Note: first load momentarily redirected to an app.netlify.com/edge-access URL before resolving to the site —
  the same pattern as 2026-10-28, and the same explanation for the browser.open HTTP 401.
- No deploy failure on the live site itself. The repo blocker above (orphan main, PR #99 unstable) is separate
  from the live site, which still serves the previously deployed title screen.

## Actions taken
- Read-only GitHub checks only (user verification, repo, main branch, open PRs, Contents API on main and on PR #99's branch), plus local file size/hash checks.
- No branch, PR, upload, merge, build, or deletion performed.
