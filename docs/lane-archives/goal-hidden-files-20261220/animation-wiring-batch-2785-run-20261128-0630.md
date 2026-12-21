# Animation-wiring batch 2785 RUN — run log 2026-11-28 06:30 CST (run0630)

- Verdict: LANDED (verification batch, no manifest change — upstream 0 changed).
- Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2785-RUN-LAND-SUMMARY.md (12,783 B, 93 lines, md5 b82be48990bc7015931de963ec481393; first-write 12,340 B / 84 lines / md5 63245fda568df5f541d3cd28834bf7ad).
- Gate probes run0630-2785: FULL-OK both paths + 5,500 B bulk (hidden_files probe 68 B md5 0d150fcf, /tmp probe 66 B md5 27ef9251, bulk md5 aea41365). Boot btime 1795865491.
- Previous batch 2784 WALK verified firsthand (15,751 B, 103 lines, md5 7caea0b4; read in full; matches parent figures exactly; upstream/loader/manifest/Pages claims match this run).
- Fresh upstream: wh_batch2785_run0630_fresh_upstream.json 9,200 B md5 624099ff, cmp-identical to 2784 baseline; changed 0/62 = 0 pct. Heads: western-heart 54cf05f4 (PR #1868), fresh-start 2f544714 (PR #431). Pages HTTP 404 (9,115 B, md5 1eb970ce); Pages API 404. Open PRs 14, #428/#429 open.
- Manifest untouched: 158,555 B md5 5fea771b; 128 clips; 88 actions; vocabulary 84; counts files_pulled 58 / clips_wired 128 / previews_rendered 209 / pending_actions 3; staged missing 0/128, previews missing 0/128; pending 3 (intro, attack-kick 143_24, A_TPose); retarget 0/128 = 0 pct.
- Loader check wh_batch2785_run0630_loader_check.mts/.log: 88/88 both slots; run => quat-run (Sprint_Loop, frames 0-16); run-family 1 action / 2 clips.
- RUN eye-check: 2/2 = 100 pct PASS firsthand (run.png, b5-run-0203-88-side.png).
- Guardrails: local-staging-only; no push/PR/repo writes/deletions/overwrites; no new file pulled; no Tekken-derived material touched.
- Next: 2786 DANCE.
