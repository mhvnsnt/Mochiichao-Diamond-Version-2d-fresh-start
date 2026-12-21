# BATCH-2843 GUARD LAND SUMMARY (run0235, 2026-12-05 02:30 CST autonomous-continue)

## Verdict: LANDED (local staging only)

- Scope: local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader READ-ONLY. No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed.
- Rotation: 2842 DANCE -> **2843 GUARD** -> next 2844 SIT.
- Worker series: run0235. All findings below verified firsthand in this session with my own tool output.

## Duplicate guard (before any 2843 write)

- Lane home `BATCH-2843*`: none (ls: No such file or directory) — PASS.
- Hidden files `*batch2843*`: none (ls: No such file or directory) — PASS.
- Lane counts before: BATCH-*.md 2727, *-LAND-SUMMARY.md 296, lane maxdepth-1 files 4299, lane recursive files 5389.

## Gate probes (series run0235)

- hidden_files/batch2843-run0235-probe-a.txt: create+append rc=0, 74 B, md5 acd96c0448dd4591784a2e98922ce8cd, contents verified by read-back (2 lines).
- Lane home batch2843-run0235-probe-b.txt: rc=0, 74 B, md5 acd96c0448dd4591784a2e98922ce8cd, contents verified.
- /tmp/batch2843-run0235-probe-c.txt: rc=0, 74 B, md5 acd96c0448dd4591784a2e98922ce8cd, contents verified.
- ~/batch2843-run0235-probe-d.txt: rc=0, 74 B, md5 acd96c0448dd4591784a2e98922ce8cd, contents verified.
- Bulk: hidden_files/batch2843-run0235-bulk.txt 5500 B, md5 90ccf01d7a44584a408c529991f2e23e, read-back verified.
- Date: Sat Dec 5 08:31:22 UTC 2026 (gate), 08:31:26 UTC (bulk verify). btime 1796456537. Disk: /home/hatch 150G total, 112G used, 37G free (76%); /tmp 512M, 21M used (4%).
- Gate result: PASS (4/4 paths create+append, bulk written). No EDQUOT or write failure observed.

## Previous-batch verification (firsthand)

- BATCH-2842-DANCE-LAND-SUMMARY.md: 7010 B, 83 lines, md5 c5e30ab581fdd6cd229f44e66f139f4e.
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d — matches the value recorded in BATCH-2842 (158555 B, md5 5fea771be977af36996052af5091355d).
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — matches BATCH-2842 (64015 B, md5 a34f1491b0711723af27593d4d720659).
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — matches BATCH-2842 (10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9).
- Manifest/INVENTORY/loader unchanged since 2842. Read BATCH-2842 firsthand in this session to make this comparison.

## GUARD family (re-derived from manifest firsthand)

- Total clips 128, distinct actions 88. Strict action `guard` = 2 clips of 128 total (2/128 = 2%):
  - index 21: cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | previews/b2-guard-1317-3236.png | verified-direct-preview | [human-player, human-npc] | retarget_status pending, target WH-Canonical-22 | staged staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3675245 B, BVH, CMU Graphics Lab (free for commercial use per INVENTORY.md, NSF EIA-0196217 credit).
  - index 56: quat-guard-enter | Punch_Enter | frames 0-20 | previews/b3-quat-Punch_Enter.png | verified-direct-preview | [human-player, human-npc] | retarget_status pending, target WH-Canonical-22 | staged staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2459987 B, glTF, CC0 1.0 (Quaternius).
- Both preview files exist on disk (343278 B / 380967 B). Both staged files exist with manifest-matching sizes (3675245 / 2459987 B, match=True).
- Manifest notes: cmu-guard-13-17 is a TRIM (low-motion window 3176-3296, hands ~2 units below head = face height, preview 3236 feet planted, fists up in front of face/chest, torso upright; whole 13_17 file must NOT be used as guard). quat-guard-enter is a guard ENTRY (fists raised at face, stepping forward), not a held guard and NOT a prefight intro; glTF-mirror-only (UAL1 FBX has no Punch_Enter take).
- Retarget: both guard clips retarget_status pending. Manifest-wide retarget pending 128/128.

## Loader check (this run)

- Script: hidden_files/wh_batch2843_run0235_loader_check.mjs (2057 B, md5 f5368bb476c1dd521f88e6c2c6b1af9e); log: wh_batch2843_run0235_loader_check.log (974 B, md5 3e4665ceebd099b936f5975bf3e959b3). Run with node rc=0. Replicates wiring-loader.ts playClip ranking (verified-direct-preview first, then joint-render, partial, family-verified, not-visually-verified, fk-stick-render).
- Total clips: 128. Distinct actions: 88.
- human-player: actions 88, resolve 88/88 = 100%.
- human-npc: actions 88, resolve 88/88 = 100%.
- guard first-resolved: human-player => cmu-guard-13-17 (13_17 TRIMMED guard hold, 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png); human-npc => cmu-guard-13-17 (same). Note: both guard clips are verified-direct-preview (rank 0 tie), so manifest order decides; cmu-guard-13-17 (index 21) precedes quat-guard-enter (index 56).
- Exhaustive guard clips (2): cmu-guard-13-17; quat-guard-enter (Punch_Enter, 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png).
- pending_not_wired: 3 entries, all resolve null with reason present: intro; attack-kick (from 143_24); A_TPose.
- Retarget: pending=128 (0/128 = 0% retargeted).

## GUARD eye-check (firsthand, muse.read)

- previews/b2-guard-1317-3236.png (343278 B): grey stick skeleton, both forearms raised vertically in front of the upper body with elbows bent, hands at head height, torso upright, legs in a staggered stance with feet planted. Reads as a boxing guard hold; matches manifest notes (feet planted, fists up in front of face/chest, torso upright). PASS.
- previews/b3-quat-Punch_Enter.png (380967 B): orange mannequin, both fists raised to face/chin height, elbows tucked, torso slightly crouched, one leg forward in a stepping pose. Reads as entering/stepping into a guard; matches manifest notes (fists raised at face, stepping forward; guard ENTRY, not a held guard). PASS.
- Result: 2/2 = 100% PASS.

## Upstream via GitHub API (this run)

- Helper: python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py read --path ... (leading slash required; first attempt without it failed with a path error and was corrected — not a rate limit).
- Raw JSON saved: wh_batch2843_run0235_upstream_main.json (58013 B, md5 e27ddc6bfc544e24716d288f9c32e459); wh_batch2843_run0235_upstream_pulls.json (280069 B, md5 7c3e3ec2cde9f22cf004bd1cdb499e3e); wh_batch2843_run0235_upstream_ghpages.json (166 B, md5 58b3941afc9a9e79a0307999b736c019).
- Main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)", committer/author date 2026-12-05T02:59:21Z.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428/#429 pending Mars — not touched.
- gh-pages branch: absent (API 404, "Branch not found").
- No rate limit hit.

## Pages check

- curl -sI https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> HTTP/1.1 404 Not Found. Pages still 404 — deploy NOT claimed.

## Owed items

- Retarget: 0/128 = 0% done (128 pending).
- pending_not_wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 wired, by design (no segment invented).
- Pages: 404, not deployed — 0% deployed.
- PR #428 + PR #429 pending Mars (not touched) — 0/2 merged by this worker (Mars-only).
- Next batch: 2844 SIT.

## Counts after

- BATCH-*.md: 2728 (+1). *-LAND-SUMMARY.md: 297 (+1). Lane maxdepth-1 files: 4301 (+2 vs before: lane probe-b + this land file). Lane recursive files: 5391 (+2).
