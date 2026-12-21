# Animation wiring batch 2783 GUARD — run log 2026-11-28 06:17 CST (run0617)

Verdict: LANDED. Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2783-GUARD-LAND-SUMMARY.md (final values in land file self-verification + stat below).

Firsthand only (this session):
- Gate probes FULL-OK: hidden_files worker-probe-run0617-2783a.txt 68 B md5 3b8062a1; /tmp worker-probe-run0617-2783.txt 66 B md5 a2466581; bulk worker-bulk-run0617-2783.txt 5,500 B md5 aea41365. btime 1795865491.
- GitHub me: login mhvnsnt.
- Duplicate guard: no BATCH-2783* land file before write or at re-check (parent run0615 probes only). Lane counts before: BATCH-*.md 2656, *-SUMMARY.md 2652, *-LAND-SUMMARY.md 236; after: 2657/2653/237.
- Manifest 158,555 B md5 5fea771b (3,310 lines); INVENTORY 64,015 B md5 a34f1491 (414 lines); loader 10,850 B md5 e0f9940c (258 lines). None edited.
- Upstream fresh fetch (fetch_upstream_2783_run0617_land.py 2,549 B md5 ec8014b0): 6 dirs, 62 entries, wh_batch2783_run0617_fresh_upstream.json 9,200 B md5 624099ff, cmp identical vs 2782 baseline, changed 0/62 = 0 pct. Verification batch, no manifest change. One sed naming slip (wh_batchrun0617 dest) caught, script fixed, output renamed, content unchanged.
- Heads: fresh-start main 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431); western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868). Open PRs fresh-start: 14 [429,428,312,58,57,56,55,54,53,52,51,49,48,47], #428/#429 open. Pages HTTP 404, 9,115 B md5 1eb970ce.
- Loader (wh_batch2783_run0617_loader_check.mts 2,212 B md5 51224ab1; log 8,911 B 21 lines md5 b688abbc): clips 128; human-player 88/88 = 100 pct; human-npc 88/88 = 100 pct. guard first-resolved cmu-guard-13-17 TRIM 3176-3296 previews/b2-guard-1317-3236.png. Pending intro/attack-kick/A_TPose all null with reasons. Retarget {"pending":128}.
- Existence: staged missing 0/128 = 0 pct; previews missing 0/128 = 0 pct. Counts: files_pulled 58, clips_wired 128, previews_rendered 209, pending_actions 3.
- Previous lands read in full: BATCH-2782-DANCE 14,188 B 96 lines md5 103945e0; BATCH-2779-GUARD 14,608 B 95 lines md5 e58def30. Claims match.
- Eye-check GUARD: 3/3 = 100 pct PASS (4 files viewed). b2-guard-1317-3236.png held boxing guard; b3-quat-Punch_Enter.png guard entry; b4-ual2-Sword_Block.png guard arm pose, sword absent; guard.png extra noted. All retarget pending.
- Owed: retarget 0/128 = 0 pct; pending_not_wired 3; walk frames 15/50 = 30 pct carried; title second shots 0/10 = 0 pct carried; Pages 404; PR #428/#429 pending Mars. Next batch 2784 WALK.
- Guardrails kept: no push/PR/repo writes/commits/deletions/overwrites; no Tekken material; printf-safe.
