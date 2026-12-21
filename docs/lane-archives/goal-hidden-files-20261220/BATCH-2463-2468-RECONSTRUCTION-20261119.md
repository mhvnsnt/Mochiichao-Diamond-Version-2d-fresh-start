# BATCHES 2463–2468 RECONSTRUCTION — 2026-11-19 (re-landed after clearance)

RECONSTRUCTION, written 2026-11-19 ~02:36 CST after event-32 clearance (reboot #28).
The original /tmp records (BATCH-2463-SUMMARY.md through BATCH-2468-SUMMARY.md,
run logs, upstream JSONs, daily-log stagings) were destroyed in the reboot-#28
/tmp wipe. This file reconstructs their substance from the parent's firsthand
reads of each /tmp summary (all six read before the wipe), the parent's main-chat
posts, and the goal timeline entries (goal_update_09c3b88c89de, goal_update_0691f55a57ff,
goal_update_910a9eba75ad, goal_update_fa33984a00a9, goal_update_2f7a4413a6b1,
goal_update_e17e81101216). It is a reconstruction, not a verbatim copy.
Chain: 2463=436th, 2464=437th, 2465=438th, 2466=439th, 2467=440th, 2468=441st
consecutive; home-landed stays 412th (2462 DANCE) throughout — all six ran
/tmp-only during the event-32 block and never landed on home before the wipe.

## BATCH 2463 GUARD PASS — ~01:27–01:31 CST (scheduled 01:27:10 run), /tmp-only

- Collapse event 32 holding (onset (01:25, ~01:26] per parent adjudication; the
  2463 summary itself used the batch lane's "event 33" label with onset
  (01:18, ~01:28], later refuted — see 2468 correction below). First fails
  ~01:27–01:28: py_compile of the pre-authored 2463 script failed Errno 122
  writing hidden_files/__pycache__/; gate probes 2463a/b FULL-FAIL both paths
  (create rc=1 EDQUOT, files not created). Last good: 2462 gate probes FULL-OK
  ~01:17 + BATCH-2462-SUMMARY.md landed 07:18 UTC (01:18 CST). Boot #27
  (Nov 19 06:29 UTC), uptime ~58 min. Disk 37G free / 76% — quota, not disk-full.
  Event-31 clearance held ~58 min (~00:31 → ~01:28).
- Check-only no-op on content. Upstream md5 81dbbd3cfd32687a2368223b52f7932b
  identical vs 2462; ALL 6 dirs identical (13/16/11/15/2/5 entries).
  436th consecutive; home-landed stays 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path/preview; pending 4.
- Loader check PASS firsthand (bun wh_batch2463_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check GUARD PASS firsthand: previews/b2-guard-1317-3236.png
  (md5 572dbcce, 343,278 B) — stick-figure render, feet planted in a wide
  fighting stance, both forearms up in front of face/chest, torso upright —
  a guard hold, not idle/walk/run/punch/dance/sit. Matches manifest notes
  (CMU 13_17 trim 3176-3296, frame 3236).
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]; Pages API 404 (not enabled).
- Live Pages: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce — same 404 page).
  Western-heart HTTP 200/200 (303 B, md5 3e632cda; /game/ 39,921 B, md5 a63ea59c).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2463_fresh_upstream.json
  (8,196 B), BATCH-2463-SUMMARY.md, run-log-20261119-0127.md,
  wh_batch2464_check_run.py + wh_batch2464_loader_check.mts + gh_check_2464.py
  (pre-authored for 2464).
- Next: batch 2464, eye-check SIT (previews/sit.png).

## BATCH 2464 SIT PASS — ~01:37–01:41 CST (scheduled 01:37:10 run), /tmp-only

- Collapse event 32 still holding (the 2464 summary used the batch lane's
  "event 33" label with onset (01:18, ~01:28], later refuted). Gate probes
  2464a/b + 2464c/d FULL-FAIL both paths (create rc=1 EDQUOT, files not created,
  ~01:37–01:38; attempted first as mislabeled 2463a/b, 2463c/d — stale-number
  error, relabelled here). /tmp probe FULL-OK. Boot #27, uptime ~1:09.
  Disk 37G free / 76%. Event-31 clearance held ~58 min.
- Batch-number correction: this run (scheduled 01:37:10) is batch 2464, NOT 2463.
  Batch 2463 ran 01:27–01:31 (/tmp-only, GUARD PASS, 436th consecutive).
- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2462
  (diff fell back to the 2462 home file; 2463 upstream JSON is /tmp-only);
  ALL 6 dirs identical (13/16/11/15/2/5 entries). 437th consecutive
  (counting this /tmp-only check run, per the 2454–2457 event-32 precedent);
  home-landed STAYS 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path/preview; pending 4 (+1 batch4).
- Loader check PASS firsthand (bun /tmp/wh_batch2464_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check SIT PASS firsthand: previews/sit.png (md5 e2b5b39e, 391,031 B) —
  orange mannequin seated, hips low, thighs horizontal forward, shins vertical,
  feet on the ground plane, torso upright, arms forward resting on thighs —
  a sit, not idle/walk/run/punch/dance/guard. Same file/md5 as the 2457 SIT pass.
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set;
  Pages API 404 (not enabled).
- Live Pages: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce).
  Western-heart HTTP 200/200 (303 B; /game/ 39,921 B).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2464_fresh_upstream.json
  (8,196 B), BATCH-2464-SUMMARY.md, run-log-20261119-0137.md,
  wh_batch2465_check_run.py + wh_batch2465_loader_check.mts + gh_check_2465.py
  (pre-authored drafts for 2465).
- Next: batch 2465, eye-check WALK (previews/walk.png). If 2465 lands it is
  413th home-landed / 438th consecutive.

## BATCH 2465 WALK PASS — ~01:47–01:52 CST (scheduled 01:47:10 run), /tmp-only

- Collapse event 32 still holding (the 2465 summary used the batch lane's
  "event 33" label with onset (01:18, ~01:28], later refuted). Gate probes
  2465a/b FULL-FAIL both paths (create EDQUOT, files not created, ~01:50) —
  plus an earlier same-run pair mislabeled 2463a/b, also FULL-FAIL ~01:48
  (stale-number error, same as the 2464 run). Boot #27, uptime ~1:22.
  Disk 37G free / 76%. Event-31 clearance held ~58 min.
- Batch-number correction: this run (scheduled 01:47:10) is batch 2465, NOT 2463.
  Batch 2463 ran 01:27–01:31 (GUARD PASS) and batch 2464 ran 01:37–01:41
  (SIT PASS); both /tmp-only.
- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2462
  (diff fell back to the 2462 home file; 2463/2464 upstream JSONs are /tmp-only);
  ALL 6 dirs identical (13/16/11/15/2/5 entries). 438th consecutive;
  home-landed STAYS 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path/preview; pending 4 (+1 batch4).
- Loader check PASS firsthand (bun /tmp/wh_batch2465_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check WALK PASS firsthand: previews/walk.png
  (md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B) — orange mannequin mid-stride,
  one leg forward with foot down, other leg back with foot lifted off the ground,
  arms swinging at the sides, torso upright — a walk, not idle/run/punch/dance/
  guard/sit.
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set;
  Pages API 404 (not enabled).
- Live Pages firsthand ~01:51: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce).
  Western-heart HTTP 200/200 (303 B, md5 3e632cda; /game/ 39,921 B, md5 a63ea59c).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2465_fresh_upstream.json
  (8,196 B), BATCH-2465-SUMMARY.md, run-log-20261119-0147.md,
  daily-log-20261119-0147.md, wh_batch2466_check_run.py +
  wh_batch2466_loader_check.mts + gh_check_2466.py (pre-authored drafts for 2466).
- Next: batch 2466, eye-check IDLE (previews/idle.png). If 2466 lands it is
  413th home-landed / 439th consecutive.

## BATCH 2466 IDLE PASS — ~01:57–02:03 CST (scheduled 01:57:10 run), /tmp-only

- COLLAPSE EVENT 32 STILL HOLDING (parent adjudication [3106]/[3116]/[3117]:
  label corrected from the batch lane's "event 33" to event 32; adopted onset
  (01:25, ~01:26] — last good write parent probe [3126] FULL-OK ~01:25, first
  fails worker probes ~01:26). Gate probes 2466a/b FULL-FAIL both paths
  (create rc=1 EDQUOT, files not created, ~02:01). Boot #27, uptime ~1:32.
  Disk 37G free / 76% — quota, not disk-full. Event-31 clearance held
  ~54–56 min (~00:31 → ~01:26).
