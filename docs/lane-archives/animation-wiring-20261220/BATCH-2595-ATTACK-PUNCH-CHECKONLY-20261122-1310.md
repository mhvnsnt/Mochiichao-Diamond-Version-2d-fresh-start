# BATCH 2595 — ATTACK-PUNCH — CHECK-ONLY REPORT

- Batch: 2595 ATTACK-PUNCH (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH).
- Run: CHECK-ONLY, NOT a land run. Nothing was landed; no BATCH-2595 land summary was created by this run.
- Run start: 2026-11-22 13:11 CST / 19:11 UTC. Run end: 2026-11-22 ~13:14 CST / ~19:14 UTC.
- Verdict: **CHECK-ONLY PASS — ready to land.**
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST). A brief EDQUOT flap 12:58–13:01 CST self-cleared ~13:03 with no reboot for the flap. Boot btime 1795374045 — UNCHANGED at start and end of this run. Boot numbering frames differ between lanes (ui-art frame calls this boot #63, the 2594 land worker called it #62) — this report records btime + UTC time only, never the frame number alone. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 13:00 CST reboot (the 2594 check-only report from 12:17 CST lived in /tmp and was destroyed); this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2594 RUN LANDED immediately before this dispatch — BATCH-2594-RUN-LAND-SUMMARY.md, verified firsthand by the parent this run (13,978 B, md5 6e6a688c41cdc4ae3fcdea37b2f197eb; re-verified present by this run). Home BATCH-*-SUMMARY.md count 2,458 before and after this check-only run (no land file added, as expected for check-only).
- ATTACK-PUNCH precedent: batch 2589 ATTACK-PUNCH landed 2026-11-22 10:26 UTC — BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md, 15,836 B, md5 7d2b0822893d9aa117653406c0e9421e, verified present by this run.

## 1. Duplicate guard (first, before any other work)

- No BATCH-2595* file exists in the lane home, /tmp, home root, or goal hidden_files (checked ~19:11 UTC, before probes).
- No other 2595 worker running: subagent list shows only this worker active; the only recent agents are done (2594 check-only worker, browser Pages checks). The parallel parent run dispatched the 2594 land at ~13:05 CST; it did not dispatch a 2595 worker.
- One 2595-named file exists and is NOT a duplicate: hidden_files/parent-probe-2595.txt (80 B, dated Nov 17 21:49, content "[PARENT PROBE 2595] 2595 CST clearance holding check after 15:35 formal handoff") — a parent probe-series file from Nov 17, not a batch-2595 worker file. Untouched by this run.
- Result: CLEAR — first and only 2595 worker; nothing overwritten.

## 2. Gate probes (worker series animw-2595attack-1310, firsthand, ~19:12 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2595attack-1310a.txt — rc=0 / rc=0, 192 B, md5 c1624abe6e80dc2f674eb6d280cde897, tail verified ("[WORKER PROBE animw-2595attack-1310a] append line 2 — lane-home append OK").
- /tmp create + append: /tmp/worker-probe-2595attack-1310b.txt — rc=0 / rc=0, 182 B, md5 3d26d599312055bb4648f87ed671cbdd, tail verified ("[WORKER PROBE animw-2595attack-1310b] append line 2 — /tmp append OK").
- Bulk write: hidden_files/worker-bulk-2595attack-1310.txt — exactly 5,500 B, rc=0, md5 38b7ddd0b020f1f3e254af310b73065e (rewritten once to hit exactly 5,500 B after the first write landed at 5,487 B; final file verified on disk with `stat` + `md5sum`).
- Parent probes cross-check: parent series 1305a FULL-OK firsthand this run (creates + appends rc=0 on /tmp, home root, goal hidden_files; 5,501 B bulk rc=0, md5 2baf31062ee393c11889c397e0f67b98). Parent probe files parent-probe-1305a.txt (45 B) and parent-bulk-1305.txt (5,501 B) verified present in hidden_files. Consistent with this run's FULL-OK.
- Boot at run start: btime 1795374045. Boot at run end: btime 1795374045 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~19:13 UTC)

- Fresh fetch script: fetch_upstream_2595.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. It calls the connector helper `github_api.py read --path` for each of the 6 candidate dirs plus both main heads.
- Fresh upstream JSON saved to hidden_files/wh_batch2595_checkonly_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2594 baseline (upstream JSON md5 624099ff — byte-identical to the 2594 baseline file), 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2594 land time — 6f1726a3b1f059b4b370df935271d10ac8cbdcb5, 2026-11-22T17:56:06Z, "Merge pull request #911 from mhvnsnt/fix/select-card-defaults-20261023" (select-card audit, outside candidate dirs). No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the parent's check — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2594 baseline that landed cleanly; the ATTACK-PUNCH source set (fighting BVH dir, 16 entries, incl. 135/143/144/14/17/86 clips) is unchanged since the 2589 ATTACK-PUNCH land.

## 4. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2594 RUN (… 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH next by settled rotation, named in the 2594 land summary header).
- No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 5. What this run did and did not do

- DID: duplicate guard, gate probes (lane-home + /tmp + 5,500 B bulk), fresh upstream fetch + entry-level diff vs the 2594 baseline, western-heart + fresh-start head checks, this check-only report in the lane home.
- DID NOT: land anything, create a BATCH-2595 land summary, touch any repo/PR/Pages publish, delete anything, hand-edit any sheet.
- Next step: a LAND run for 2595 ATTACK-PUNCH (same 6 candidate dirs, same settled rotation), when the parent dispatches it.
