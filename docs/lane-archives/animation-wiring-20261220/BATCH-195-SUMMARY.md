# Western Heart Stage 2 — BATCH 195 SUMMARY (upstream check BLOCKED by GitHub rate limit; local check only, no new clips)

- **Date:** 2026-10-27 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new.
- **Batch-number note:** batch 194 already exists from the prior
  occurrence, so this distinct scheduled occurrence (attempt 1) is
  recorded here as the next sequential batch, 195, and the batch-194 file
  was NOT overwritten.
- **Fresh-record note:** NO fresh upstream record was written this run
  (see §1 blocker). The last successful fresh record remains batch 194's
  (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch194_fresh_upstream.json`,
  md5 e4c617b85b3c49731e4c2d4104be02ca). Nothing was compared against it
  this run, because no new upstream listing was obtained — do NOT read
  this run as "upstream identical to batch 194".

- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Manifest md5
  28ad82dc74284f655b74bdfbb320e7b1, loader md5
  ff6cdd3d0b538f9cfff71f7ded52ca46 — same as the batch-17 through batch-194
  state. Batch string still ends "+ Batch 8".

## 1. Upstream check BLOCKED — GitHub API rate limit (hard stop, not retried)

Script: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch195_check.py`
(batch-194 script with only the output path changed: surrogate credential,
api.github.com only, redirects refused). It failed on the first directory
(`mhvnsnt/western-heart/anims/show/cape-jones/`) with HTTP 403.

A follow-up diagnostic read (the connector doc's harmless `me` read plus
one Contents read, to establish the cause — not a retry of the batch) returned
GitHub's own message: "API rate limit exceeded for user ID 197314870",
`X-RateLimit-Remaining: 0`, `X-RateLimit-Reset: 1793147105`
(= 2026-10-27 19:25:05 CDT, ~47 minutes after this run's 18:38 CDT start).
Per the rate-limit rule this is a hard stop for this provider in this run:
no further GitHub requests were made, no subagent or replacement check was
dispatched, and no replacement schedule was created. The limit resets on
its own; it is NOT a Mars-only decision and needs no action from Mars.
Next scheduled occurrence should re-run the same fresh upstream check
after the reset before concluding anything new about unwired batches.

## 2. Local consolidation re-checks (all PASS, re-verified this run, no GitHub needed)

| Check | Result |
|---|---|
| Manifest clips count | PASS — 126 clips, unchanged (manifest counts block agrees: files_pulled 57, total_bytes 98,561,364, previews_rendered 204) |
| Staging totals match manifest counts (57 distinct files, 98,561,364 bytes, recomputed across staging/ + staging-ual2/ + staging-cape-jones/ by file count and byte sum, exact match) | PASS — staging totals recomputed this run: 57 files / 98,561,364 bytes, exact match (staging 41 files / 69,784,272 + staging-ual2 2 / 7,914,424 + staging-cape-jones 14 / 20,862,668) |
| Every clip's staged file exists on disk | PASS — all 126 clip staged refs resolve; 0 missing |
| Previews count matches manifest | PASS — 204 PNGs under previews/, matching counts.previews_rendered |
| Eye-check (re-read existing verification previews, no new render) | PASS — previews/idle.png, walk.png, guard.png, b7-ual2-Idle_No_Loop-14-front.png, b5-drink-1309-351.png re-read: all 640x640 RGBA PNGs, poses consistent with prior verification |

## 3. Guardrails honoured this run

Local staging only. No GitHub push, no work-clone git changes (status was
read only, not modified), no `src/assets/` changes, no clobbering other
lanes. No Tekken-derived or unclear-origin file was staged or staged for
a public-repo push; the 12 cape-jones baked GLBs remain RESTRICTED and
unpulled. No payments, no Kaggle notebook/dataset creation, no paid tools.

## Conclusion

No new batch was wired this run, and — unlike batches 9–194 — this run
does NOT establish that no next unwired batch exists, because the fresh
upstream check never completed (rate-limited). Local wired state is
unchanged and fully verified (126 clips / 57 files / 98,561,364 bytes /
204 previews). Inventory is NOT declared fully wired. Next scheduled
occurrence: re-run the fresh upstream check first (after the 19:25 CDT
rate-limit reset); if it then matches batch 194 byte-for-byte, the
no-new-batch conclusion resumes on that evidence.
