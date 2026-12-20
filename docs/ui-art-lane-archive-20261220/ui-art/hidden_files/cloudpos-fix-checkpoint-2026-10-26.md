# Cloud positioning + scale fix — checkpoint 2026-10-26 (fixed3, calibrated frame)

## Scope
Cloud positioning + scale ONLY (Mars 2026-10-26 17:59 CDT narrowing; sine/speed PARKED).
Transform only (Mars 2026-10-26 18:13 CDT): zero path edits, zero drawing, zero new
artwork. Original `puffy-cloud.svg` only. Traced `mochiichao-main-cloud-v32.svg`
is BANNED / DO NOT USE (deleted from main by Mars's order 2026-10-26).

## Target (locked spec + v21 step, verified against the diagram)
Visible cloud shape: x250-950, y648-828, centre (600,738), 700x180.
Diagram check: v32 picture grey-stroke largest component x250-949, y648-821
(175 visible; bottom hidden behind CONTINUE panel; spec box height 180 -> bottom
828). Spec and diagram AGREE; no disagreement to report.

## Measurement method (all renders same method, stage coords)
Stage renders are 1200x1413 screenshots of a 1200x1500 stage: scale 0.942,
x-offset 35, y-offset 0. Mapping verified by the CONTINUE panel: fill x321-879,
border ~318-883 = stage 300-900 x 0.942 + 35; fill top y745, border ~742 =
stage 788 x 0.942. Cloud metric = white-interior main component (same method
for target picture, current, fixed1, fixed2, fixed3).

## Measurement table — cloud visible shape (stage coords)
| render | interior x-span | width | interior y-span | centre | stroke span (inferred/measured) |
|---|---|---|---|---|---|
| TARGET (v32 picture) | 257-942 | 685 | 655-815 | (599.5, 735) | 250-949 x 648-821 |
| CURRENT (before fix, img 700x180 fill) | 422-742 | 320 | 686-787 | (582, 736.5) | ~413-754 x 674-806 (341x132, centre ~583) |
| FIXED1 (img 792x246 fill) | 391-828 | 437 | 665-787 | (609.5, 726) | ~378-844 x 648-828 (466x180, centre ~611) |
| FIXED2 (svg+image none, frame 237,613,792x246) | 269-927 | 658 | 665-810 | (598, 737.5) | 260-934 (674 wide, centre 597) |
| FIXED3 (svg+image none, CALIBRATED frame 225,599,823x258) | 258-942 | 684 | 653-811 | (600, 732) | ~251-949 x 648-821 |

FIXED3 vs TARGET: left +1px, right -0.4px, top -2.1px, bottom -4px
(bottom is panel-wrap region). Width 684 vs 685 (99.9%). LANDED.

## Why the parent-directed imgBox alone did not land (measured, not assumed)
- Parent's "current visible 262-880" assumed <img> objectFit fill stretches the
  viewBox. Chrome actually applies the SVG's default meet inside <img>:
  current visible is ~413-754 (341 wide), not 262-880.
- imgBox (237,613,792x246) under <img> fill landed 378-844 (466 wide): meet
  letterboxes the 600x280 viewBox into the 792x246 box (content 527 wide).
- <svg><image preserveAspectRatio="none"> does NOT stretch to the frame either
  (measured twice: standalone exact-construct AND menu render agree): content
  renders at 0.851 x frame width, centre 0.044 x frame width LEFT of frame
  centre, 0.671 x frame height tall, top at 0.191 x frame height.
  Fixed2 frame (237,613,792x246) therefore landed 260-934 (674 wide).
- FIXED3 frame (225,599,823x258) calibrates for that behaviour:
  823 x 0.851 = 700 wide; centre 636.5 - 0.044 x 823 = 600;
  258 x 0.671 = 173 tall; top 599 + 0.191 x 258 = 648.
  Verified by render-measurement (table above), not by construction alone.

## Files changed (2 files, +lines only, 0 file deletions)
- src/lib/lockedV32Menu.ts — cloud.imgBox 225,599,823x258 + derivation comment
  (prior imgBox 237,613,792x246 superseded by calibration; comment updated).
- src/components/IntroSequence.tsx — cloud element is <svg><image
  preserveAspectRatio="none"> (import already puffyCloud on current main; no
  import change, no asset change). File puffy-cloud.svg UNTOUCHED.

## Renders (all original puffy-cloud.svg only, seeded save fixture)
- ui-art/cloudpos-fixed3-20261026.png — stage-frozen 1200x1500 (1200x1413 shot)
- ui-art/cloudpos-fixed3-phone-20261026.png — phone 390x844 seeded
- ui-art/cloudpos-fixed3-moving-20261026-moving.gif — moving, 28 frames x 200ms
  = 5.6s loop (stated plainly: 200ms sampling, NOT 80x70ms full-rate; sine/speed
  parked, moving version is for cloud-position judgement while symbols move)
- ui-art/cloudpos-closeup-compare-20261026.png — close-up comparison:
  TARGET vs CURRENT vs FIXED3 cloud crops, same region, with interior spans
- ui-art/cloudpos-current-20261026.png / cloudpos-current-phone-20261026.png —
  pre-fix baseline; cloudpos-fixed-20261026.png = fixed1; cloudpos-fixed2-20261026.png = fixed2 (superseded by fixed3, kept per checkpoint rule)

## Unpinned / named, not guessed
- Cloud bob ±6px/5s (from #149, never Mars-locked, not in instructions) still
  oscillates cloud position up to 6px; removal is a one-line follow-up if Mars
  wants it dead static. NOT changed in this round.
- The <svg><image> 0.851/0.044/0.671/0.191 rendering factors are empirical
  (Chrome headless, this element); they are verified for this frame by the
  fixed3 render-measurement, not derived from a spec.
- Sine/speed: PARKED per Mars 2026-10-26 17:59 CDT. No motion lines touched.

## PR
Opened gate-checked, NO merge, NO publish — Mars judges first.
- PR #233: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/233
- Branch feature/cloud-shape-fix-20261026 from main 5c1e143abccf5cda4fb3e214a59b3ed07627f5f7 (re-verified at open time).
- Gate: mergeable=True, mergeable_state=unstable (checks not all green at check time; no merge attempted per task), files=2, file deletions=0 (+50/-14 lines, edit replacements only). Branch re-verified: preserveAspectRatio present, puffy-cloud.svg import present.