- Event-label correction: the 2463/2464/2465 summaries call this block "event 33"
  with onset (01:18, ~01:28]. Parent [3106] adjudicated it event 32, onset
  (01:25, ~01:26]; [3116]/[3117] confirmed. This summary adopts the parent label.
  The 1825 tail read firsthand this run confirms last landed append [3126] ~01:25.
- Batch-number correction: this run (scheduled 01:57:10) is batch 2466, NOT 2463.
  Batch 2463 ran 01:27–01:31 (GUARD PASS), 2464 ran 01:37–01:41 (SIT PASS),
  2465 ran 01:47–01:52 (WALK PASS) — all /tmp-only.
- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2462
  (diff fell back to the 2462 home file; 2463/2464/2465 upstream JSONs are
  /tmp-only); ALL 6 dirs identical (13/16/11/15/2/5 entries). 439th consecutive;
  home-landed STAYS 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path/preview; pending 4 (+1 batch4).
- Loader check PASS firsthand (bun /tmp/wh_batch2466_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check IDLE PASS firsthand: previews/idle.png (md5 7805f8f2, 379,394 B) —
  orange mannequin standing upright, feet planted together, arms relaxed at the
  sides, head slightly bowed — a standing idle, not walk/run/punch/dance/guard/sit.
  Matches manifest notes (Quaternius Idle_Loop, frames 0-60).
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set;
  Pages API 404 (not enabled).
- Live Pages firsthand ~02:01: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce).
  Western-heart HTTP 200/200 (303 B, md5 3e632cda; /game/ 39,921 B, md5 a63ea59c).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2466_fresh_upstream.json
  (8,196 B), BATCH-2466-SUMMARY.md, run-log-20261119-0157.md,
  wh_batch2467_check_run.py + wh_batch2467_loader_check.mts + gh_check_2467.py
  (pre-authored drafts for 2467).
- Next: batch 2467, eye-check RUN (previews/run.png). If 2467 lands it is
  413th home-landed / 440th consecutive.

## BATCH 2467 RUN PASS — ~02:07–02:12 CST (scheduled 02:07:10 run), /tmp-only

- COLLAPSE EVENT 32 STILL HOLDING (parent adjudication [3106]/[3116]/[3117]/[3118]:
  NOT a new event; the batch lane's "event 33" label was corrected to event 32;
  adopted onset (01:25, ~01:26] — last good write parent probe [3126] FULL-OK
  ~01:25, first fails worker probes ~01:26). Gate probes 2467a/b FULL-FAIL both
  pairs, both paths (create rc=1 EDQUOT, files not created, ~02:10). Boot #27,
  uptime ~1:41. Disk 37G free / 76% — quota, not disk-full. Block ~44 min in
  at end of this run.
- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2462
  (diff fell back to the 2462 home file; 2463–2466 upstream JSONs are /tmp-only);
  ALL 6 dirs identical (13/16/11/15/2/5 entries). 440th consecutive;
  home-landed STAYS 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path/preview; pending 4 (+1 batch4).
- Loader check PASS firsthand (bun /tmp/wh_batch2467_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check RUN PASS firsthand: previews/run.png (md5 448f38ba, 375,270 B) —
  orange mannequin leaning forward in a running stride, one leg extended forward
  with foot down, other leg trailing back with foot lifted, arms bent and pumping
  at the sides, torso pitched forward — a run, not idle/walk/punch/dance/guard/sit.
  (The RUN alternative file, also used by the 2446 pass.)
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set;
  Pages API 404 (not enabled).
- Live Pages firsthand ~02:11: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce).
  Western-heart HTTP 200/200 (303 B, md5 3e632cda; /game/ 39,921 B, md5 a63ea59c).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2467_fresh_upstream.json
  (8,196 B), BATCH-2467-SUMMARY.md, run-log-20261119-0207.md,
  wh_batch2468_check_run.py + wh_batch2468_loader_check.mts + gh_check_2468.py
  (pre-authored drafts for 2468).
- Next: batch 2468, eye-check ATTACK-PUNCH (previews/attack-punch.png).
  If 2468 lands it is 413th home-landed / 441st consecutive.

## BATCH 2468 ATTACK-PUNCH PASS — ~02:17–02:24 CST (scheduled 02:17:10 run), /tmp-only

