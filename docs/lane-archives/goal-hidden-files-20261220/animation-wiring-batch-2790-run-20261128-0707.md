# Animation-wiring batch 2790 DANCE — run log 2026-11-28 0707 (worker series run0707)

Verdict: LANDED (verification batch, upstream 0 changed). Land file written by this run; no collision.

## Land file (firsthand)

- Path: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2790-DANCE-LAND-SUMMARY.md
- Final: 13,886 B, 95 lines, md5 4d5fc11eadfd7733ed21fe3c1e1c4831, mtime 2026-11-28 13:13:18 UTC. First-write 13,443 B, 86 lines, md5 8a35f4882ec8f3de4538f3fbf7e774f6; self-verification appended after.
- Lane counts: before BATCH-*.md 2663 / *-SUMMARY.md 2659 / *-LAND-SUMMARY.md 243; after 2664 / 2660 / 244.

## This run (run0707) verification summary

- Duplicate guard at start and immediately before land write: no BATCH-2790* land file in lane home, hidden_files, /tmp, or ~/ (only old 2026-11-23 parent probes parent-probe-2790a/b.txt, 98 B each). No active subagents at run start.
- Gate probes run0707-2790: hidden worker-probe-run0707-2790a.txt create+append rc=0, 70 B md5 938d7dfa5ec140a99bf1ad8fdcc822de; /tmp worker-probe-run0707-2790.txt create+append rc=0, 74 B md5 e7cce588eb9414a56165a73b587a7b52; hidden worker-bulk-run0707-2790.txt 5,500 B rc=0 md5 aea4136523edd9484b1cd6bf5f95a022. FULL-OK. Boot btime 1795865491.
- Previous batch BATCH-2789-RUN-LAND-SUMMARY.md: 12,695 B, 93 lines, md5 320711ad233ca59e92fb2f4dc40cbe3a, read in full; Next names 2790 DANCE. No mismatches vs this run's checks.
- Upstream fresh fetch (fetch_upstream_2790_run0707_land.py, 2,549 B md5 b2d8786f10ba2926dcf568e24ddd113f; github_api.py me login mhvnsnt rc=0; fetch rc=0): wh_batch2790_run0707_fresh_upstream.json 9,200 B md5 624099ffcbf609e540dd7239aad7c87d; 6 dirs, 62 entries (5/15/2/13/16/11); cmp vs 2789 baseline identical rc=0; Changed 0/62 = 0 pct. Main heads: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a; fresh-start 2f544714362d992a42947d9c76692859148ce281.
- Pages: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages" (/tmp/run0707-2790-pages.html, curl rc=0). Playable/deployable NOT claimed.
- Open PRs firsthand: 14 [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 and #429 open.
- Manifest/loader read-only, unchanged: wiring-manifest.json 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d; INVENTORY.md 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659; wiring-loader.ts 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Clips 128; distinct actions 88; action_vocabulary 84; counts files_pulled 58, clips_wired 128, previews_rendered 209, pending_actions 3; verification mix 111/10/5/2; staged missing 0/128 = 0 pct; previews missing 0/128 = 0 pct; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose); retarget 0/128 = 0 pct (128 pending; dorowani/gabu NOT wired).
- Loader check run0707 (wh_batch2790_run0707_loader_check.mts 2,210 B md5 ce1e8c273bbdfe00b2a98df829ed9c7b; Bun rc=0; log 9,007 B, 21 lines, md5 50fc2d81845a182311d0d5016fc7ec5c): clips 128; human-player 88/88 = 100 pct; human-npc 88/88 = 100 pct. DANCE-family filter /dance/i: actions ["dance"], 3 clips. Loader first-resolved: dance => cmu-dance-lambada cmu_55_02_lambada_loop 1-72 (preview 36). Pending intro/attack-kick/A_TPose => null with reasons. Retarget {"pending":128}.
- Eye-check DANCE family (this run, /dance/i scope): 3/3 = 100 pct PASS — previews/b2-dance-lambada-36.png (337,824 B md5 8605a798974b15b0f1d8233aeb517660) stick-skeleton twisted dance pose, one arm overhead PASS; previews/b3-quat-Dance_Loop.png (382,405 B md5 f1500b40824357b35d2ae56fbfc26bb8) gold mannequin dance groove, fists low PASS; previews/b1073-dance-1504-12800.png (58,265 B md5 07a02d3dcc2744c334f1f20431e937db) FK stick render, asymmetric raised arms PASS.
- DANCE mapping (this run): dance => cmu-dance-lambada cmu_55_02_lambada_loop 1-72 (preview 36); dance => quat-dance Dance_Loop 0-24; dance => cj-dance-15-04 15_04 dance loop 12625-13100. All retarget pending.
- System: btime 1795865491; /home/hatch 150G, 113G used, 36G avail (76 pct); /tmp 512M, 54M used, 459M avail (11 pct).

## Guardrails kept

Local-staging-only; no GitHub push/PR/repo writes/git commits/deletions/overwrites; manifest/INVENTORY/loader untouched; no Tekken-derived material; CMU/open or Quaternius CC0 only. New run0707 files: probes/bulk, fetch_upstream_2790_run0707_land.py, wh_batch2790_run0707_fresh_upstream.json, wh_batch2790_run0707_loader_check.mts/.log, /tmp/run0707-2790-pages.html, /tmp/run0707-2790-prs.json/.err, land file, and this run log.

Next batch: 2791 GUARD. Owed: retarget 0/128 = 0 pct; pending_not_wired 3; walk frames 15/50 = 30 pct (carried from run brief, not re-measured); title second shots 0/10 = 0 pct (carried); Pages 404 firsthand; PR #428/#429 open firsthand.
