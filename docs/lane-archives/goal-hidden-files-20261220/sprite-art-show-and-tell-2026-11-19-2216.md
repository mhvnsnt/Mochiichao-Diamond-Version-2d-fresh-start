# Sprite Art show-and-tell run — 2026-11-19 ~22:16–22:19 CST

## Batch 2516 RUN — LANDED, verified firsthand this run

- Summary: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2516-SUMMARY.md`, 5,431 B, md5 `47cc6576fc5122d72431f142249d8bb2` (matches the worker's report exactly).
- 2516 = RUN, **460th home-landed / 489th consecutive**. Run ~22:09–22:11 CST, re-run + land after event-41 clearance.
- Eye-check preview verified firsthand this run: `~/workspace/mochiichao-work/western-heart-anims/previews/run.png`, md5 `448f38ba530accb837cbf80d920beece`, 375,270 B, 640x640 RGBA.
- Loader: `run` → `quat-run`, clip `Sprint_Loop`, frames 0–16, `verified-direct-preview`.

## Batch 2517 DANCE — LANDED, verified firsthand this run

- Summary: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2517-SUMMARY.md`, 5,881 B, md5 `4eb95a6f97875e474f4a8c6ca12b42c5` (matches the worker's report exactly).
- 2517 = DANCE, **461st home-landed / 490th consecutive**. Run ~22:15–22:17 CST, re-run + land after event-41 clearance.
- Eye-check preview verified firsthand this run: `~/workspace/mochiichao-work/western-heart-anims/previews/b2-dance-lambada-36.png`, md5 `8605a798974b15b0f1d8233aeb517660`, 337,824 B, 640x640 RGBA — identical md5 to the event-41 check-only DANCE record.
- Loader: `dance` → `cmu-dance-lambada`, clip `cmu_55_02_lambada_loop`, frames 1–72 (preview 36), `verified-direct-preview`. NOTE: no `previews/dance.png` exists; the loader-named preview is `b2-dance-lambada-36.png`.
- Upstream / manifest / staging / previews identical to 2516: upstream md5 `81dbbd3c`, manifest `a0ae2efd` / 127 clips, staging 58 files / 115,629,453 B, previews 205. No bake/render count change.

## LABEL CONFLICT — flagged, not re-litigated

- The landed record is 2517 DANCE (this is what the file says, what the worker landed, and what the preview md5 corroborates).
- The daily log 22:15 entry (this parent's frame) adjudicates 2517 = ATTACK-PUNCH, then 2518 DANCE, and says not to land 2517 under the DANCE label on that authority. That adjudication did not stop the parallel parent's DANCE dispatch, which has now landed.
- The dispute is about the rotation label, not the render content: the preview unambiguously shows a dance pose and its md5 matches the event-41 DANCE check-only record. The 2517 summary states its next batch as 2518 GUARD per BATCH-2509 line 79; the other frame's next would be 2518 DANCE. Dispatch of 2518 belongs to the autonomous-continue / parallel parent — no spawn from this run.
- CORRECTION carried: the "2531–2536 remain UNVERIFIED" line in both landed summaries is wrong in this parent's record — 2531 ATTACK-PUNCH, 2532 DANCE, 2533 GUARD, 2534 SIT, 2535 WALK, 2536 IDLE were each verified firsthand and delivered during event 41; only their /tmp summaries were destroyed by the reboot #36 /tmp wipe, so their home landings still require re-runs. Verified, not unverified.

## Clearance — still holding

- Gate met firsthand by this run: probes 2217a (home-root) + 2217b (hidden_files) FULL-OK — creates rc=0 both paths, appends rc=0, tails verified — plus 5,500 B bulk write rc=0 (`hidden_files/showtell-bulk-2217.txt`, md5 `23350b3e`).
- Boot still Nov 20 04:01 UTC (reboot #36). No new collapse (count stays 41). Worker probes 2215a/b FULL-OK ~22:15 corroborate.

## Repo / Pages — unchanged

- Live main head verified firsthand via `gh_check_2217.py` (rc=0): `76adf22d`, PR #427 merge, 2026-11-13T16:43:40Z. 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. No merges since 2026-11-13. Pages API 404 (not enabled); live site still HTTP 404 per the 2517 worker's check ~22:15.
- PR #428 still open and unmerged — Mars's call (confirm-or-deny), carried in every batch post since ~14:32.

## Queue / chain

- Re-land queue after these landings: 2518–2540 = 23 batches. Chain 2482–2540 = 59 batches, landed 36/59 = 61%.
- No re-land worker running at check time (subagent list: all recent done, none active). Dispatch owned by autonomous-continue / parallel parent — NO spawn from this run: the queue advanced this run (two landings), so it is not stalled 2+ runs.

## Probe files left by this run (evidence)

- `~/showtell-probe-2217a.txt`, `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/showtell-probe-2217b.txt`, `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/showtell-bulk-2217.txt` (5,500 B).
