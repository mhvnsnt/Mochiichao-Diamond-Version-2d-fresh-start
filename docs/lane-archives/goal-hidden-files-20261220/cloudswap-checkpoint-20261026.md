# CLOUD SWAP CHECKPOINT — 2026-10-26 (append-only)
## Mars order
2026-10-26 14:17 CDT: the #184 traced cloud (mochiichao-main-cloud-v32.svg) is a different-shaped lookalike. Replace it with the ONE USED BEFORE, the original cloud file. No retrace, no new cloud.
## Original file verified
- ~/workspace/mochiichao-work/ui-art/puffy-cloud.svg = src/assets/ui/puffy-cloud.svg on main, 597 bytes, git blob sha 5ebd1125903fcaea244cf5dd6c444a2945611fc7, md5 7c674e9e76a152e2246a5ae5b8fece35.
- viewBox 0 0 600 280, single white path, stroke #d0d8e0 width 6, comment "Cartoon puffy cloud, transparent background, CC0-style original path".
- Provenance: the traced file's own header admits it "Replaces the letterboxed 600x280 puffy-cloud.svg" — i.e. #184 replaced the original on purpose. Pre-#184 code (font-fix-tree2, PR #170 era) imported puffyCloud from ../assets/ui/puffy-cloud.svg at the locked box.
- Shape comparison (path flatten, 70 bins, 700x180 box): puffy top profile rises from y~106 to puff tops ~36-40 with 4 top bumps and flat bottom at y~151 in-box; traced profile is a ~40-station polyline reaching y=0 at the top station and bottom y~172 — structurally a different shape, not the original.
## Swap applied (code only, file untouched)
- src/components/IntroSequence.tsx ONLY: import mainCloudV32 -> import puffyCloud from ../assets/ui/puffy-cloud.svg; src={mainCloudV32} -> src={puffyCloud}; comment updated to record the restoration. Placement unchanged: LOCKED_V32_MENU.cloud x250 y648 w700 h180, centre (600,738), objectFit fill into the locked box (rendering fix, never a file edit).
- Traced file src/assets/ui/mochiichao-main-cloud-v32.svg stays in the repo, unreferenced, superseded — 0 file deletions.
- Work tree: ~/workspace/mochiichao-work/cloud-swap-tree (git archive of main d75a5e74, edits local only, never committed from the dirty clone).
## Build + render verification
- tsc --noEmit: 0 errors. vite build --base ./ : PASS (index-KkRcHi_Z.js).
- Bundle proof: original puffy-cloud.svg inlined as data URI (viewBox 600x280, original path, stroke #d0d8e0) in index JS; 0 references to mochiichao-main-cloud in dist.
- Seeded 390x844 headless render: ~/workspace/mochiichao-work/ui-art/perfect-menu-render-cloudswap-seeded-20261026.png — all 4 slots (CONTINUE [98,434,195,36], NEW GAME [98,477], SETTINGS [98,506], BACK [98,535]); logo [49,237,293,178]; cloud img box [81,387,228,58] phone px = stage x249 y642 w702 h178 (bob -6 from rest y648, bobAmp 6) vs locked 250/648/700/180; cloud img src is the data-URI original SVG (viewBox 0 0 600 280). svgGroups 285 (round-2 set, untouched by this task).
- Side-by-side: ~/workspace/mochiichao-work/ui-art/perfect-menu-side-by-side-cloudswap-20261026.png (A cloudswap seeded vs B v32 picture vs C matched GIF frame 0 vs D verification proof).
## PR
- (filled below on completion)

## PR (appended 2026-10-26, gate verified)
- PR #189: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/189 — branch feature/cloud-original-restore-1 (head d2d16b36, branched from main d75a5e74; main has since moved to cc47ccbd via other lanes, branch unaffected).
- Gate: open, NOT merged, mergeable True, mergeable_state clean. 1 file modified (src/components/IntroSequence.tsx, +9/-8 lines: import, img src, comment). 0 file deletions — traced file untouched in repo.
- Branch blob verification: branch file blob sha 9e39625e514638cbaf7f66f978d222a826bc3601 EXACTLY matches the locally edited file; import is puffyCloud, src={puffyCloud}, 0 references to mainCloudV32 left in the file.
- NOT merged, NOT published, per task — Mars judges the render first.
- Render paths: render ~/workspace/mochiichao-work/ui-art/perfect-menu-render-cloudswap-seeded-20261026.png; side-by-side ~/workspace/mochiichao-work/ui-art/perfect-menu-side-by-side-cloudswap-20261026.png; measurements ~/workspace/mochiichao-work/ui-art/cloudswap-measure-20261026.json; render script ~/workspace/mochiichao-work/ui-art/cloudswap-render.py.
- Note: one upload call timed out on session bookkeeping with unknown outcome; state was re-checked read-only before any retry and the PR was found already created (no duplicate branch/PR made).
