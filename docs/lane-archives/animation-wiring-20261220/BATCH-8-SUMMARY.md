# Western Heart Stage 2 — BATCH 8 SUMMARY (local staging only)

- **Date:** 2026-10-26 (CDT). **Scope:** local staging only — no pull, no push,
  no work-clone git changes, no `src/assets/` changes, `sprites-bake/rigged/`
  never read, written, or relied on. Batch 8 wired NOTHING new and pulled
  NOTHING new: its work is full-frame motion-proof that closes the two
  still-wirable pendings at full-frame level instead of sampled frames.
- **Manifest:** `wiring-manifest.json` (batch string now ends "+ Batch 8"),
  loader `wiring-loader.ts` unchanged (resolves dynamically; proven by test
  below). Update script: `update_manifest_batch8.py`. Analysis logs:
  `b8_kick_14324.log`, `b8_kick_14409_calibration.log`,
  `b8_kick_13507_calibration.log`, `b8_guard_1317.log`, `b8_summary_1317.log`
  (all from the prior-batch tool `analyze_bvh.py`, pure-Python FK, run on
  already-staged BVHs).

## Why batch 8 is proof, not a wire batch

Batch 7 wired the last wirable clip from the staged set (UAL2 Idle_No_Loop).
The staged candidate set is fully enumerated (INVENTORY.md §5 strict 46 +
UAL2), so there is no next pull/wire batch in this inventory. What remained
open was evidential, not inventory: the two pendings that could still in
principle be wired from a staged file rested on sampled frames only. Batch 8
replaces those samples with full-frame analysis. Both pendings stay pending —
but now on full-frame proof, and the 143_24 kick question is closed: a future
batch should NOT re-sample that take for a kick.

## Item 1: 143_24 kick — CLOSED, no kick apex exists in the take

- Full 1,006-frame kick analysis: left leg max foot height 15.8 (frames
  294-295, extension 0.836-0.871, knee bent; frame 298: ext 0.922, knee
  134deg, footH 15.0, reach 14.3). Right leg max foot height 10.7 (frame 621,
  ext 0.966, knee 150deg, reach 13.8). No frame combines a high foot with an
  extended leg — high-extension frames are standing frames (footH 0-1.5).
- Same-metric calibration on wired kicks: 144_09 front kick footH 24.5,
  ext 0.998, knee 173deg; 135_07 karate kick footH 27.5, ext 1.000, knee
  180deg. 143_24's best feet sit 36-61% below the wired kicks.
- Eye-check re-read (batch-8 view of the batch-2 renders, one frame per
  candidate family): `previews/b2-kick-14324-295-side.png` shows a bent-knee
  raise (thigh up, shin down-forward), not an extended kick;
  `previews/b2-kick-14324-621-side.png` shows a low down-forward leg in a
  leaning pose, not a kick apex. Numeric and visual reads agree.
- Outcome: `attack-kick (from 143_24)` stays pending, with the batch-8 proof
  appended to its manifest reason. No kick claimed, no segment invented.

## Item 2: intro (13_17) — CLOSED, no intro segment exists in the take

- Full 4,841-frame window analysis (summary + guard modes): every 100-frame
  window has hands BELOW head (hand-head -2.2 to -6.6, never raised for a
  taunt), hip height stable 15.5-18.2 (no bow/crouch drop), feet 1.8-3.7 mean
  height (no walk-in stepping), speed 0.09-0.21 uniform (no travelling entry).
- Opening windows 0-120 match the rest of the take (guard); the lowest-motion
  windows are end-of-take settling (start 4720), not an intro hold at the start.
- Outcome: `intro` stays pending, with the batch-8 proof appended to its
  manifest reason. No bow, walk-in, or taunt segment invented.

## Unchanged

- `Pistol_Shoot` — batch-7 sampler proof stands (2-keyframe near-identical
  drift, no recoil). `A_TPose` — a bind pose, never wires as an action.
- Retarget pass: NOT attempted. All 126 clips `retarget_status: pending`,
  still blocked on the 10 coordinator items in STAGE-2-SUMMARY.md /
  RETARGET-NOTES.md (spine-collapse ruling + target rig files first).
- Counts fix (documented, not silent): `counts.previews_rendered` 202 -> 204,
  because batch 7's 2 new PNGs were never counted in that field; 204 PNGs
  verified on disk in this batch.

## Totals after batch 8

| Measure | Total |
|---|---|
| Clips wired | 126 (+0) |
| Pre-existing clips byte-identical (canonical-JSON check) | 126/126 |
| Distinct clip actions | 87 (+0) |
| Verification: verified-direct-preview | 111 |
| Verification: verified-joint-render | 10 |
| Verification: partial-direct-preview | 5 |
| Verification: family-verified / not-visually-verified | 0 / 0 |
| Clips retargeted | 0 (all 126 retarget_status pending) |
| Pending actions | 4 (unchanged): intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose |
| Files pulled in batch 8 | 0 |
| New previews | 0 (re-read batch-2 renders) |

## Consolidation checks (batch 8, all PASS)

| Check | Result |
|---|---|
| Every clip's staged file + verification preview exists on disk (126 clips) | PASS — 0 missing |
| Draft loader (Node 24, type-stripping) resolves reaction-no, 87 human-player actions | PASS |
| Loader returns null + manifest reason for intro and attack-kick (from 143_24) | PASS |
| Every clip retarget_status pending | PASS — 0 non-pending |
| No work-clone git changes, no push, no src/assets changes | PASS — staging dir + memory log only |

## What remains after batch 8

1. The retarget pass (all 126 clips, pending), blocked on the coordinator items
   — unchanged by this batch.
2. The 4 pending actions, now with full-frame proof for intro and the 143_24
   kick. A_TPose will never wire. Pistol_Shoot stays unwired on sampler proof.
3. No further pull/wire/proof batch exists in the staged set: UAL1, UAL2, all
   CMU fighting BVHs, all community FBXs, and all staged cape-jones motion
   takes are enumerated, and the two wirable pendings are now closed at
   full-frame level. The next genuine work is the retarget pass or a NEW
   source repo/file — not another re-scan of this inventory.
