# Disk-cleanup candidate list — 2026-11-02 (READ-ONLY survey, nothing deleted)

Mars approved building this list (options widget, 2026-11-02 11:04 CST).
Survey done read-only: no file was deleted, moved, modified, or pushed.
No work clone was changed (no fetch, no checkout, no commit).

## Disk state at survey time

- Home filesystem: 150G total, ~110G used, ~39G shown free — yet writes
  intermittently fail with `Disk quota exceeded` (EDQUOT, os error 122).
  The failure comes and goes: some runs write fine, others fail, with no
  cleanup in between. That means the quota is NOT plain disk-full.
- Two possible quota types, and this list reports BOTH for every item:
  (a) space quota — freed by deleting bytes; (b) file-count/inode quota —
  freed by deleting files. Which one is binding is NOT proven.
- Big lever if it is file-count: category A alone holds ~886,000 files
  (mostly node_modules). If it is space: category A+B is ~33 GiB.
- Separate constraint, outside this list's scope: /tmp (512M tmpfs) is
  100% full. Recent cron runs stage fallback copies there; those are
  ephemeral and vanish on reboot, but a full /tmp also blocks workers
  that stage through it.

## Rules applied (Mars's standing rule, never broken)

- A = regenerable only: node_modules, dist/build output, caches,
  re-downloadable tool installs, a dormant swapfile, and ONE clone
  verified re-cloneable (local HEAD == origin ref via ls-remote).
  Deleting a node_modules/dist inside a dirty clone does NOT touch the
  clone's dirty source changes; `npm install` / rebuild restores them.
- B = repo-verified copies ONLY: blob SHA matched against current main
  via the GitHub Contents API, compared to local `git hash-object`.
  A PR number or push receipt is NOT verification.
- C = looks like a repo copy but NOT SHA-verified. Never presented
  as safe. Verification could promote items to B later.
- D = HELD, never delete: sole copies, local-only work, checkpoints,
  dirty clones, uncertain status, other lanes' work, Gmail archive.
- E = old run logs. Needs Mars's word. NOT safe deletes.
- When in doubt, the item went to Held, not to a delete category.
- D is deliberately NOT totaled: parent dirs contain A/C subdirs, so
  summing D would double-count. Key D figures are listed individually.

## Category totals

| Category | Bytes | Files | Notes |
|---|---|---|---|
| A. REGENERABLE | ~33 GiB (~35 GB decimal) | ~886,000 measured (build dirs) + uncounted venv/tool files | See table below |
| B. REPO-VERIFIED | 11,195 bytes | 2 files | Both verified 2026-11-02 against fresh-start main `edd94db4` |
| A+B grand total | ~33 GiB | ~886,000+ files | Venv + tool-install file counts not measured, so file total is a floor |
| C. VERIFICATION OWED | ~12.2 GiB + 851,435 bytes (batch-1 remainder) | Not counted (trees are thousands of files each) | Needs per-file SHA checks before any deletion is considered |
| D. HELD | Not totaled (see note) | — | Includes cape-jones-rig 21G, sprites-bake rigged 7.3G, fresh-start clone 2.0G |
| E. OLD RUN LOGS | hidden_files subset unmeasured; western-heart BATCH 7.6M | 5,972 counted in hidden_files + 992 BATCH files | Needs Mars's word; evidence files in the same dir are EXCLUDED (see E) |

## A. REGENERABLE — safe to delete once Mars approves

### A1. Build output: 132 top-level node_modules / dist / build dirs

Survey method: `find ~/workspace -maxdepth 4 -type d` for
node_modules/dist/build/.next/target, then `du -sh` per dir and
`find <dir> -type f | wc -l` per dir. (A first count of 589 was the
same find PLUS nested package dirs inside node_modules, e.g.
`node_modules/<pkg>/dist` — those are inside the parent totals and
are NOT separate items. The 132 rows below are the top-level dirs.)
Sizes are du `-sh` (MiB/GiB). Counts are regular files, recursive.

