# Sprite Art show-and-tell — 05:56 CST run (scheduled 05:56:32)

## NEW since the 04:26 run: ONE landing (2590 DANCE) + collapse cleared by reboot #61

Watermark was the 04:26 run (2588 + 2589 reported, home count 2,453).
2590 DANCE landed 04:28 CST and is first reported here. Verified firsthand
this run (land file read in full + lead preview viewed + md5s checked):

| Batch | Land file | Size | md5 | Eye-check (per land file) | Loader (per land file) |
|---|---|---|---|---|---|
| 2590 DANCE | BATCH-2590-DANCE-LAND-SUMMARY.md | 15,095 B | b557abca9751562d04fafd8f92a173cb | 5/5 | dance => cmu-dance-lambada, cmu_55_02_lambada_loop, frames 1-72, preview 36 |

Home BATCH-*-SUMMARY.md count 2,453 -> **2,454**. Upstream fresh JSON md5
`624099ff` unchanged (2590 land file §2, all 6 dirs identical); western-heart
head 9f65d26a unchanged; manifest md5 `a0ae2efd` unchanged since 2541;
staging 58 files / 115,629,453 B, clips 127, previews 205.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/b2-dance-lambada-36.png` — md5 `8605a798974b15b0f1d8233aeb517660`,
  337,824 B — matches the 2590 land file. Viewed: grey FK stick figure
  mid-dance, one arm raised high overhead, other arm out to the side, legs
  in a crossed stepping pose. A clear lambada step. PASS.

### Collapse / clearance
- The write collapse that blocked the first 2591 GUARD attempt (worker
  a08392dd: gate probes FULL-FAIL ~10:30-10:31 UTC, EDQUOT; onset
  (10:21, 10:31] UTC per the 05:35 check) ENDED via VM reboot #61:
  btime 1795348314 = 2026-11-22 11:51:54 UTC / 05:51:54 CST (was
  1795341058, reboot #60, at the 04:26 run).
- My gate probes sa0556a FULL-OK this run: hidden_files + /tmp creates +
  appends rc=0, tails verified; 5,500 B bulk
  hidden_files/sprite-art-bulk-0556.txt md5 aea41365 ('B' fill).
  Writes healthy after reboot #61. Disk 76% / 37G free; /tmp 1%.
- /tmp was wiped by the reboot (expected); lane-home staging survived.

## No new sprite-art progress (unchanged since 04:26)
- Bake unchanged: PNG 534, JSON 375, rigged PNG 206; webp 170 (2d-sheets) /
  250 (sprite-art dir); v2-proof 67 files (66 png + 1 non-png).
  sheets-rigged Dorowani 27/27, Gabu 31/31 carried. No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). No "2590" record in the sprite-art lane log (grep 0
  in the 2590 land file §6, explicit).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via
  API this run (gh_check_0556_20261122.out.json). Open PRs 14,
  unchanged: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 + gh-pages branch
  404 (standing blocker).

## Workers
- 2591 GUARD re-dispatch is RUNNING right now (agent 054fa4ff, created
  11:56:58 UTC, active 0s ago at check; its files wh_batch2591_check_run.py,
  wh_batch2591_land_loader_check.mts/.log, animw-2591a.txt timestamped
  11:57 UTC). No BATCH-2591 land file yet. Do NOT spawn — the work is in
  flight. Next per rotation after 2591: 2592 SIT.
- Prior 2591 attempt (agent a08392dd) ended BLOCKED by the collapse — no land,
  superseded by this re-dispatch, not a duplicate.

## Frame note (not adjudicated here)
- The 2590 land file carries the consecutive-chain frame (next 2591 GUARD)
  and notes the MEMORY-frame owed slot (2566 AP) is NOT followed by the
  dispatch. This check reports firsthand facts only and leaves slot-label
  adjudication to the parent.

## Delivery
- One lane-chat message sent this run to the "Mochiichao – Sprite Art" chat
  (e982873e-de97-4499-a7d0-597f8019178d), submission 17012c19, for 2590 DANCE
  with its lead preview image, plus the reboot-#61 clearance note.
- Need from Mars unchanged: PR #428 + #429 decisions.
