# Western Heart Stage 2 — BATCH 198 SUMMARY (upstream check NOT attempted — GitHub rate limit still in effect; local check only, no new clips)

- **Date:** 2026-10-27 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new.
- **Batch-number note:** batch 197 already exists from the prior
  occurrence (18:57 CDT), so this distinct scheduled occurrence
  (attempt 1, scheduled 19:07 CDT) is recorded here as the next sequential
  batch, 198, and the batch-197 file was NOT overwritten.
- **Fresh-record note:** NO fresh upstream record was written this run
  (see §1). The last successful fresh record remains batch 194's
  (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch194_fresh_upstream.json`,
  md5 e4c617b85b3c49731e4c2d4104be02ca). Nothing was compared against it
  this run, because no new upstream listing was obtained — do NOT read
  this run as "upstream identical to batch 194".

- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Manifest md5
  28ad82dc74284f655b74bdfbb320e7b1, loader md5
  ff6cdd3d0b538f9cfff71f7ded52ca46 — same as the batch-17 through batch-197
  state. Batch string still ends "+ Batch 8".

## 1. Upstream check NOT attempted — rate-limit reset not yet reached (deliberate, not a retry)

Batch 195 hit GitHub's API rate limit on its first directory read, with
GitHub's message "API rate limit exceeded for user ID 197314870",
`X-RateLimit-Remaining: 0`, `X-RateLimit-Reset: 1793147105`
(= 2026-10-27 19:25:05 CDT, re-verified this run by epoch conversion with
`TZ=America/Chicago date -d @1793147105`).
This run started 2026-10-27 19:07 CDT — about 17 minutes BEFORE that
reset. Making a fresh upstream check now would knowingly hit the same
exhausted quota, so NO GitHub request of any kind was made this run: no
Contents reads, no diagnostic `me` read, no subagent or replacement check
dispatched, no replacement schedule created. A 403/429 rate-limit block is
a hard stop for that provider; the limit resets on its own and is NOT a
Mars-only decision and needs no action from Mars. Next scheduled
occurrence (after 19:25 CDT) should re-run the same fresh upstream check
(batch-194/195 script pattern, output path bumped) before concluding
anything new about unwired batches.

## 2. Local consolidation re-checks (all PASS, re-verified this run, no GitHub needed)

| Check | Result |
|---|---|
| Manifest clips count | PASS — 126 clips, unchanged (manifest counts block agrees: files_pulled 57, total_bytes 98,561,364, previews_rendered 204) |
| Staging totals match manifest counts (57 distinct files, 98,561,364 bytes, recomputed across staging/ + staging-ual2/ + staging-cape-jones/ by file count and byte sum, exact match) | PASS — staging totals recomputed this run: 57 files / 98,561,364 bytes, exact match (staging 41 files / 69,784,272 + staging-ual2 2 / 7,914,424 + staging-cape-jones 14 / 20,862,668) |
| Every clip's staged file exists on disk | PASS — all 126 clip staged_paths resolve; 0 missing |
| Previews count matches manifest | PASS — 204 PNGs under previews/, matching counts.previews_rendered |
| Eye-check (re-read existing verification previews, no new render) | PASS — previews/idle.png, walk.png, guard.png, b7-ual2-Idle_No_Loop-14-front.png, b5-drink-1309-351.png all verified 640x640 RGBA PNGs, poses consistent with prior verification |

## 3. Guardrails honoured this run

Local staging only. No GitHub push, no work-clone git changes, no
`src/assets/` changes, no clobbering other lanes. No Tekken-derived or
unclear-origin file was staged or staged for a public-repo push; the 12
cape-jones baked GLBs remain RESTRICTED and unpulled. No payments, no
Kaggle notebook/dataset creation, no paid tools. No GitHub API calls at
all this run (see §1).

## Conclusion

No new batch was wired this run, and — unlike batches 9–194 — this run
does NOT establish that no next unwired batch exists, because the fresh
upstream check was deliberately not attempted while the batch-195 rate
limit is still in effect (reset 19:25 CDT). Local wired state is
unchanged and fully verified (126 clips / 57 files / 98,561,364 bytes /
204 previews). Inventory is NOT declared fully wired. Next scheduled
occurrence: re-run the fresh upstream check first (after the 19:25 CDT
rate-limit reset); if it then matches batch 194 byte-for-byte, the
no-new-batch conclusion resumes on that evidence.
