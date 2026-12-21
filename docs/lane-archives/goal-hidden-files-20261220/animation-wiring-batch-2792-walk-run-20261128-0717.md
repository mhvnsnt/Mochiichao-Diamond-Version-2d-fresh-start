# Animation-wiring batch 2792 WALK — run log 2026-11-28 0717 (worker series run0717)

Verdict: LANDED (verification batch, upstream 0 changed). 2791 GUARD was corroborated firsthand by this run, found already landed by run0710 at re-check (no duplicate written), so this run landed 2792 WALK.

## Land file (firsthand)

- Path: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2792-WALK-LAND-SUMMARY.md
- Final: 15,816 B, 104 lines, md5 e5a66d3fbd6e22c08fc4bfb2f98b8c2d, mtime 2026-11-28 13:24:42 UTC. First-write 15,373 B, 95 lines, md5 056fe9760a4dc95c2d24c0bc4ec7d253; self-verification appended after.
- Lane counts: before BATCH-*.md 2665 / *-SUMMARY.md 2661 / *-LAND-SUMMARY.md 245; after 2666 / 2662 / 246.

## 2791 corroboration by this run (run0717, before 2792)

- Duplicate guard at start: no BATCH-2791* land file in lane home, hidden_files, /tmp, or ~/.
- Gate probes run0717-2791: hidden worker-probe-run0717-2791a.txt 70 B md5 8d8db7fcc890a6ea0e75e031aeb68687; /tmp worker-probe-run0717-2791.txt 74 B md5 a849686c2ed3b8cf77a5ede60102f143; bulk 5,500 B md5 aea4136523edd9484b1cd6bf5f95a022. FULL-OK.
- Upstream run0717: fetch_upstream_2791_run0717_land.py 2,549 B md5 defaeffc997fb0dbd610cf593e695197, rc=0; wh_batch2791_run0717_fresh_upstream.json 9,200 B md5 624099ffcbf609e540dd7239aad7c87d, cmp-identical to run0710 and 2790 baselines.
- Loader run0717: wh_batch2791_run0717_loader_check.mts 2,226 B md5 3e1c082a42b73a7ac499d8205b9844bc, Bun rc=0; log 9,032 B, 22 lines, md5 6f4c3205c324162a1a84c94d094d9b12, cmp-identical to run0710 log.
- Eye-check GUARD 3/3 PASS firsthand (b2-guard-1317-3236.png, b3-quat-Punch_Enter.png, b4-ual2-Sword_Block.png).
- At re-check, BATCH-2791-GUARD-LAND-SUMMARY.md already existed (13,774 B, 95 lines, md5 73a8ed9cd7f12914431961643346bf27, mtime 13:19:17 UTC, run0710) with run log animation-wiring-batch-2791-guard-run-20261128-0710.md (4,554 B md5 202396531e5857e3ced025b1fc3dd240). Read in full; all claims match this run's checks. No duplicate 2791 land written.

## This run (run0717) 2792 verification summary

