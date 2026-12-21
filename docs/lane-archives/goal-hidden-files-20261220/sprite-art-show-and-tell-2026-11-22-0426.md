# Sprite Art show-and-tell — 04:26 CST run (scheduled 04:26:32)

## NEW since the 04:16 run: TWO landings (2588 RUN, 2589 ATTACK-PUNCH)

Watermark was the 04:16 run (2580–2586 reported, home count 2,450). 2587 WALK
landed 04:19 CST and was already delivered to this lane chat by the parent
(assistant message seq 201149, 10:20:52 UTC) — NOT re-reported here. 2588 and
2589 are first reported here. Each land file verified firsthand this run
(size + md5 + verdict + loader + eye-check):

| Batch | Land file | Size | md5 | Eye-check (per land file) | Loader (per land file) |
|---|---|---|---|---|---|
| 2588 RUN | BATCH-2588-RUN-LAND-SUMMARY.md | 13,965 B | 9c78dbac54d09863c41d095cc5d228da | 2/2 | run => quat-run, Sprint_Loop, frames 0-16, previews/run.png |
| 2589 ATTACK-PUNCH | BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md | 15,836 B | 7d2b0822893d9aa117653406c0e9421e | 10/10 | attack-punch => quat-attack-punch, Punch_Jab, frames 0-20, previews/attack-punch-quaternius.png |

Home BATCH-*-SUMMARY.md count 2,450 -> **2,453**. All in
`~/workspace/mochiichao-work/western-heart-anims/`. Upstream fresh JSON md5
`624099ff` unchanged (2589 land file §2, all 6 dirs identical); western-heart
head 9f65d26a unchanged; manifest md5 `a0ae2efd` unchanged since 2541;
staging 58 files / 115,629,453 B, clips 127, previews 205.

### Lead eye previews verified firsthand this run (not md5-only)
- `previews/run.png` (2588 RUN lead) — md5 `448f38ba530accb837cbf80d920beece`,
  375,270 B — matches the 2588 land file. Viewed: orange mannequin in a
  forward-leaning sprint stride, one leg extended forward, one back. Unmistakably
  a run, not a walk. PASS.
- `previews/attack-punch-quaternius.png` (2589 ATTACK-PUNCH lead) — md5
  `9060908c6e8981d004c52834b6462d5e`, 378,725 B — matches the 2589 land file.
  Viewed: orange mannequin, fists up in a boxing guard, one fist forward.
  Unmistakably punch-ready. PASS.

### Collapse / clearance
- Boot btime 1795341058 (Nov 22 09:50:58 UTC, reboot #60) unchanged, verified
  firsthand via /proc/stat this run; no new collapse. Disk 76% / 37G free.
  2589 worker gate probes FULL-OK all four paths + 5,500 B bulk md5 23350b3e.

## No new sprite-art progress (unchanged since 04:16)
- Bake unchanged: PNG 534, JSON 375; renders-v2 44 (22 Dorowani + 22 Gabu);
  sheets-rigged Dorowani 27/27, Gabu 31/31; v2-proof 67 files. No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). No "2589" record in the sprite-art lane log (grep 0,
  explicit).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via
  API this run (gh_check_showtell_0426_20261122.out.json). Open PRs 14,
  unchanged: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 + gh-pages branch
  404 (standing blocker).

## Workers
- 2589 ATTACK-PUNCH worker was still listed running when this check ran, but
  its land file was already on disk and verified firsthand above; its result
  handoff had not arrived in this run. Do NOT spawn — the work is done.
- 2590 DANCE is next per the settled rotation (2589 land file §9). No 2590
  worker exists yet and no 2590 land file exists — it is brand-new (0 runs
  without progress), so the 2+ run spawn rule does not trigger. The dispatch
  belongs to the autonomous-continue parent, not this check.

## Frame note (not adjudicated here)
- The lane chat already carries a parent-delivered label frame claiming the
  2586/2587 files land different slots by action and that 2576 IDLE is owed;
  the 2589 land file carries the consecutive-chain frame (next 2590 DANCE) and
  notes a MEMORY-frame owed slot (2566 AP). This check reports firsthand facts
  only (files landed, sizes, md5s, loader, eye-checks) and leaves slot-label
  adjudication to the parent.

## Delivery
- Two lane-chat messages sent this run to the "Mochiichao – Sprite Art" chat
  (e982873e-de97-4499-a7d0-597f8019178d), one per landed batch (2588 RUN,
  2589 ATTACK-PUNCH), each with its lead preview image to show, per the body
  (one message per result batch).
- Need from Mars unchanged: PR #428 + #429 decisions.