| Size | Files | Path |
|---|---|---|
| 700M | 15,419 | ~/workspace/mochiichao-work/wiring-build/build |
| 361M | 18,673 | ~/workspace/mochiichao-work/wiring-clean/node_modules |
| 350M | 19,172 | ~/workspace/title-black-repro/tree/node_modules |
| 350M | 19,172 | ~/workspace/mochiichao-work/persona-dialogue-t1/node_modules |
| 350M | 19,172 | ~/workspace/mochiichao-work/painted-wiring-20261027/testclone/node_modules |
| 350M | 19,172 | ~/workspace/mochiichao-work/menu-stack-20261027/build-clone/node_modules |
| 350M | 19,172 | ~/workspace/lintfix-gate/repo/node_modules |
| 350M | 19,173 | ~/workspace/human-gate-clone/node_modules |
| 350M | 19,172 | ~/workspace/creator155-build/node_modules |
| 350M | 19,172 | ~/workspace/blink-gate-20261027/Mochiichao-Diamond-Version-2d-fresh-start-main/node_modules |
| 312M | 13,015 | ~/workspace/mochiichao-work/text-fix-tree/node_modules |
| 296M | 13,519 | ~/workspace/pr210-gate-clean-20261026/node_modules |
| 296M | 13,519 | ~/workspace/mochiichao-work/title-creatures-9/yogiferno-ship/node_modules |
| 296M | 13,519 | ~/workspace/mochiichao-work/title-creatures-9/repo/node_modules |
| 296M | 13,519 | ~/workspace/mochiichao-work/title-creatures-9/cry-gate/node_modules |
| 296M | 13,519 | ~/workspace/mochiichao-work/menu-editor-tree/node_modules |
| 296M | 13,519 | ~/workspace/mochiichao-work/kittember-glow-wiring-20261026/gate-clone/node_modules |
| 296M | 13,519 | ~/workspace/.gate-pr234/node_modules |
| 291M | 13,015 | ~/workspace/startscreen-playback-work2/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/shop-y2k-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/round2-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/preset-wiring-20261026/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/pr73-resolve-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/pr63-resolve2-clone/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/phase3-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/music-system/build-clone/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/menu-title-build-clone/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/menu-layer-fix-work/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/lintfix-retry/clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/lintfix-clean2/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/human-atlas-pr-clone/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/hex-fix-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/daynight-wiring-20261026/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/data-core-clean/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/checkpoint-pr97-clone/node_modules |
| 291M | 13,015 | ~/workspace/mochiichao-work/biref-build-clone/node_modules |
| 291M | 13,015 | ~/workspace/creator-c-clone/node_modules |
| 291M | 13,015 | ~/workspace/battleview-wiring-clone/node_modules |
| 291M | 13,015 | ~/workspace/battle-resolver-build-clone/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/yogiferno-title-scene/repo/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/title-press-settings-wiring/repo/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/start-screen-playback-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/os-assets-clone/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/intro-playback-clone/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/go-audio-batch/clone/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/field-weather-clone/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/clean-batch2/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/battle-wiring-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batchD-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batch3-pause-skin/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batch-g-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batch-b-followup-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batch-b-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/batch-a-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/bag-y2k-clean/node_modules |
| 290M | 12,963 | ~/workspace/mochiichao-work/audio-wiring-clone/node_modules |
| 290M | 12,963 | ~/workspace/bag-y2k-work/node_modules |
| 280M | 13,045 | ~/workspace/mochiichao-work/tileset-build-clone/node_modules |
| 133M | 8,234 | ~/workspace/ts-spaces/cape-jones-rig-drag/node_modules |
| 66M | 4,185 | ~/workspace/mochiichao-work/sprites-bake/gltf-tools/node_modules |
| 23M | 131 | ~/workspace/lintfix-gate/mini/node_modules |
| 233M | 1,041 | ~/workspace/mochiichao-work/fonts-batch-c/build |
| 201M | 3,206 | ~/workspace/title-black-repro/tree/dist |
| 162M | 3,130 | ~/workspace/mochiichao-work/persona-dialogue-t1/dist |
| 162M | 3,130 | ~/workspace/mochiichao-work/painted-wiring-20261027/testclone/dist |
| 150M | 3,091 | ~/workspace/blink-gate-20261027/Mochiichao-Diamond-Version-2d-fresh-start-main/dist |
| 148M | 1,114 | ~/workspace/lintfix-gate/repo/dist |
| 139M | 3,091 | ~/workspace/mochiichao-work/menu-stack-20261027/build-clone/dist |
| 139M | 3,091 | ~/workspace/creator155-build/dist |
| 137M | 3,067 | ~/workspace/preset-fix2/dist |
| 132M | 2,717 | ~/workspace/mochiichao-work/menu-editor-tree/dist |
| 127M | 2,972 | ~/workspace/mochiichao-work/walk-activation-build/dist |
| 124M | 2,688 | ~/workspace/mochiichao-work/title-creatures-9/repo/dist |
| 124M | 2,688 | ~/workspace/.gate-pr234/dist |
| 123M | 2,387 | ~/workspace/pr210-gate-clean-20261026/dist |
| 123M | 2,387 | ~/workspace/mochiichao-work/title-creatures-9/yogiferno-ship/dist |
| 123M | 2,387 | ~/workspace/mochiichao-work/kittember-glow-wiring-20261026/gate-clone/dist |
| 88M | 2,613 | ~/workspace/mochiichao-work/combined-render-tree/build |
| 64M | 2,280 | ~/workspace/batch6/truemain/dist |
| 63M | 2,229 | ~/workspace/mochiichao-work/text-fix-tree/dist |
| 63M | 2,229 | ~/workspace/mochiichao-work/phase3-clean/dist |
| 63M | 2,229 | ~/workspace/mochiichao-work/cloud-swap-tree/dist |
| 48M | 118 | ~/workspace/mochiichao-work/round2-clean/dist |
| 45M | 80 | ~/workspace/mochiichao-work/preset-wiring-20261026/dist |
| 44M | 71 | ~/workspace/mochiichao-work/menu-pristine-test/dist |
| 44M | 70 | ~/workspace/mochiichao-work/menu-layer-fix-work/dist |
| 44M | 70 | ~/workspace/mochiichao-work/font-fix-tree2/dist |
| 44M | 70 | ~/workspace/mochiichao-work/font-fix-tree/dist |
| 44M | 70 | ~/workspace/mochiichao-work/font-fix-before-tree/dist |
| 44M | 71 | ~/workspace/mochiichao-work/daynight-wiring-20261026/dist |
| 44M | 76 | ~/workspace/creator-c-clone/dist |
| 43M | 70 | ~/workspace/mochiichao-work/hex-fix-clean/dist |
| 42M | 59 | ~/workspace/mochiichao-work/shop-y2k-clean/dist |
| 42M | 59 | ~/workspace/mochiichao-work/pr73-resolve-clean/dist |
| 42M | 59 | ~/workspace/mochiichao-work/pr63-resolve2-clone/dist |
| 42M | 59 | ~/workspace/mochiichao-work/biref-build-clone/dist |
| 38M | 64 | ~/workspace/mochiichao-work/tileset-build-clone/dist |
| 38M | 65 | ~/workspace/mochiichao-work/music-system/build-clone/dist |
| 37M | 65 | ~/workspace/mochiichao-work/menu-title-build-clone/dist |
| 37M | 65 | ~/workspace/mochiichao-work/lintfix-retry/clean/dist |
| 37M | 64 | ~/workspace/mochiichao-work/lintfix-clean2/dist |
| 37M | 64 | ~/workspace/mochiichao-work/human-atlas-pr-clone/dist |
| 37M | 64 | ~/workspace/mochiichao-work/data-core-clean/dist |
| 37M | 64 | ~/workspace/mochiichao-work/checkpoint-pr97-clone/dist |
| 37M | 65 | ~/workspace/mochiichao-work/audio-wiring-clone/dist |
| 37M | 58 | ~/workspace/battle-resolver-build-clone/dist |
| 36M | 56 | ~/workspace/startscreen-playback-work2/dist |
| 33M | 892 | ~/workspace/mochiichao-work/slot-gate-20261027/dist |
| 31M | 872 | ~/workspace/human-gate-clone/dist |
| 27M | 63 | ~/workspace/mochiichao-work/batch-b-followup-clean/dist |
| 26M | 63 | ~/workspace/mochiichao-work/settings-effects-clean/dist |
| 26M | 63 | ~/workspace/mochiichao-work/go-audio-batch/clone/dist |
| 26M | 63 | ~/workspace/mochiichao-work/battle-wiring-clean/dist |
| 26M | 63 | ~/workspace/bag-y2k-work/dist |
| 18M | 493 | ~/workspace/mochiichao-work/cloud-sine-fix-tree/dist |
| 16M | 61 | ~/workspace/mochiichao-work/intro-playback-clone/dist |
| 16M | 61 | ~/workspace/mochiichao-work/field-weather-clone/dist |
| 14M | 52 | ~/workspace/mochiichao-work/start-screen-playback-clean/dist |
| 13M | 45 | ~/workspace/mochiichao-work/batch-b-clean/dist |
| 13M | 45 | ~/workspace/mochiichao-work/bag-y2k-clean/dist |
| 8.8M | 27 | ~/workspace/mochiichao-work/v53-clone/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/yogiferno-title-scene/repo/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/batchD-clean/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/batch3-pause-skin/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/batch1-title-anim/repo/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/batch-g-clean/dist |
| 2.9M | 22 | ~/workspace/mochiichao-work/batch-a-clean/dist |
| 2.8M | 20 | ~/workspace/mochiichao-work/title-press-settings-wiring/repo/dist |
| 804K | 20 | ~/workspace/ts-spaces/cape-jones-rig-drag/client/dist |
| 724K | 13 | ~/workspace/mochiichao-work/relock/build |
| 252K | 2 | ~/workspace/mochiichao-work/tools/rot.js/dist |
| 168K | 1 | ~/workspace/ts-spaces/cape-jones-rig-drag/server/dist |