- Duplicate guard at start and immediately before land write: no BATCH-2792* land file in lane home, hidden_files, /tmp, or ~/ (only old parent-probe-2792b.txt).
- Gate probes run0717-2792: hidden worker-probe-run0717-2792a.txt create+append rc=0, 70 B md5 e246d1a3c0703629b5eddffd5f4d8163; /tmp worker-probe-run0717-2792.txt create+append rc=0, 74 B md5 5143e1def868443b9f18640eb302f59b; hidden worker-bulk-run0717-2792.txt 5,500 B rc=0 md5 aea4136523edd9484b1cd6bf5f95a022. FULL-OK. Boot btime 1795865491.
- Previous batch BATCH-2791-GUARD-LAND-SUMMARY.md: 13,774 B, 95 lines, md5 73a8ed9cd7f12914431961643346bf27, read in full; Next names 2792 WALK. No mismatches vs this run's checks.
- Upstream fresh fetch (fetch_upstream_2792_run0717_land.py, 2,548 B md5 f34d2eee754ddcc148337434936cd4cc; github_api.py me login mhvnsnt rc=0; fetch rc=0): wh_batch2792_run0717_fresh_upstream.json 9,200 B md5 624099ffcbf609e540dd7239aad7c87d; 6 dirs, 62 entries (5/15/2/13/16/11); cmp vs 2791 baseline identical rc=0; Changed 0/62 = 0 pct. Main heads: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a; fresh-start 2f544714362d992a42947d9c76692859148ce281.
- Pages: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages" (/tmp/run0717-2792-pages.html, curl rc=0). Playable/deployable NOT claimed.
- Open PRs firsthand: 14 [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 and #429 open.
- Manifest/loader read-only, unchanged: wiring-manifest.json 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d; INVENTORY.md 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659; wiring-loader.ts 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. Clips 128; distinct actions 88; action_vocabulary 84; counts files_pulled 58, clips_wired 128, previews_rendered 209, pending_actions 3; verification mix 111/10/5/2; staged missing 0/128 = 0 pct; previews missing 0/128 = 0 pct; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose); retarget 0/128 = 0 pct (128 pending; dorowani/gabu NOT wired).
- Loader check run0717 (wh_batch2792_run0717_loader_check.mts 2,259 B md5 ec3524e26735714d146a6400a8876cce; Bun rc=0; log 10,184 B, 29 lines, md5 6567530d174672cdb75b727f53128854): clips 128; human-player 88/88 = 100 pct; human-npc 88/88 = 100 pct. WALK-family filter /walk/i: actions ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"], 7 clips. Loader first-resolved: walk => quat-walk Walk_Loop 0-32. Pending intro/attack-kick/A_TPose => null with reasons. Retarget {"pending":128}.
- Eye-check WALK family (this run, /walk/i scope): 7/7 = 100 pct PASS — previews/walk.png (378,836 B md5 2cadfb9aca0e68e8d3acdf7b2654cd9b) mid-stride PASS; previews/b5-walk-0201-173-side.png (319,455 B md5 c467137825e49f00278b72c3183fd784) side-profile stride PASS; previews/b5-walk-0701-159-side.png (325,027 B md5 1f582443b0547a2d1665bd8c46e70c28) opposite phase PASS; previews/b3-quat-Crouch_Fwd_Loop.png (384,484 B md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b) deep crouch PASS; previews/b3-quat-Walk_Formal_Loop.png (381,257 B md5 6ef02cea0e88d9dbce2b36c493a040b8) formal upright PASS; previews/b4-ual2-Walk_Carry_Loop.png (386,824 B md5 f0ca0b02c11f4e3743f06c76c4654768) carry pose PASS; previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (388,059 B md5 977278482c69bf3f4994bac3624c2cf7) zombie shamble PASS.
- WALK mapping (this run): walk => quat-walk Walk_Loop 0-32; walk => cj-walk-02-01 02_01 1-344; walk => cj-walk-07-01 07_01 1-317; crouch-walk => quat-crouch-walk Crouch_Fwd_Loop 0-48; walk-formal => quat-walk-formal Walk_Formal_Loop 0-32; walk-carry => ual2-walk-carry Walk_Carry_Loop 0-48; walk-zombie => ual2-walk-zombie Zombie_Walk_Fwd_Loop 0-32. All retarget pending.
- System: btime 1795865491; /home/hatch 150G, 113G used, 36G avail (76 pct); /tmp 512M, 57M used, 456M avail (11 pct).

## Guardrails kept

Local-staging-only; no GitHub push/PR/repo writes/git commits/deletions/overwrites; manifest/INVENTORY/loader untouched; no Tekken-derived material; CMU/open or Quaternius CC0 only. New run0717 files: 2791 corroboration probes/fetch/upstream/loader/pages/prs + 2792 probes/bulk, fetch_upstream_2792_run0717_land.py, wh_batch2792_run0717_fresh_upstream.json, wh_batch2792_run0717_loader_check.mts/.log, /tmp/run0717-2792-pages.html, /tmp/run0717-2792-prs.json/.err, land file, and this run log.

Next batch: 2793 RUN. Owed: retarget 0/128 = 0 pct; pending_not_wired 3; walk frames 15/50 = 30 pct (carried from run brief, not re-measured); title second shots 0/10 = 0 pct (carried); Pages 404 firsthand; PR #428/#429 open firsthand.
