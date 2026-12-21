# Batch 2023 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-13 09:17 CST, attempt 1. Next sequential batch after 2022 (2026-11-13 08:27 CST, no-op verification run; its summary survives only in /tmp). A second 09:07 CST instance mis-labelled itself "batch 2021" (it followed the on-disk 2020 summary and did not see the /tmp 2021/2022 chain); its verification agrees with this run (2021 == 2020) and does not change the chain — this is batch 2023 of the surviving artifact chain.
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.
- QUOTA #47 STILL TRIPPED, narrowed to creates-only: probe ~09:19 — HOME CREATE_FAIL (Errno 122, "Disk quota exceeded"), HOME APPEND_OK (small-write probe), /tmp CREATE_OK + APPEND_OK. Parent probes 0911/0913 were split pairs (CREATE_FAIL + APPEND_OK); no two consecutive full-OK pairs yet, so no clearance. Home 75% used (111G of 150G, 38G free) — file-count quota, not disk space. /tmp 39% used (199M of 512M). No wipe observed at this run's boundary; the /tmp batch-2021/2022 files survived. A1 cleanup yes remains the durable unblocker.
- CONSEQUENCE: this summary, the fresh upstream record, the next-run script, AND the daily-log entry are /tmp holding copies (promotion backlog below); no new home content was written this run except a small daily-log append if it verified (see §2 note).

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api route)

- Fresh listing fetched live this run (/tmp/wh_batch2023_check_run_exec.py, adapted from /tmp/wh_batch2023_check_run.py with OUT redirected to /tmp and PREV pointed at the /tmp 2022 record, because hidden_files/wh_batch2022_fresh_upstream.json does not exist on home). Diff vs 2022 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs (2023 == 2022 == 2021 == 2020).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged, incl. 15_04 wired in batch 1073).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh upstream record: /tmp/wh_batch2023_fresh_upstream.json (holding copy; promote to hidden_files/wh_batch2023_fresh_upstream.json when home creates clear).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2022). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — idle): previews/idle.png intact (379,394 bytes, sha256 556277b1f4630e5002d44b7f584943bdd56a9a12b73e3a309fa16eecc6cc273b) — orange joint mannequin standing upright, arms relaxed at sides, head slightly bowed — consistent with the wired idle clip (quat-idle, verified-direct-preview) and distinct from walk/run/talk. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Promotion backlog (all in /tmp, promote when home creates/appends clear): this file → `western-heart-anims/BATCH-2023-SUMMARY.md`; `/tmp/wh_batch2023_fresh_upstream.json` → `hidden_files/wh_batch2023_fresh_upstream.json`; `/tmp/wh_batch2024_check_run.py` → `hidden_files/wh_batch2024_check_run.py`; `/tmp/wh_batch2023_memory_entry.md` → append to `~/memory/2026-11-13.md` (append-only, never rewrite in place; the run attempted the append and verified by grep — if the grep failed, the /tmp copy is the holding record); plus the still-unpromoted batch-2021/2022 backlog (`/tmp/BATCH-2021-SUMMARY.md`, `/tmp/BATCH-2022-SUMMARY.md`, `/tmp/wh_batch2022_fresh_upstream.json`, `/tmp/wh_batch2023_check_run.py`, `/tmp/wh_batch2022_memory_entry.md` if present).
- Next run: /tmp/wh_batch2024_check_run.py is ready (OUT 2024, PREV 2023, diff labels 2023 vs 2024; compiles OK). If home creates are still blocked at the next run, redirect OUT to /tmp and PREV to the /tmp 2023 record as this run did.

## 4. Addendum — /tmp wipe + QUOTA #47 closure (~09:25 CST, same run)

- Between the 09:19 probes and 09:25, /tmp was WIPED (now 1% used, 8K; the only file left was this summary, written 09:25). Wiped with it: the /tmp holding copies /tmp/BATCH-2021-SUMMARY.md, /tmp/BATCH-2022-SUMMARY.md, /tmp/wh_batch2022_fresh_upstream.json, /tmp/wh_batch2022_check_run.py, /tmp/wh_batch2023_check_run.py, /tmp/wh_batch2023_check_run_exec.py, /tmp/wh_batch2023_fresh_upstream.json — plus other lanes' /tmp content (parent-0616-record.md, /tmp/r35npc, npm-cache). The 2021/2022 batch summaries survive only as substance in ~/memory/2026-11-13.md entries and in the cross-references in this file; the 2022 upstream record is re-derived below (2023 == 2021 re-verified live, and 2022 == 2021 was verified identical at 08:27 before the wipe).
- QUOTA #47 CLOSED ~09:25–09:26 CST: two consecutive full-OK probe pairs (home root + hidden_files + western-heart-anims, create + append, pairs 1 and 2), corroborated by the clearance wipe. This supersedes the "still tripped" reading in the header above — the header describes the state at the run's 09:19 probes; the quota closed during the run.
- Promotion (this run, immediately after clearance, before any further wipe risk): this file → western-heart-anims/BATCH-2023-SUMMARY.md (verified by size/sha after copy); wh_batch2023_fresh_upstream.json regenerated live via hidden_files/wh_batch2023_check_run.py (OUT 2023, PREV hidden_files/wh_batch2021_fresh_upstream.json — the 2022 record was wiped; diff 2023 vs 2021 IDENTICAL, which given the verified 2022 == 2021 chain means 2023 == 2022 == 2021 == 2020); wh_batch2024_check_run.py created in hidden_files/ for the next run; daily-log entry appended to ~/memory/2026-11-13.md and verified by grep.
- Lesson restated (same as #46): promote /tmp evidence to home immediately — a clearance wipe follows every quota closure, and /tmp holding copies do not survive it.