A1 subtotal: ~22,100 MiB (~21.6 GiB) across 132 dirs;
~885,875 files (811,942 node_modules + 73,933 dist/build).
Note: two build dirs contain nested installs inside their own totals
(wiring-build/build holds a nested build/dist + build/node_modules;
combined-render-tree/build likewise) — those nested dirs are NOT
separate rows and must not be counted twice.
Caveat: maxdepth-4 survey. Build dirs nested deeper than that exist
(e.g. inside deeper worktrees) and are NOT in this table, so the
22 GiB is a floor, not a ceiling.

### A2. Python venv (regenerable)

| Size | Files | Path | Note |
|---|---|---|---|
| 586M | not counted | ~/workspace/mochiichao-work/tools/venv-rembg/ | pip venv; recreate with pip install |

### A3. Re-downloadable tool installs

| Size | Files | Path | Note |
|---|---|---|---|
| 3.1G | not counted | ~/workspace/tools/blender/ | Blender 4.2.3 + 4.5.15 extracts + tarballs. The lane's documented Blender path is tools/blender/blender-4.2.3-linux-x64/blender — reinstall restores it; confirm no offline-Blender need before deleting that copy |
| 1.3G | not counted | ~/workspace/tools/blender-4.2.3-linux-x64/ | Separate older Blender 4.2.3 extract (root-owned, Oct 2024) |
| 336M | 1 file | ~/workspace/tools/blender.tar.xz | Blender tarball |
| 4.0K | not counted | ~/workspace/tools/egl-compat/ | Empty-ish compat dir |
| 1.2M | not counted | ~/workspace/tools/egl-real/ | System-libEGL workaround copy; proven-dead path (cannot provide an EEVEE_NEXT GPU context) — loses nothing of value |
| 314M | 1 file | ~/workspace/tools-industry/Tahoma2D-linux-clang-1.6.3.tar.gz | Tahoma2D tarball |
| 963M | not counted | ~/workspace/tools-industry/tahoma2d-1.6.3/ | Tahoma2D extract |
| 1.2G | not counted | ~/workspace/tools-industry/blender-4.5.3-linux-x64/ | Blender 4.5.3 extract |
| 1.2G | not counted | ~/workspace/tools-industry/blender-5.2.3-linux-x64/ | Blender 5.2.3 extract |
| 368M | 1 file | ~/workspace/tools-industry/blender-5.2.3.tar.xz | Blender 5.2.3 tarball |
| 360M | 1 file | ~/workspace/tools-industry/blender.tar.xz | Blender tarball (version not labeled; same class as above) |

