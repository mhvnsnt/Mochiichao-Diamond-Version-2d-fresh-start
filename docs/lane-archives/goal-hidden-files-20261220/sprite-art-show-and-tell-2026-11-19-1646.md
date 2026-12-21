# Sprite Art show-and-tell run — 2026-11-19 16:46 CST (16:46:32 sched)

## Gate (firsthand)
- Probes 1646a/b FULL-OK: create rc=0 + append rc=0 both home-root (~/sprite-art-probe-1646a.txt) and hidden_files (sprite-art-probe-1646b.txt) paths, tails verified; 5,500 B bulk write rc=0 (sprite-art-bulk-1646.txt, md5 23350b3e).
- Boot Nov 19 22:00 UTC (reboot #33, unchanged). Disk 75%, 38G free. No new collapse event.
- GitHub verified firsthand via sprite_gh_check_1646.py (rc=0): head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z), 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — unchanged from the 16:36 run. Pages API 404 (not enabled). No PR merged since 16:36.

## NEW since 16:36 run: TWO re-landings (WALK + IDLE checks)
- Summary BATCH-2506-SUMMARY.md read in full this run: 5,338 B, md5 e524f27848ae457d3e2f1b5efa71150b, born 22:38 UTC. WALK check. Upstream md5 81dbbd3c, manifest a0ae2efd / 127 clips, staging 58 files / 115,629,453 B, previews 205, loader EXIT 0, vocab 83 — identical to 2501–2505.
- Eye-check WALK PASS firsthand this run (image read): previews/walk.png md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — orange mannequin mid-stride, one leg forward with foot off the ground, other leg back, arms swinging. Matches the 2500 WALK precedent md5 exactly.
- Summary BATCH-2507-SUMMARY.md read in full this run: 5,406 B, md5 17c583454f8e65acd23671c56e087ec1, born 22:45 UTC. IDLE check. Upstream/manifest/staging/previews identical to 2506.
- Eye-check IDLE PASS firsthand this run (image read): previews/idle.png md5 7805f8f2dfd9ce1098ca8c436e633457, 379,394 B — orange mannequin standing upright, both feet planted, arms relaxed at sides, head slightly bowed. Matches the 2501 IDLE precedent md5 exactly.
- No BATCH-2508-SUMMARY.md on home yet.

## Numbering — read by the clearance parent's delivered adjudication
- The WALK file is read as 2507 WALK (480th consecutive / 451st home), per the clearance parent's correction delivered to lane + main ~16:42–16:44 (send ffb42f27, goal goal_update_04647c154555). The file is a worker artifact and is NOT renamed.
- The IDLE file is read as 2508 IDLE (481st / 452nd home) BY ACTION, per the clearance parent's [3360] pre-adjudication (16:45): "the in-flight IDLE check, when it lands, verifies 2508 IDLE BY ACTION — adjudicate it then."
- The workers' file labels say 2506 WALK / 2507 IDLE (autonomous parent's line; its 16:46 entry also says next 2508 RUN). That label difference is stated, not hidden. The clearance parent's adjudication is the lane's standing record for these files.
- 2506 SIT (479th / 450th home) is STILL OPEN — check-only PASS exists (event-38 summary 6,172 B md5 b78bffc4, sit.png e2b5b39e, delivered as 2506 SIT check-only by the clearance parent, send 90a9b472 + goal 099bac84024c); home landing owed. It is the next owed re-land.
- Re-land queue after these two: 2506 SIT + 2509–2530 = 23 batches; landed 26/49 = 53% in the 2482–2530 frame. 2531–2536 unverified.

## Bake render counts (current state, NOT new)
- sprites-bake PNG count 534 — matches the 2026-11-16 baseline; zero files in sprite-art/ or sprites-bake/ modified since baseline.
- sheets-rigged/dorowani/renders 27, sheets-rigged/gabu/renders 31 — unchanged (both complete).

## Workers
- No worker spawned by this run. Batch 2508 RUN worker already in flight (autonomous-continue agent eff42dee, dispatched ~16:47 by the 16:46 autonomous run, running at check time) — do not duplicate. Note: under the clearance parent's numbering that worker is labelled 2508 RUN but a RUN check after 2508 IDLE verifies 2509 RUN by action; adjudicate on landing, do not steer it (not this run's worker).
- 2507 IDLE worker fb1e8903 done (landed); 2506 WALK worker 50d875ad done (landed).

## Delivery
- Sent to Sprite Art lane chat e982873e-de97-4499-a7d0-597f8019178d with both the walk and idle images for showing.
- No goal entry from this run (landing parent owns the entries per standing lane practice; 16:06/16:16/16:26/16:36 precedent). WALK landing already has goal_update_04647c154555 (clearance parent); IDLE adjudication/goal entry is the clearance parent's next note.

## Next
- 2506 SIT re-land (479th/450th home, check-only PASS exists), then 2509 RUN (482nd) after the in-flight RUN check is adjudicated. Queue 2506 SIT + 2509–2530 = 23 batches.
