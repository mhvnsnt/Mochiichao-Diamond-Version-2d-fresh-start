# Rebuild attempt 24 — API sync (no git fetch) — 2026-11-14
- 01:00 CST race guard PASS (only worker 5fe9f673 active).
- 01:02 CST verify: mismatch confirmed exactly — modified 114/114 still mismatched, missing 1774/1774 still missing, 0 present-but-wrong. Worklist 1888 files / 271,275,445 B. GitHub core rate limit remaining 4416/5000.
- Target: main 76adf22da68cbbcc081406d88465a8e1ec7d85aa (PR #427). Pages still 404.
- 01:02-01:04 CST chunk 1: 150/1888 files, 4,487,431 B (modified files first). Exit 0.
- 01:04-01:07 CST chunk 2: 450/1888 files cumulative, 6,164,049 B. Exit 0. Rate ~0.69 s/file.
- 01:07-01:10 CST chunk 3 (300 files, index 450-750): checkpoint reached 650/1888 files, 32,362,672 B, next src/lib/generated/mochiichao_moves_provenance.json. No failures, no EDQUOT.
- 01:10 CST CRON EXECUTION TIMEOUT (resolve phase): stopped work, killed in-flight chunk-3 process (SIGTERM). Checkpoint file is the resume point; partial files (if any) re-verify by hash on next run. Sync NOT complete.
- Resume: cd ~/workspace/mochiichao-work/pages-build && python3 api-sync-76adf22d.py sync --limit 300 (script resumes from api-sync-progress-20261114.json). Remaining after checkpoint: 1238 files / ~238,912,773 B. Then delete-removed, node_modules, build, publish.