A3 subtotal: tools/ 4.6G + tools-industry 4.3G = ~8.9 GiB, all
publicly re-downloadable (blender.org / Tahoma2D releases).

### A4. Dormant swapfile (not work at all)

| Size | Files | Path | Note |
|---|---|---|---|
| 2,147,483,648 bytes (2.0G) | 1 | ~/workspace/get-it-done-20261101/swapfile | `swapon --show` lists no active swap — file is NOT in use as swap at survey time. Re-confirm not in use at deletion time, then it is recreable with dd/mkswap and safe to remove |

### A5. Verified re-cloneable clone (exactly one found)

| Size | Files | Path | Verification |
|---|---|---|---|
| 11M | not counted | ~/workspace/mochiichao-work/chao-modding-docs/ | Clean tree; `git ls-remote` on origin nostalgianinja/ChaoModding_Docs shows HEAD = master = 46576ec, identical to local HEAD. Re-clone restores it exactly |

A total: ~22.1 + 0.6 + 8.9 + 2.0 + 0.01 ≈ 33.6 GiB (build +
venv + tool installs + swapfile + chao docs). Measured files:
~885,875 (build dirs only); venv/tool-install file counts not
measured, so the file total is a floor.

## B. REPO-VERIFIED COPIES — verified by blob SHA on current main

Verified 2026-11-02 by unauthenticated GitHub Contents API GET
(fresh-start is public) vs local `git hash-object`. Verified-against
main head at check time: `edd94db46e8c533ed6c1f80ba614ca8520f98996`.
Main moves constantly (other lanes merge garden/gap-fill PRs), so
re-verify against the then-current head at deletion time.
These are the disc-to-repo batch-1 icons (merged as PR #20, new
numbering, 2026-10-28); the local copies were never cleaned up.

| Size | Local blob SHA | Path |
|---|---|---|
| 4,181 bytes | d523b96e4160cdd18a77fbddede5de0b535c0346 | ~/workspace/mochiichao-work/sprite-art/icons/megalochrome/megalochrome_icon_v1.png |
| 7,014 bytes | eb699130711fec923521218b8513b23f2d6b2337 | ~/workspace/mochiichao-work/sprite-art/icons/shellguard/shellguard_icon_v1.png |

B total: 11,195 bytes, 2 files.
Note: the third sample check (ripple f00) hit GitHub API 403
"rate limit exceeded" — per the rate-limit stop rule, no further
API verification was attempted in this survey (no retries, no
alternate endpoint, no subagent). Everything below in C is
unverified for that reason, not because it failed a check.

## C. VERIFICATION OWED — looks like a repo copy, NOT SHA-verified

Do NOT present any of these as safe. Each needs a per-file blob-SHA
check against current main (or, for tarballs, extraction + per-file
checks) before deletion is even considered.

### C1. Disc-to-repo batch-1 remainder (19 files, 851,435 bytes)

Same merged PR #20 batch as the 2 verified files above; only the
API rate limit stopped their checks. Local sizes measured.