- COLLAPSE EVENT 32 STILL HOLDING (parent adjudication
  [3106]/[3116]/[3117]/[3118]/[3123]; adopted onset (01:25, ~01:26] CST —
  last good write parent probe [3126] FULL-OK ~01:25, first fails worker probes
  ~01:26). Gate probes 2468a/b FULL-FAIL both paths firsthand (create rc=1
  EDQUOT, files not created, ~02:22); two earlier same-run pairs mislabeled
  2463a/b and 2464a/b, also FULL-FAIL ~02:18 (stale-label error; relabelled
  2468c/d and 2468e/f — no files created). Boot #27, uptime ~1:52.
  Disk 37G free / 76%. Event-31 clearance held ~54–57 min (~00:31 → ~01:26).
- CORRECTION — "EVENT 33" REFUTED (firsthand this run): ui-art-probe-0148a.txt
  content reads "ui-art probe 0148a 2026-11-18 01:48 CST" + append line (66 B) —
  the file is from NOV 18, not Nov 19; its mtime Nov 19 07:58:45 UTC is a
  failed-append mtime bump (the documented mtime trap), not a landed write.
  The 02:05 autonomous-continue run's "last good write 01:58:45 / event 33
  onset (01:58, ~02:05]" is therefore wrong, as is the 01:50 run's "event 33 /
  first fails ~01:50–01:51" (detection time, not onset). Parent probes 3127–3143
  FULL-FAIL continuously; parent note [3123] (~02:14) adjudicated the same
  errors in the 02:10-run handoff and executed deletion #120 of the erroneous
  event-33 goal entry. The block never cleared; there is no event 33.
- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2462
  (diff fell back to the 2462 home file; 2463–2467 upstream JSONs are /tmp-only);
  ALL 6 dirs identical (13/16/11/15/2/5 entries). 441st consecutive;
  home-landed STAYS 412th (2462).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205,
  0 missing staged_path, 0 missing preview; pending_not_wired 4, batch4_not_wired 1.
- Loader check PASS firsthand (bun /tmp/wh_batch2468_loader_check.mts, EXIT 0):
  same resolutions, vocab 83; intro/attack-kick null; Pistol_Shoot/A_TPose
  pending reasons unchanged.
- Eye-check ATTACK-PUNCH PASS firsthand: previews/attack-punch.png
  (md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B) — stick-figure render, one arm
  extended forward in a punch, other arm held back near the torso, legs in a
  staggered fighting stance with weight forward — a punch, not idle/walk/run/
  dance/guard/sit. Matches manifest notes (Quaternius Punch_Jab, fists up in
  boxing guard, one fist forward).
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set;
  Pages API 404 (not enabled).
- Live Pages firsthand ~02:23: fresh-start still HTTP 404 (9,115 B, md5 1eb970ce).
  Western-heart HTTP 200/200 (303 B, md5 3e632cda; /game/ 39,921 B, md5 a63ea59c).
- No push, no PR, no merge this run. Pages rebuild still on hold.
- Records /tmp-only (destroyed in reboot-#28 wipe): wh_batch2468_fresh_upstream.json
  (8,196 B), BATCH-2468-SUMMARY.md, run-log-20261119-0217.md,
  daily-log-20261119-0217.md, wh_batch2469_check_run.py (py_compile OK, PREV head
  2468, docstring corrected — eye-check DANCE, 413th/442nd, event 32 per [3106])
  + wh_batch2469_loader_check.mts + gh_check_2469.py (pre-authored drafts for 2469).
- Next: batch 2469, eye-check DANCE (previews/b2-dance-lambada-36.png).
  If 2469 lands it is 413th home-landed / 442nd consecutive.

## EVENT 32 CLEARANCE (for the record)

- Onset (01:25, ~01:26] Nov 19. Cleared ~02:31–02:34 Nov 19 via VM reboot #28
  (boot Nov 19 08:31 UTC). Block ~1h05m. Event-31 clearance held ~55 min.
- Clearance gate met firsthand by the parent: probes 2285 + 2290 both FULL-OK
  on all three paths (hidden_files create, 1825 append, home-root create,
  content verified) + 5,497 B bulk write landed. Lane-parent probes [3148]/[3149]
  also landed ~02:34–02:35. Goal entry goal_update_a4e5619dd86a.
- The 2469 DANCE scripts were pre-authored in /tmp and destroyed in the
  reboot-#28 wipe; they must be re-authored on home before dispatch.
