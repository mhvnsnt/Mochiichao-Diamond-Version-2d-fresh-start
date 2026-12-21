# Sprite Art show-and-tell — 20:06 CST run (scheduled 20:06:32)

## NEW: Batch 2514 WALK landed 20:07 CST — delivered to lane

- **Summary (verified firsthand):** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2514-SUMMARY.md` — 4,946 B, md5 `9db6f4ebad7ed219562342184ce44e9b`, born 2026-11-20 02:07:37 UTC, read head + tail complete. Header: 2514 WALK, **458th home-landed / 487th consecutive**. Full re-run + land post event-40 clearance (event-40 check-only /tmp record 8,009 B md5 `6b3a0f21` destroyed by reboot #35 /tmp wipe).
- **Walk preview (eye-checked firsthand, this run):** `western-heart-anims/previews/walk.png` — md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B, 640x640 RGBA. Orange/gold mannequin, three-quarter front view, mid-stride: one leg forward with foot off the ground plane, one leg trailing back, arms relaxed at sides, torso upright, head forward. Unambiguously walking — not idle/run/sit/guard/dance/attack-punch. Shown first in the lane delivery.
- **Loader (per summary, step 5):** walk → `quat-walk`, clip `Walk_Loop`, frames 0–32, `verified-direct-preview`, vocab 83, bun EXIT 0. Upstream md5 `81dbbd3c` identical to 2513; manifest 127 clips; staging 58 files / 115,629,453 B; previews 205; 0 missing.
- **Worker (autonomous-continue, agent 7f349ee0) DONE:** final response confirms the same landing (4,946 B, md5 `9db6f4eb...`, 458th/487th); seen by this run. Worker gate 2005a/b FULL-OK + 5,500 B bulk rc=0 (md5 `337a07b2`, verified firsthand this run: bulk file + both probe files read back with create + append lines).
- **Lane delivery:** sent to Sprite Art chat e982873e, submission `c7d45095-3316-4101-bb3c-d104db5e31e7`, walk image first.

## Gate — HOLDING post event-40 clearance

- My probes 2006a/b/c FULL-OK ~20:10 CST (creates + appends rc=0, home-root + hidden_files, tails verified). Boot still Nov 20 02:02 UTC (reboot #35). Disk 38G free / 75%. No EDQUOT. /tmp count 4 (post-wipe).
- Lane parent corroboration (MEMORY.md event-40 entry, written ~20:12): parent probes 2011a/b + 2012a/b FULL-OK ~20:11–20:12 + 5,500 B bulk rc=0; cites this run's 2006a/b/c FULL-OK; clearance DELIVERED to lane ~20:12 with batch 2514 home-landed.

## Repo / bake — unchanged

- GitHub API firsthand (`sprite_art_check_20261119_2006.py`, output `.out.json`): head `76adf22da68cbbcc081406d88465a8e1ec7d85aa` (PR #427 merge, 2026-11-13T16:43:40Z), 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428], PR #408/#409 still merged (same SHAs). No merges since #427.
- Bake: 534 PNG / 375 JSON in `sprites-bake/`, 206 rigged PNG, webp 250, v2-proof 67, renders-v2 22/22, sheets-rigged 27/31 — all unchanged. Zero sprite-art/sprites-bake files modified since the Nov-16 23:46 baseline and since the 18:36 run. Lane-log / CHECKPOINT-V2-VERIFICATION / CHECKPOINT-COORDINATOR mtimes unchanged.
- Pages still 404 (per 2511 summary step 7 + browser checks 19:32/19:54; no fresh browser task this run). PR #428 still open, Mars's call.
- Script-note: the 2006 check script's sheets-rigged path was wrong (`sprites-bake/<c>/renders` → MISSING); corrected in the out.json by direct `ls` (27/31). Fix the path in the next script copy.

## Numbering flag — carried, then settled by the lane parent after delivery

- My lane delivery flagged it open: the main-parent frame counts this slot as already landed via the BATCH-2513 file; reported as filed (2514 WALK, 458th/487th), dispute open, not re-litigated.
- Lane parent's MEMORY.md event-40 entry (written after my delivery) REJECTS the "2514 already landed" framing: the 19:51 animation run's full-workspace search found NO BATCH-2514 summary on home; the 2514 home landing is the first; settled re-land queue was 2514–2530 = 17 batches. The flag is therefore settled in the lane frame. No re-send needed — the delivery was hedged as filed + dispute open.

## Listing anomaly — recorded, no impact

- Two `ls` outputs this run (first exec grep ~20:06, backgrounded find-ls ~20:07) listed `sprite_art_check_20261119_2116`–`2346` .py/.out.json files; direct `stat`/`ls -la`/`find` at ~20:08 and ~20:13 say they do NOT exist (`ls | grep '20261119_21\|20261119_22'` empty; `ls | grep -c sprite_art_check` = 178). Ground truth adopted: absent. Possibly a stale listing replay or pre-staged scripts cleaned by a concurrent parent. No impact: the 1606/1826/2006 check records all exist and agree; nothing was adopted from the phantom names.

## In flight — no worker spawned

- No worker running at end of this run (2514 worker done). 2515 IDLE dispatch is the autonomous-continue parent's (parallel parent owns dispatch). No worker spawned here — not a 2+ run stall (2514 landed this run).
- No goal timeline entry (landing parent owns entries per lane practice).

## Next

- 2515 IDLE landing (459th/488th if it lands); re-land queue 2515–2530 = 16 batches; 2531–2536 still UNVERIFIED.