| Size | Path |
|---|---|
| 368,899 bytes | ~/workspace/mochiichao-work/sprite-art/icons/megalochrome/media-generation-megalochrome-icon-v1-0-7e64f7fc-fe7f-4a80-8274-e77f09dbe449.png |
| 631 bytes | ~/workspace/mochiichao-work/sprite-art/icons/megalochrome/media-generation-megalochrome-icon-v1-1792974846.json |
| 1,394 bytes | ~/workspace/mochiichao-work/sprite-art/icons/megalochrome/megalochrome.icon.json |
| 333,809 bytes | ~/workspace/mochiichao-work/sprite-art/icons/shellguard/media-generation-shellguard-icon-v1-0-4c53-467a-b8a7-2a1e2621571e.png |
| 631 bytes | ~/workspace/mochiichao-work/sprite-art/icons/shellguard/media-generation-shellguard-icon-v1-1792974844.json |
| 1,123 bytes | ~/workspace/mochiichao-work/sprite-art/icons/shellguard/shellguard.icon.json |
| 1,711 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome-ripple.json |
| 9,855 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f00.png |
| 11,820 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f01.png |
| 14,007 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f02.png |
| 14,043 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f03.png |
| 10,774 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f04.png |
| 11,885 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f05.png |
| 12,632 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f06.png |
| 11,550 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f07.png |
| 10,187 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f08.png |
| 11,201 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f09.png |
| 12,357 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f10.png |
| 12,926 bytes | ~/workspace/mochiichao-work/sprite-art/vfx/megalochrome-ripple/megalochrome_ripple_f11.png |

