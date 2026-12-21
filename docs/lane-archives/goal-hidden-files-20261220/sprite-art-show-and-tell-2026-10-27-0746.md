# Sprite Art show-and-tell run — 2026-10-27 ~07:46 CDT
Previous check: sprite-art-show-and-tell-2026-10-27-0736.md (main 7d5f20028044da9b3d23ef01a2cd05880f93382d, PR #284 merged).

## NEW since the 07:36 run — PR #279 MERGED, PR #285 MERGED, PR #286 OPENED
- Live main verified via GitHub API (check script sprite-art-show-and-tell-2026-10-27-0746-check.py, JSON saved alongside this file).
- New main head: 7f1167025b06feb68616cd23c370b26b28721533, 2026-10-27T12:43:36Z (07:43:36 CDT).
- PR #279 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/279 — "World: Phase B group 2 maps + regions 1-5 dialogue content", 6 files, +728 / −2, merge SHA 7f1167025b06feb68616cd23c370b26b28721533, merged 12:43:37Z. World lane, not sprite art — but it was the last open lane PR from the 07:36 report, so its merge is the main-head move. FULL_WORLD 23 -> 48 keys + regions 1-5 dialogue JSONs now on main (per the 07:40 CDT MEMORY.md audit entry). Merged ≠ live until Pages rebuild + playtest — do NOT claim playable from this alone.
- PR #285 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/285 — "Remove PRESS ANY KEY text from main title screens (Mars 2026-10-27)", 3 files, +62 / −25, merge SHA 383d8fb59126f1694b2a0c67ed46820c50a265f5, merged 12:40:24Z. UI lane (Mars 07:29 CDT order). Note from that order, kept: locked default title now shows no visible press cue (press still advances) because it has no video.
- PR #286 OPENED (not merged): https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/286 — "Human 432 art-ship: staged 16 characters to main (115 files + manifest, 0 deletions)", 116 files, +2,018 / −0, head branch feature/human432-artship-20261027. Human-lane art staging, not yet on main — do NOT report as shipped.
- Still open, unchanged: #282 (CI + test budgets) plus the long tail of older open PRs (21 open total at this check).

## NEW since the 07:36 run — Gabu hand/finger diagnosis COMPLETED, fix attempt 1 FAILED (blocker)
- Diagnosis attempt 2 COMPLETED 07:40 CDT (was "running, PID 25981" at the 07:36 check): ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/diag_hands_pass1.json (113,843 B) + diag_run2.log ending clean "Blender quit". No Blender running at the 07:46 check.
- Diagnosis headline, from diag_hands_pass1.json (pass1 GLB, 1,599,257 verts): the worst-lagging hand-region verts are NOT hand-weighted at all — top lag verts carry Head 0.7 / Neck 0.3. Ready f15 left max lag 0.7359 m (21,822 verts >5 mm, 14,179 >50 mm); attack f15 left max 0.8748 m. Region counts Left 43,410 / Right 39,328; hand-weight global max only 0.893, 0 verts ≥0.99. This confirms the 07:32 Mars verdict mechanism: fingers stay behind because hand-region verts are driven by Head/Neck weights, not by the hand bones.
- Fix attempt 1 FAILED 07:46 CDT: ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/fix_run.log (script fix_weights_hands.py, 07:43). It decontaminated 10,209 verts, removed Head mass 2,695.4 + Neck mass 729.5, rescued 529 weightless verts, boosted 49,859 distal verts — then its own verify step failed: "VERIFY region verts=82738 bad_sums=10209 max_influences=4" followed by AssertionError "weight sums not 1.0 after fix" (fix_weights_hands.py line 137). Bad-sum count (10,209) equals the decontaminated count exactly, so the removed Head/Neck weight was not replaced/renormalized on those verts. NO fixed GLB was exported (no WROTE/export line, no new GLB in the dir). Hand-moving GIF re-send is still owed; the other fixed GIFs stay confirmed-good, untouched.
- Fix progress count: diagnosis 1/1 = 100% done; fix attempts 0/1 succeeded = 0% of the fix. This is a blocker, not a silent stall — it is reported, not hidden.

## NEW since the 07:36 run — 2D cleanup supersede step landed (completes the 07:36 batch)
- ~/workspace/mochiichao-work/sprites-bake/sheets-2d-20261027/ — the OLD 2D set was renamed/marked DO-NOT-USE at 07:40 CDT: dorowani/ 24 files + gabu/ 24 files = 48 files (46 PNGs + 2 manifests), all *-DO-NOT-USE, plus SUPERSEDED-DO-NOT-USE.md + SUPERSEDED-MANIFEST-DO-NOT-USE.json. This is the "old versions marked DO NOT USE (not deleted)" half of the Mars 07:26 order, landing just after the 07:36 check.
- The 0731-use-these-new-edit dir now totals 57 files vs 52 counted at 07:36 — the +5 are paperwork, not new cells: CLEANING-COUNTS-FINAL JSON + CLEANING-REPORT md + SOURCE-LABEL md + 2 clean scripts. Cleaned cells remain 34 (46 PNGs incl. strips), residual white still 4 px (dorowani hit 1 px, gabu hit 3 px) per the 07:36 counts. Still local only, NOT on main.

## UNCHANGED since the 07:36 run
- Lane log/checkpoints unchanged: sprite-art-lane-log.md mtime 2026-10-27 01:49 CDT, CHECKPOINT-V2-VERIFICATION.md 01:19 CDT, CHECKPOINT-COORDINATOR.md 2026-10-26 03:37 CDT.
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27 files, sheets-rigged/gabu/renders/ 31 files, rigged/v2-proof/ 67 files.
- No direct subagent children of this worker (subagent.list: active [], recent []).

## Spawn decision — NONE this run
- No worker spawned. Progress landed this run (diag completed, supersede landed, 3 PR state changes), so the body's "no worker + no progress for 2+ consecutive runs" spawn condition is NOT met. The hand-fix failure is 1 run old, not 2+; spawning a blind retry of the just-failed script without diagnosing the weight-sum assertion would risk repeating the failure, not fixing it. Next run: if the hand fix still has no worker and no new fix progress, that is stall-run 1 of 2 — spawn only on the run after that if still stalled.
- No PR opened, merged, or published by THIS run for the Sprite Art lane.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. PR #279 MERGED (World, 6 files, +728/−2, merge SHA 7f1167025b06feb68616cd23c370b26b28721533) + PR #285 MERGED (PRESS ANY KEY removal, 3 files, +62/−25, merge SHA 383d8fb59126f1694b2a0c67ed46820c50a265f5) — new main head 7f1167025b06feb68616cd23c370b26b28721533. Merged ≠ live until Pages rebuild + playtest.
  2. PR #286 OPENED, not merged — Human 432 art-ship, 16 characters, 115 files + manifest, 0 deletions. Do NOT present as shipped.
  3. Gabu hand diagnosis DONE + fix attempt 1 FAILED — show diag_hands_pass1.json headline (worst verts are Head 0.7/Neck 0.3, lag up to 0.87 m) and fix_run.log tail (bad_sums 10,209 = decontaminated count, assertion at line 137, no fixed GLB). Hand-moving GIF re-send still owed; rest of fixed GIFs already confirmed good — do not re-present all 8 GIFs as new.
  4. 2D cleanup supersede complete — old set now 48 DO-NOT-USE files in sheets-2d-20261027/; new-edit set unchanged at 34 cleaned cells, still local-only, not on main.
- Do NOT re-report PR #284, the 2D cleanup cells, or the fixed GIF set as new on the next run — watermark is this file.
- Still owed, not new: #282 open; pass1-vs-2c re-bake decision; back view absent; NME-5/NME-6 pending; NME-7 through NME-10 staged for Mars; Dorowani hurt FIXED-variant packaging + player 30° ship (workers elsewhere); Gabu hand/finger fix + hand-moving GIF re-send.
- Not proven by this run: build + deploy + live playtest for PR #279, PR #285, or the cleaned 2D cells — do not claim playable from any of them alone.
