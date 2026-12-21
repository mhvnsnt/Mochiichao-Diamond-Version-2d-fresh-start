# Western Heart Stage 2 — BATCH 7 SUMMARY (local staging only)

- **Date:** 2026-10-26 (CDT). **Scope:** local staging only — no pull, no push,
  no work-clone git changes, no `src/assets/` changes, `sprites-bake/rigged/`
  never read, written, or relied on. Batch 7 pulled NOTHING new: its one clip
  comes from the UAL2 GLB already staged in batch 4.
- **Manifest:** `wiring-manifest.json` (batch string now ends "+ Batch 7"),
  loader `wiring-loader.ts` unchanged (it resolves dynamically; proven by test
  below). Update script: `update_manifest_batch7.py`. Probe scripts:
  `b7_probe_head.py`, `b7_probe_facing.py`.

## What batch 7 did: wired UAL2 Idle_No_Loop (1 clip)

- **New clip:** `ual2-reaction-no`, action `reaction-no` (new vocabulary word),
  human-player + human-npc, source `AshLane-prototype/public/motion/ual/UAL2_Standard.glb`,
  CC0, frames 0-60, verification `partial-direct-preview`, retarget pending.
- **Why now:** batch 4 left Idle_No_Loop unwired because stills alone show only a
  bowed head, and said a motion-proof (head-yaw track) would be needed. Batch 7
  supplies that proof from two independent reads of the staged file:
  1. glTF sampler read: Head local-rotation yaw oscillates +14.8deg to -6.4deg,
     ~2.5 cycles over keys ~14-38 of 76 (first ~1.25s of 2.5s), then static.
     Controls on the same file are flat: Idle_Rail_Loop and Yes head-yaw range 0.6deg.
  2. Blender 4.2.3 facing-axis track: head world Z-axis X-component swings
     +0.152 / -0.223 / +0.03 / -0.244 / -0.224 / +0.038 over Blender frames 10-30,
     while the Idle_Rail_Loop control stays at +0.139 constant. The head stays
     bowed through the shake (bone direction ~18deg off rest, returning to rest by
     frame 45) — which is why every still only ever showed a bowed head.
- **Eye-check renders** (b4_render.py, front preset, same mesh render as batch 4):
  `previews/b7-ual2-Idle_No_Loop-14-front.png` (frame 14, shake extreme) and
  `previews/b7-ual2-Idle_No_Loop-20-front.png` (frame 20). Both show the bowed-head
  standing pose; the twist does NOT read in any single still on the featureless
  mannequin head — hence `partial-direct-preview`, NOT `verified-direct-preview`
  (same honesty rule as batch-3 Hit_Head and batch-4 Yes). The shake claim rests
  on the two tracks + the author's clip name, not on one frame. Trim to frames
  ~10-30 before single-gesture use; the full 0-60 clip is shake + static hold.
- **UAL2 status after batch 7:** 42/43 animations wired; only A_TPose (bind pose)
  remains unwired from UAL2. UAL1 recheck: 46 animations, 44 wired, unwired =
  A_TPose + Pistol_Shoot only.

## Also refined, outcome unchanged: Pistol_Shoot

- Sampler-level comparison of the staged UAL1 glTF refines batch 3's "reads
  identically": Pistol_Shoot is NOT byte-identical to Pistol_Aim_Neutral — it is
  a 2-keyframe 0->0.625s drift from the aim pose to a near-identical pose (max
  arm-node rotation diff ~0.12, root ~0.01). Re-read of the batch-3 renders at
  0.2/0.8 confirms both frames are the same two-handed aim with no recoil or
  kickback. A slow near-identical drift is not a shoot beat without a prop/effect,
  so Pistol_Shoot stays pending; the refined note is appended to its pending reason.
- No new staged file changes intro, the 143_24 kick, or A_TPose; no segment invented
  for any of them.

## Totals after batch 7

| Measure | Total |
|---|---|
| Clips wired | 126 (+1) |
| Pre-existing clips byte-identical (canonical-JSON check) | 125/125 |
| Distinct clip actions | 87 (+1: reaction-no) |
| Verification: verified-direct-preview | 111 |
| Verification: verified-joint-render | 10 |
| Verification: partial-direct-preview | 5 (+1) |
| Verification: family-verified / not-visually-verified | 0 / 0 |
| Clips retargeted | 0 (all 126 retarget_status pending) |
| Pending actions | 4 (was 5): intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose |
| Files pulled in batch 7 | 0 (proof came from the batch-4 staged GLB) |
| New previews | 2 (b7 Idle_No_Loop front renders) |

## Consolidation checks (batch 7, all PASS)

| Check | Result |
|---|---|
| Every clip's staged file + verification preview exists on disk (126 clips) | PASS — 0 missing |
| Loader resolves reaction-no for human-player (Node 24) | PASS — ual2-reaction-no / Idle_No_Loop / partial-direct-preview |
| Loader pendingReason(reaction-no) and pendingReason(Idle_No_Loop) are null | PASS |
| Loader still returns reasons for intro + Pistol_Shoot (with batch-7 refinement) | PASS |
| human-player action list = 87, includes reaction-no | PASS |
| Every clip retarget_status pending | PASS — 0 non-pending |
| No work-clone git changes, no push, no src/assets changes | PASS — staging dir + memory log only |

## What remains after batch 7

1. The retarget pass (all 126 clips, pending), still blocked on the 10 coordinator
   items in STAGE-2-SUMMARY.md / RETARGET-NOTES.md — unchanged by this batch.
2. The 4 pending actions, which stay unwired until a GENUINE segment/beat is found
   in a staged file with proof — no segment invented. A_TPose is a bind pose, not
   a clip, and will never wire as an action.
3. No further pull/wire batch exists in the staged set: UAL1 and UAL2 are fully
   enumerated (only the 4 pending items outstanding), all 16 CMU fighting BVHs,
   all 9 community FBXs, and all staged cape-jones motion takes are wired.
   The next genuine work is the retarget pass or a NEW source repo/file — not
   another re-scan of this inventory.
