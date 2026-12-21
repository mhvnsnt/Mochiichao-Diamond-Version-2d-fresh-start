# BATCH ANIMW-0013 RUN — CHECK SUMMARY

- Run label: animw-0013 RUN (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 01:07 CST scheduled run (2026-12-05 07:07 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, RUN family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2824 baseline (identical bytes).
- Parallel-lane note: batch 2825 RUN landed during this run by a parallel
  worker (BATCH-2825-RUN-LAND-SUMMARY.md, 9,498 B, 91 lines, md5
  00582c7b6e04c20f76e318dd974ceec8, mtime 2026-12-05 07:08 UTC, observed
  firsthand). This run claimed no slot and wrote no 2825/run0105 file; it
  wrote only animw0013-distinct files plus this summary. Rotation position
  after 2824 WALK is 2825 RUN (parallel lane), then 2826 DANCE.

## 1. Gate probes (own series animw-0013a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0013 gate create 1" / "animw-0013 gate append 2", 50 B each,
  md5 bfb6137f307996ff202cf0cd46ab4367):
  /tmp/animw-0013a.txt, ~/animw-0013a.txt,
  lane-home animw-0013a.txt, goal hidden_files/animw-0013a.txt
- Bulk write: hidden_files/worker-bulk-animw0013.txt, 5,500 B,
  md5 d7bd35ee91364b43ae0c79c7656e14c1 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Boot: btime 1796448500 — same boot as the 2824/2825 runs; no new reboot
  during this run. Disk: 76 percent used / 37G free (/home/hatch 150G,
  112G used); /tmp 15 percent used (440M avail).

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: hidden_files/fetch_upstream_animw0013_land.py (2,612 B, md5
  358fb11e4efdf2825d369153006e5bfa; dest verified by grep before the fetch
  ran; same 6 candidate dirs, api.github.com only, no redirects).
- Fresh record: hidden_files/wh_animw0013_fresh_upstream.json
  (9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical
  to the 2824 run0100 baseline, to the animw-0012 fresh fetch, to the
  parallel 2825 run0105 fetch, and to the parent 0105 fetch, same md5,
  cmp identical rc=0 against all four).
- Per-dir counts (6 dirs, 62 entries total):
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED since 2824:
  39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge
  PR #1889). Fresh-start main head UNCHANGED:
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge
  PR #432). Neither head touches any of the 6 candidate dirs.
- Open PRs re-verified firsthand this run via the same API route: 14 open
  PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429],
  including #428 and #429, both open.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ :
  HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5
  1eb970ce5a18bec7165f016df8238566 (hidden_files/animw0013-pages.txt).
  Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT
  claimed.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B,
  3,310 lines) — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B, 414 lines)
  — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B, 258
  lines) — untouched.
- Previous batches verified firsthand: BATCH-2824-WALK-LAND-SUMMARY.md
  16,496 B, 106 lines, md5 30ee6f345ea53820c67a40e25e331565;
  BATCH-ANIMW-0012-GUARD-SUMMARY.md 10,881 B, 185 lines, md5
  7d4e21f0ee6bc018b3725e8118fd071f;
  BATCH-ANIMW-0011-RUN-SUMMARY.md 10,655 B, 184 lines, md5
  dd14411644f281c9949a26a1b886f4fa; parallel
  BATCH-2825-RUN-LAND-SUMMARY.md 9,498 B, 91 lines, md5
  00582c7b6e04c20f76e318dd974ceec8 (observed firsthand, not claimed).
  Mismatches: none.
- Staging totals: 58 files (staging 41 / 69,784,272 B +
  staging-cape-jones 15 / 37,930,757 B + staging-ual2 2 / 7,914,424 B)
  — match manifest counts. Previews on disk: 209.
  Retargeted files on disk: 818.
- Clips: 128, staged missing 0/128 = 0 percent, previews missing 0/128 =
  0 percent (firsthand existence check this run over all 128 clips
  staged_path and preview fields).
- Verification mix: verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209, pending_actions 3.
- Distinct clip actions: 88. Action vocabulary: 84 entries.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24),
  A_TPose — see manifest pending_not_wired reasons. No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent;
  clips 128; actions resolving per slot 88/88 = 100 percent (both slots,
  see loader sweep); pending 3 held with reasons; retarget 0/128 =
  0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)
- Script: hidden_files/wh_animw0013_loader_check.mts (2,074 B, md5
  e5f1e690793dcdf2a0e9e860ac4fe82b; RUN family run + jog, 3 clips derived
  from the manifest this run, plus sprint spot-check, pending/retarget
  reporting and full both-slot sweep).
- Log: hidden_files/wh_animw0013_loader_check.log (1,058 B, 15 lines, md5
  60bf4be93422f7c21d46435f6152cd8b), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent;
  human-npc actions 88 resolve 88/88 = 100 percent.
