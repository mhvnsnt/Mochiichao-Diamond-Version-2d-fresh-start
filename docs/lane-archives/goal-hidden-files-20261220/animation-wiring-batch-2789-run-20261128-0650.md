# Animation-wiring batch 2789 RUN — run log 2026-11-28 0650 (worker series run0650)

Verdict: COLLISION — BATCH-2789-RUN-LAND-SUMMARY.md already landed by worker series run0657 before this run's land write. This run did NOT overwrite it and did NOT write a second land file.

## Existing land file (firsthand)

- Path: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2789-RUN-LAND-SUMMARY.md
- Size: 12,695 B, 93 lines, md5 320711ad233ca59e92fb2f4dc40cbe3a, mtime 2026-11-28 13:02:00 UTC
- It is worker series run0657 (2026-11-28 06:57 CST), verdict LANDED (verification batch, upstream 0 changed), Next 2790 DANCE. Read in full by this run.

## This run (run0650) independent verification summary

- Duplicate guard at start: no BATCH-2789* land file in lane home, hidden_files, /tmp, or ~/ (lane counts before: BATCH-*.md 2662; *-SUMMARY.md 2658; *-LAND-SUMMARY.md 242). Re-check immediately before land write found the run0657 land file (counts then 2663/2659/243). STOP per task; no overwrite.
- Gate probes run0650-2789: hidden worker-probe-run0650-2789a.txt create+append rc=0, 68 B md5 92a984be2165f09fbe50133733a322e1; /tmp worker-probe-run0650-2789.txt create+append rc=0, 66 B md5 bbf5146dbcc6aa1caf1728ce3a8584bf; hidden worker-bulk-run0650-2789.txt 5,500 B rc=0 md5 aea4136523edd9484b1cd6bf5f95a022. FULL-OK. Boot btime 1795865491.
- Previous batch BATCH-2788-WALK-LAND-SUMMARY.md: 15,416 B, 103 lines, md5 a7ec23d3abb026c9d8697527df950abe, read in full; Next names 2789 RUN. No mismatches vs this run's checks.
- Upstream fresh fetch (fetch_upstream_2789_run0650_land.py, 2,547 B md5 cff697093dc0b34036c9eaae55fc2d4d; github_api.py me login mhvnsnt rc=0; fetch rc=0): wh_batch2789_run0650_fresh_upstream.json 9,200 B md5 624099ffcbf609e540dd7239aad7c87d; 6 dirs, 62 entries (5/15/2/13/16/11); cmp vs 2788 baseline identical rc=0; Changed 0/62 = 0 pct. Also cmp-identical to run0657's upstream JSON. Main heads: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a; fresh-start 2f544714362d992a42947d9c76692859148ce281.
- Pages: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages" (/tmp/run0650-2789-pages.html, curl rc=0). Playable/deployable NOT claimed.
- Open PRs firsthand: 14 [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 and #429 open.
- Manifest/loader read-only, unchanged: wiring-manifest.json 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d; INVENTORY.md 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659; wiring-loader.ts 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Clips 128; distinct actions 88; action_vocabulary 84; counts files_pulled 58, clips_wired 128, previews_rendered 209, pending_actions 3; verification mix 111/10/5/2; staged missing 0/128 = 0 pct; previews missing 0/128 = 0 pct; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose); retarget 0/128 = 0 pct (128 pending; dorowani/gabu NOT wired).
- Loader check run0650 (wh_batch2789_run0650_loader_check.mts 2,224 B md5 7ca13e9d2fc5caecd57b600cb87f1405; Bun rc=0; log 8,823 B, 21 lines, md5 38ee621f7315c1ffe0f41b794812dbc0): clips 128; human-player 88/88 = 100 pct; human-npc 88/88 = 100 pct. RUN-family filter /run|jog|sprint/i: actions ["jog","run"], 3 clips. Loader first-resolved: run => quat-run Sprint_Loop 0-16; jog => quat-jog Jog_Fwd_Loop 0-22; sprint => null pendingReason null (no sprint action; Sprint_Loop is the run clip name). Pending intro/attack-kick/A_TPose => null with reasons. Retarget {"pending":128}.
- Eye-check RUN family (this run, /run|jog|sprint/i scope): 3/3 = 100 pct PASS — previews/run.png (375,270 B md5 448f38ba530accb837cbf80d920beece) sprint lean PASS; previews/b3-quat-Jog_Fwd_Loop.png (375,217 B md5 21f7f64b657adb00ff037103f3517723) upright jog PASS; previews/b5-run-0203-88-side.png (332,679 B md5 f181f997392b69949674b4c00ca00eec) stick-skeleton run stride PASS. Note: run0657's land file used /run/i scope (2 clips, eye-check 2/2); the jog clip is additional coverage from this run, not a contradiction.
- RUN mapping (this run): run => quat-run Sprint_Loop 0-16; run => cj-run-02-03 02_03 1-174; jog => quat-jog Jog_Fwd_Loop 0-22. All retarget pending.
- System: btime 1795865491; /home/hatch 150G, 113G used, 36G avail (76 pct); /tmp 512M, 52M used, 461M avail (11 pct).

## Guardrails kept

Local-staging-only; no GitHub push/PR/repo writes/git commits/deletions/overwrites; manifest/INVENTORY/loader untouched; no Tekken-derived material; CMU/open or Quaternius CC0 only. New run0650 files: probes/bulk, fetch_upstream_2789_run0650_land.py, wh_batch2789_run0650_fresh_upstream.json, wh_batch2789_run0650_loader_check.mts/.log, /tmp/run0650-2789-pages.html, /tmp/run0650-2789-prs.json/.err, and this run log. No land file written by this run (collision).

Next batch: 2790 DANCE. Owed: retarget 0/128 = 0 pct; pending_not_wired 3; walk frames 15/50 = 30 pct (carried from run brief, not re-measured); title second shots 0/10 = 0 pct (carried); Pages 404 firsthand; PR #428/#429 open firsthand.