Not shipped, not counted above (tool metadata, 93 bytes total):
icons/*/media-generation-last-upload-handles.json (46 + 47 bytes).
C1 total: 851,435 bytes, 19 files.

### C2. Exported repo trees (no .git) — tree minus any A build dirs

| Size | Files | Path | Note |
|---|---|---|---|
| ~566M | not counted | ~/workspace/preset-fix2/ minus dist/ | Exported tree; dist 137M is already in A; node_modules is a dangling symlink (0 bytes, see symlinks) |
| 566M | not counted | ~/workspace/snow-fix/ | Exported tree; no node_modules, no dist, no .git |
| 567M | not counted | ~/workspace/presskey-work/ | Exported tree; no node_modules, no dist, no .git |
| 566M | not counted | ~/workspace/preset-build/ | Exported tree; no node_modules, no dist, no .git |
| ~626M | not counted | ~/workspace/blink-gate-20261027/Mochiichao-Diamond-Version-2d-fresh-start-main/ minus build dirs | Exported tree (1.1G total); node_modules 350M + dist 150M already in A |
| 348M | not counted | ~/workspace/mochiichao-work/pages-build/cloudfix-publish/ | Exported tree; no .git, no node_modules, no dist |
| 345M | not counted | ~/workspace/mochiichao-work/pages-build/round2-publish/ | Exported tree; no .git, no node_modules, no dist |
| ~1,249M | not counted | ~/workspace/title-black-repro/tree/ minus build dirs | Exported tree (1.8G total); node_modules 350M + dist 201M already in A |
| ~347M | not counted | ~/workspace/batch6/truemain/ minus dist/ | Exported tree (411M total); dist 64M already in A; node_modules is a dangling symlink |
| 1.6G | not counted | ~/workspace/wiring-work/2026-10-27/ci-budgets/clean-clone/ | "Clean-clone" in name only: NO .git — it is a tree export, not a clone |

Dedup observation (future verification shortcut, NOT a deletion
claim): preset-fix2, snow-fix, presskey-work, and preset-build
have IDENTICAL subdir sizes (src 231M, sprite-art 197M, public
93M, docs 44M, tools 3.5M, tests ~12-16K, app 4K, poke* 0).
They are near-duplicate exports of the same tree state. Verifying
one against main and byte-comparing the other three to it could
promote ~1.7G to B in one step. cloudfix-publish (348M) and
round2-publish (345M) have near-identical listings and may be
the same situation.

### C3. Repo snapshots as tarballs / tarball dirs

| Size | Files | Path | Note |
|---|---|---|---|
| 2.3G | not counted (full tree + .tar.gz) | ~/workspace/mochiichao-work/pages-build/tarball-20261028-0950/ | Extracted main tree + main-3573e63d.tar.gz; commit reachability on current lineages unverified |
| 2.1G | not counted (full tree + .tar.gz) | ~/workspace/mochiichao-work/pages-build/tarball-20261028-0940/ | Extracted main tree + main-4360d267.tar.gz; same caveat |
| 319,447,636 bytes (~305 MiB) | 1 file | ~/workspace/batch6/main.tar.gz | Main snapshot tarball; contents not listed this run |
| 1,078,672,931 bytes (~1,029 MiB) | 1 file | ~/workspace/title-black-repro/m1.tar.gz | "m1" snapshot tarball; contents not listed this run |

C total: ~12.2 GiB (C2 + C3) + 851,435 bytes (C1). File counts
for C2/C3 not measured (each tree is thousands of files).

## D. HELD — never delete

### D1. Other lanes' work / archive (report only, not classified)

| Size | Path | Note |
|---|---|---|
| 21G (re-measured this run; 22G in the 2026-11-01 du) | ~/workspace/cape-jones-rig/ | Another lane's work (cape-jones rig). Total only, per task. Not classified, not a candidate |
| 4.0G | ~/workspace/mochiichao-work/title-creatures-9/ | Title-creature lane work; its node_modules/dist are in A, the rest is that lane's call |
| 192M | ~/workspace/email-cleanup/ | Mars's Gmail batch-1 archive (3,625 emails). Deletion awaits Mars's Gmail permission; never in a delete category |
| 8.0K | ~/workspace/profile-images/ | Held per task |
| 1.1M | ~/workspace/goals/mochiichao-fresh-start-repo/files/ | User-facing goal docs. Held per task |
| (not sized) | ~/memory/ | Memory tree. Held per task; not sized, not touched |

### D2. Sprite lane work (local-only / Mars-seen-but-unverified)

| Size | Path | Note |
|---|---|---|
| 7.3G | ~/workspace/mochiichao-work/sprites-bake/rigged/ | Rigged GLB work: gabu 5.0G, dorowani 1.8G, v2-proof 288M, v2-work 205M, unirig-prep 50M, wh-fetch 700K. Local-only rigs (Gabu GLB is LOCAL-ONLY per standing rule). Plus rig CHECKPOINT docs |
| ~213M | ~/workspace/mochiichao-work/sprites-bake/gltf-tools/ minus node_modules/ | Decompressed GLBs (dorowani/gabu/manticlaw/megalochrome) + package files. gltf-tools/node_modules 66M is in A |
| ~20M | ~/workspace/mochiichao-work/sprites-bake/ (all other subdirs) | sheets-rigged 4.8M, renders-v2 3.1M, gabu-handfix 2.8M, relabel staging 1.3M, weightfix 696K, sheets-v2 572K, sheets-2d 444K, motion GIFs fixed 316K + originals 296K, manticlaw 304K, dorowani 272K, gabu 252K, megalochrome 204K, sheets 176K, __pycache__ 32K. Includes the Gabu relabel staging (60 files) and the fixed motion GIFs |
| 1.1G | ~/workspace/mochiichao-work/sprite-art/ | Lane work: sheets, animation, overworld, icons, vfx, dossiers, checkpoints. Local-only or unverified portions throughout; never bulk-delete |
| 938M | ~/workspace/mochiichao-work/fresh-start/.git (inside the 2.0G work clone below) | .git objects of the dirty work clone |

### D3. Dirty clones and work clones (git status checked this run)

Every clone below showed modified (M), staged (A/M), deleted (D),
or untracked (??) entries — i.e. uncommitted work that exists
nowhere else proven. Their node_modules/dist are already in A;
the clones themselves are HELD. Sizes are du totals where
measured; unmeasured ones are marked so.

Top-level clones (status via git loop):
- ~/workspace/mochiichao-work/fresh-start/ — 2.0G, DIRTY (branch
  feature/unified-data-sprites-2.5d; M package-lock.json,
  package.json, src/App.tsx, IntroSequence.tsx, + more). The
  standing rule already says: PRs never from this dirty clone.
- ~/workspace/human-gate-clone/ — 963M, DIRTY (M package-lock.json,
  humanSheets.ts; ?? humanWiringCheck.test.ts).
- ~/workspace/creator-c-clone/ — 869M, DIRTY (M IntroVideoCreatorScreen,
  SettingsScreen, StartScreenCreator).
- ~/workspace/battle-resolver-build-clone/ — 669M, DIRTY (M
  package-lock.json; ?? 2 docs).
- ~/workspace/startscreen-playback-work2/ — 663M, DIRTY (M
  IntroSequence, StartScreenCreator; ?? StartScreenPlayer).
- ~/workspace/battleview-wiring-clone/ — 644M, DIRTY (M
  battle-resolver.md, BattleView.tsx; ?? verify script).
- ~/workspace/bag-y2k-work/ — 585M, DIRTY (M BagView, index.css,
  uiArt.ts).
- ~/workspace/startscreen-playback-work/ — DIRTY (M IntroSequence,
  StartScreenCreator; ?? StartScreenPlayer). Size not measured.
- ~/workspace/mochiichao-work/pages-build/wiring-gate-clone/ — 610M,
  DIRTY (branch gate-test, M package-lock.json, NO upstream).
- ~/workspace/mochiichao-work/pages-build/menu-publish21/ — 550M,
  DIRTY (detached HEAD; M package-lock.json, IntroSequence,
  DialogueBox, MainMenuBackground, SettingsScreen).
- ~/workspace/mochiichao-work/pages-build/main-clone-atlas-wiring/ —
  427M, DIRTY (M humanSheets.ts).
- ~/workspace/mochiichao-work/pages-build/main-clone-publish10/ —
  424M, DIRTY (M IntroSequence, gameStore).
- ~/workspace/mochiichao-work/pages-build/main-clone-audit/ — 308M,
  DIRTY (behind 331; M IntroSequence, SaveMenu, DialogueBox,
  SettingsScreen, TitleCreatureFigure).
- ~/workspace/wiring-work/2026-10-27/trainer-species/clean-clone/ —
  1.7G, DIRTY (detached HEAD; M global_roster.json, species.ts;
  ?? trainers-region1.ts, trainers-region2.ts).

mochiichao-work clones, all DIRTY unless noted (status loop over
every .git dir under mochiichao-work/, completed this run):
audio-wiring-clone, bag-y2k-clean, batch-a-clean, batch-b-clean,
batch-b-followup-clean, batch-g-clean (untracked open-source
assets), batch3-pause-skin (behind 18), batchD-clean,
battle-wiring-clean, biref-build-clone, checkpoint-pr97-clone,
clean-batch2, clean-batchE, cloud-sine-fix-tree, data-core-clean,
daynight-wiring-20261026 (matches the PR #212 DO NOT merge
record), field-weather-clone, fix-gate-clean (staged adds),
gate-playable-ws2 (staged M), hex-fix-clean, human-atlas-pr-clone,
intro-note-clean, intro-playback-clone, menu-editor-tree,
menu-title-build-clone, mixer-build, os-assets-clone,
phase3-clean, pr186-clean, pr63-resolve-clone,
pr63-resolve2-clone (staged), pr73-resolve-clean,
pushmain-gate-20261027 (untracked node_modules symlink),
save-fix-clean, savefix-clean, sequencer-79-check (DELETED
.env.example, workflows, .gitignore, .gitmodules — deletions in
tree), settings-effects-clean (behind 479), shop-y2k-clean,
skins151-fresh, start-screen-playback-clean, tileset-build-clone,
v53-clone (detached), y2k-skins-fresh (untracked docs/ui-art/).
Sizes for these: measured where named in the task scope
(preset-wiring 870M, daynight 868M, batch-a-resolve 831M,
pushmain-gate 1.1G, menu-stack 1.6G, persona-dialogue 1.3G,
kittember-glow 1.3G, menu-editor-tree 1.2G, painted-wiring 2.0G,
pr73 758M, hex-fix 784M, shop-y2k 739M, y2k-skins-fresh 534M,
yogiferno-title-scene 517M) — each minus its A build dirs.
The rest were not individually sized; their node_modules/dist
are already counted in A.

### D4. Clean-looking but NOT proven re-cloneable (ls-remote checked)

These had clean trees but failed the origin test, so they stay
HELD under "uncertain status = KEEP":

| Size | Path | Why held |
|---|---|---|
| 1.2G | ~/workspace/pr210-gate-clean-20261026/ | Clean tree, branch feature/human-system-batch2-20261026 tracks origin/… — but `git ls-remote origin` returns NO such branch. The branch is not on origin; deleting loses the only copy of that branch state |
| (not measured) | ~/workspace/mochiichao-work/formula-symbols-tree/ | Clean tree, main tracks origin/main — but local HEAD d75a5e7 ≠ origin main be3a9f28 (stale remote-tracking ref). Local state is a superseded main, not current origin main |
| 71M | ~/workspace/mochiichao-work/sa-tools-pull/ | Clean tree, master tracks origin/master (X-Hax/sa_tools) — but local HEAD 59b173c ≠ origin master 7b87229 (stale ref). Superseded master state |
| (not measured) | ~/workspace/mochiichao-work/lintfix-clean2/ | Clean tree but DETACHED HEAD d2954be — no branch to prove origin membership without a fetch (fetch would modify the clone, forbidden in this read-only survey) |
| 870M | ~/workspace/mochiichao-work/preset-wiring-20261026/ | Clean tree but NO upstream configured — push state unproven; prior record also holds it (PR #199 stale partial copy) |

### D5. Other held items

| Size | Path | Note |
|---|---|---|
| 596K | ~/workspace/mochiichao-work/pages-build/preserved-staging/ | Explicitly held per the push-everything job (G1). Never delete |
| 615M | ~/workspace/wiring-work/2026-10-27/garden/ | "Damaged tree" garden repo per the push job (G8 held). Damaged = uncertain = keep |
| ~91M | ~/workspace/get-it-done-20261101/ minus swapfile | Other lane's work: oci 84M, render 5.5M, rocky-rootfs 1.3M, work 980K, mp4 44K, report MD, gate-result.json. Swapfile 2.0G is in A |
| ~202M | ~/workspace/mochiichao-work/tools/ minus venv-rembg/ | Tool sources (FastNoiseLite, WaveFunctionCollapse, dsdecmp, image-editing, ndstool, pkhex, pknx, rot.js) — never pushed per the push job. rot.js/dist 252K is in A |
| ~2M | ~/workspace/title-black-repro/ minus tree/ minus m1.tar.gz | Repro scripts, logs, screenshots. tree/ is in A+C; m1.tar.gz is in C |
| ~30K + 108K | ~/workspace/batch6/ scripts + main/ | Repro scripts + small main/ dir. truemain/ is in A+C; main.tar.gz is in C |
| 93 bytes | ~/workspace/mochiichao-work/sprite-art/icons/*/media-generation-last-upload-handles.json | Tool metadata excluded from batch 1; trivially small, left alone |

