# Animation-wiring batch 2784 WALK — run log 2026-11-28 06:27 CST (run0627)

- Verdict: LANDED (verification batch, no manifest change — upstream 0 changed).
- Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2784-WALK-LAND-SUMMARY.md (15,751 B, 103 lines, md5 7caea0b400ed38574dfc011fca2e448e; first-write 15,308 B / 94 lines / md5 5d9861f643be37d051b7be8568f8dfc8).
- Gate probes run0627-2784: FULL-OK both paths + 5,500 B bulk (hidden_files probe 68 B md5 4aeca17b, /tmp probe 66 B md5 7dc806c5, bulk md5 aea41365). Boot btime 1795865491.
- Previous batch 2783 GUARD verified firsthand (14,420 B, 97 lines, md5 bc4ba642; read in full; upstream/loader/manifest/Pages claims match this run).
- Fresh upstream: wh_batch2784_run0627_fresh_upstream.json 9,200 B md5 624099ff, cmp-identical to 2783 baseline; changed 0/62 = 0 pct. Heads: western-heart 54cf05f4 (PR #1868), fresh-start 2f544714 (PR #431). Pages HTTP 404 (9,115 B, md5 1eb970ce). Open PRs 14, #428/#429 open.
- Manifest untouched: 158,555 B md5 5fea771b; 128 clips; 88 actions; staged missing 0/128, previews missing 0/128; pending 3 (intro, attack-kick 143_24, A_TPose); retarget 0/128 = 0 pct.
- Loader check wh_batch2784_run0627_loader_check.mts/.log: 88/88 both slots; walk => quat-walk (Walk_Loop, frames 0-32); walk-family 5 actions / 7 clips.
- WALK eye-check: 7/7 = 100 pct PASS firsthand (walk.png, b5-walk-0201-173-side.png, b5-walk-0701-159-side.png, b3-quat-Crouch_Fwd_Loop.png, b3-quat-Walk_Formal_Loop.png, b4-ual2-Walk_Carry_Loop.png with prop-absent caveat, b4-ual2-Zombie_Walk_Fwd_Loop.png).
- Guardrails: local-staging-only; no push/PR/repo writes/deletions/overwrites; no new file pulled; no Tekken-derived material touched.
- Next: 2785 RUN.