- RUN-family resolutions (loader lines exactly as printed):
  human-player run => quat-run | Sprint_Loop | frames 0-16 |
  verified-direct-preview | previews/run.png
  human-player jog => quat-jog | Jog_Fwd_Loop | frames 0-22 |
  verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png
  human-npc run => quat-run (same as human-player)
  human-npc jog => quat-jog (same as human-player)
  Exhaustive clip lines: clip run => quat-run; clip jog => quat-jog;
  clip run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 |
  verified-direct-preview | previews/b5-run-0203-88-side.png.
  Spot sprint => null, reason null (no clip, no pending record — as printed).
- Pending: intro => null (reason present); attack-kick (from 143_24) =>
  null (reason present); A_TPose => null (reason present).
  Retarget: pending=128.

## 5. Eye-check — RUN family, 3 previews / 3 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/run.png — 375,270 B, md5
   448f38ba530accb837cbf80d920beece, 640x640 — PASS.
   I see a gold/orange mannequin leaning forward with head down, one leg
   planted forward and bent, the other trailing lifted behind with knee
   bent, arms bent pumping close to the chest: clear sprint/run read.
   Matches quat-run / Sprint_Loop / frames 0-16 / verified-direct-preview.
2. previews/b3-quat-Jog_Fwd_Loop.png — 375,217 B, md5
   21f7f64b657adb00ff037103f3517723, 640x640 — PASS.
   I see the same mannequin in a jogging stride, arms bent pumping, legs
   in a wider split stride with one leg reaching down-forward and the
   other extended back: clear jog read, distinct from walk. Visually
   close to the sprint frame (same rig/render), which is noted plainly.
   Matches quat-jog / Jog_Fwd_Loop / frames 0-22 / verified-direct-preview.
3. previews/b5-run-0203-88-side.png — 332,679 B, md5
   f181f997392b69949674b4c00ca00eec, 640x640 — PASS.
   I see a grey stick figure in side view, wide running stride with
   elbows bent pumping, one leg reaching down-forward and the other
   extended back: clear run read. Matches cj-run-02-03 / 02_03
   (cape-jones motion) / frames 1-174 / verified-direct-preview.
- Eye-check result: 3/3 = 100 percent PASS. No new previews rendered this run.

## 6. RUN mapping
- run (human-player + human-npc) => quat-run, Sprint_Loop, frames 0-16,
  verified-direct-preview, previews/run.png (loader first-resolved for run).
- run (alternate clip, same action) => cj-run-02-03, 02_03 (cape-jones
  motion), frames 1-174, verified-direct-preview,
  previews/b5-run-0203-88-side.png.
- jog (human-player + human-npc) => quat-jog, Jog_Fwd_Loop, frames 0-22,
  verified-direct-preview, previews/b3-quat-Jog_Fwd_Loop.png.

## 7. Guardrails kept
- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits,
  no deletions, no overwrites. wiring-manifest.json, INVENTORY.md,
  wiring-loader.ts untouched (upstream 0 changed, so check-only run with
  NO manifest change). No repo was touched. No work-clone git changes,
  no src/assets/ changes.
- No Tekken-derived or unclear-origin material pulled/wired/staged for
  public push; CMU/open or Quaternius CC0 motion only, local staging only.
  No new file pulled this run (0 new files). No payments, no Kaggle
  notebook/dataset creation, no paid tools.
- New files this run: /tmp/animw-0013a.txt, ~/animw-0013a.txt,
  lane-home animw-0013a.txt, hidden_files/animw-0013a.txt,
  hidden_files/worker-bulk-animw0013.txt,
  hidden_files/fetch_upstream_animw0013_land.py,
  hidden_files/wh_animw0013_fresh_upstream.json,
  hidden_files/animw0013-pages.txt,
  hidden_files/wh_animw0013_loader_check.mts,
  hidden_files/wh_animw0013_loader_check.log, and this summary.

## 8. Next
- Next batch: NONE until a candidate dir gains a file. Land-series next
  after 2825 RUN is 2826 DANCE (parallel lane, not claimed here).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this
  run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from
  143_24, A_TPose) held with documented reasons (firsthand verified);
  Pages still HTTP 404 — playable/deployable NOT claimed.

## Self-verification (appended after first write)
- Lane-home BATCH count at run start: BATCH-*.md 2704; *-SUMMARY.md 2700; *-LAND-SUMMARY.md 278. Before this file (after parallel 2825 landed): BATCH-*.md 2705; *-SUMMARY.md 2701; *-LAND-SUMMARY.md 279.
animw-0013 final recount: BATCH-*.md 2706; SUMMARY 2702; LAND 279; first-write 10817 B, 186 lines, md5 9070cde2725b1c9346bc4e409a2e69cf