### D6. Symlinked node_modules — 0 additional bytes, read carefully

17 symlinks found (maxdepth 4). They add NO bytes beyond their
targets, and deleting a TARGET dir breaks every checkout that
symlinks to it (each would need its own `npm install` after).
- Confirmed real targets (7): batch1-title-anim/repo → yogiferno-title-scene/repo/node_modules (290M, in A);
  menu-pristine-test → menu-layer-fix-work/node_modules (291M, in A);
  slot-gate-20261027 → persona-dialogue-t1/node_modules (350M, in A);
  pushmain-gate-20261027 → preset-wiring-20261026/node_modules (291M, in A);
  trainer-test-scratch, env-pr4-staging/tscheck, dialog-test-scratch
  → wiring-clean/node_modules (361M, in A).
- Confirmed dangling (4, target missing): preset-fix2, batch6/truemain,
  settings-effects-clean, walk-activation-build → all point at
  mochiichao-work/fresh-start/node_modules, which does NOT exist.
  These symlinks themselves are 0-byte links; removing one is
  trivially safe but frees nothing.
- Likely dangling (4): font-fix-tree, font-fix-tree2, font-fix-before-tree
  → pages-build/menu-publish21/node_modules (target absent from the
  build-dir survey); cloud-swap-tree → font-fix-tree2/node_modules
  (a link to a link to a missing target).
- Unknown targets (2): cloud-sine-fix-tree → section-o-pr/node_modules;
  combat-wiring-20261026/phase3-verify → pr210-gate/node_modules.
  Neither target was measured this run.

## E. OLD RUN LOGS — needs Mars's word (NOT safe deletes)

These are bookkeeping, not checkpoints of built work — but they
are also the audit trail, so they need his word, not a bulk
delete. Evidence/audit files that share these directories are
EXCLUDED from this category and stay in D (see below).

| Count | Bytes | Path / pattern | Note |
|---|---|---|---|
| 1,799 files | (subset of 217M) | ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch* | Western-heart per-run check scripts + upstream JSONs |
| 264 files | (subset of 217M) | ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-* | Sprite-art per-run check JSONs |
| 2,561 files | (subset of 217M) | ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-* | Sprite-art per-run check notes |
| 1,348 files | (subset of 217M) | ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-* | Autonomous per-run check JSONs |
| 5,972 files | (subset of 217M) | ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ (the four patterns above) | Whole dir: 14,610 entries, 217M. The four patterns are 5,972 of those entries; the rest are other per-run patterns (ghcheck-*, etc.) plus evidence files |
| 992 files | 7.6M | ~/workspace/mochiichao-work/western-heart-anims/BATCH-*.md | Western-heart per-run summaries (batches 10–1002+). The dir itself is 394M: staging 67M + previews 72M are D (wiring-job staging), BATCH summaries are E |

EXCLUDED from E (evidence files in hidden_files/ — keep, in D):
sprite-art-crystal-m1-audit-20261030.md, sprite-crystal-port-20261031.json/.py,
sprite-crystal-port-recheck-20261031.json/.py,
pr40-repush-20261030/CHECKPOINT-PR40-NO-REPUSH-20261030.md,
sprite-art-gabu150-diff-vs-restored-main-20261029.md, and the
sprite-art-show-and-tell run summaries that record merges and
deliveries (as opposed to pure no-op checks — a bulk pattern
delete cannot tell them apart, which is why E needs Mars's word
and a per-pattern review, not a blind rm).

## What this list does NOT cover

- Build dirs nested deeper than maxdepth 4 (see A1 caveat).
- ~/workspace subdirs not named in the task scope and not drilled
  (the survey prioritized the biggest dirs; smaller dirs were not
  individually classified).
- Live verification of C items (blocked by the GitHub API 403 rate
  limit mid-survey; see B note). C items stay C until that check
  is re-run when the rate limit resets.
- Whether the quota is space-based or file-count-based. Both
  totals are reported so either case is covered: A+B frees ~33 GiB
  AND ~886,000 files. If Mars approves A first, that alone is the
  biggest safe win on both axes, and it touches no work product.

## Suggested order if Mars approves (his call, not this list's)

1. A1 build dirs (~22 GiB, ~886k files) — biggest win, zero work
   content. Reinstall/rebuild restores any of them.
2. A3 tool installs (~8.9 GiB) — re-downloadable; confirm the
   lane's Blender path question first (see A3 note).
3. A4 swapfile (2.0G) — after re-confirming it is not active swap.
4. A2 venv (586M) + A5 chao docs (11M) — small, trivially safe.
5. B verified copies (11 KB) — tiny, but they are the only
   repo-verified local copies; cleaning them completes batch-1
   disc cleanup for those two files.
6. E run logs — only after Mars picks a pattern/age cutoff, and
   only with the evidence files excluded.
7. C items — only after per-file SHA verification promotes them
   to B. Never before.
