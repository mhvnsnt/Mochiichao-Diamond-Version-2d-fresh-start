# BATCH ANIMW-0008 GUARD — CHECK SUMMARY

- Run label: animw-0008 GUARD (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 00:17 CST scheduled run (2026-12-05 06:17 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, GUARD family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2814 baseline (identical bytes).
- Parallel-lane note: a parallel worker (run0015) was mid-landing batch 2815
  GUARD during this run — its hidden_files fetch script, gate probe, fresh
  upstream JSON (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, identical to
  this run's fresh fetch) and loader log were observed firsthand. This run
  claimed no slot and wrote no 2815/run0015 file; it wrote only
  animw0008-distinct files plus this summary. Rotation position after 2814
  DANCE is 2815 GUARD (parallel lane), then 2816 WALK.

## 1. Gate probes (own series animw-0008a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0008 gate create 1" / "animw-0008 gate append 2", 50 B each,
  md5 dbf43541cf7870835f0dfcd4f9d8d45b):
  /tmp/animw-0008a.txt, ~/animw-0008a.txt,
  lane-home animw-0008a.txt, goal hidden_files/animw-0008a.txt
- Bulk write: hidden_files/worker-bulk-animw0008.txt, 5,500 B,
  md5 23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Boot: btime 1796448500 — same boot as the 2813/2814 runs; no new reboot
  during this run. Disk: 76 percent used / 37G free (/home/hatch 150G,
  112G used); /tmp 8 percent used (476M avail).

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: hidden_files/fetch_upstream_2815_animw0008_land.py (2,593 B, md5
  4d2c53625cff831cb22a6f945d5f0bc0; dest verified by grep before the fetch
  ran; same 6 candidate dirs, api.github.com only, no redirects).
- Fresh record: hidden_files/wh_batch2815_animw0008_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2814 run0010 baseline, same md5, cmp identical rc=0; also identical to the
  parallel run0015 fresh fetch observed this run).
- Per-dir counts (6 dirs, 62 entries total):
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED since 2814:
  39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge
  PR #1889). Fresh-start main head UNCHANGED:
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge
  PR #432). Neither head touches any of the 6 candidate dirs.
- Open PRs re-verified firsthand this run via the same API route: 14 open
  PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429],
  including #428 and #429, both open.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ :
  HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5
  1eb970ce5a18bec7165f016df8238566 (hidden_files/2815-pages-animw0008.txt).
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
- Previous batch verified firsthand: BATCH-2814-DANCE-LAND-SUMMARY.md
  12,355 B, 102 lines, md5 212f9b0695f1ebb3af2bc7b08808cf21;
  BATCH-2813-RUN-LAND-SUMMARY.md md5 a4994392ee50edc481567fdf9bd1ad63.
  Mismatches: none.
- Staging totals: 58 files (staging 41 + staging-cape-jones 15 +
  staging-ual2 2) — match manifest counts. Previews on disk: 209.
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
- Script: hidden_files/wh_batch2815_animw0008_loader_check.mts (1,863 B,
  md5 a84c94d0492669d61d4c51635941c1e0; GUARD family guard + guard-sword,
  3 clips derived from the manifest this run, plus pending/retarget
  reporting and full both-slot sweep).
- Log: hidden_files/wh_batch2815_animw0008_loader_check.log (1,269 B,
  14 lines, md5 1d2af0cce0274617f67d9d9fc3e71434), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent;
  human-npc actions 88 resolve 88/88 = 100 percent.
- GUARD-family resolutions (loader lines exactly as printed):
  human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard
  hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview |
  previews/b2-guard-1317-3236.png
  human-player guard-sword => ual2-guard-sword | Sword_Block | frames 0-29
  | verified-direct-preview | previews/b4-ual2-Sword_Block.png
  human-npc guard => cmu-guard-13-17 (same as human-player)
  human-npc guard-sword => ual2-guard-sword (same as human-player)
  Exhaustive clip lines: clip guard => cmu-guard-13-17; clip guard =>
  quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview |
  previews/b3-quat-Punch_Enter.png; clip guard-sword => ual2-guard-sword.
- Pending: intro => null (reason present); attack-kick (from 143_24) =>
  null (reason present); A_TPose => null (reason present).
  Retarget: pending=128.

## 5. Eye-check — GUARD family, 3 previews / 3 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/b2-guard-1317-3236.png — 343,278 B, md5
   572dbcce1e9e95ced921fd38a9800822, 640x640 — PASS.
   Grey stick figure, feet planted wide, forearms up in front of face/chest,
   torso upright: clear held-guard read. Matches cmu-guard-13-17 /
   13_17 TRIMMED guard hold / frames 3176-3296 TRIM (preview 3236) /
   verified-direct-preview. The whole 13_17 file is a boxing sequence and
   must NOT be used as guard — trim only, per manifest notes.
2. previews/b3-quat-Punch_Enter.png — 380,967 B, md5
   6300c69db666290eca34df1d2aceaf60, 640x640 — PASS.
   Orange mannequin stepping in with both fists raised at face height:
   clear guard-entry read. Matches quat-guard-enter / Punch_Enter /
   frames 0-20 / verified-direct-preview. This is a guard ENTRY, not a held
   guard and NOT a prefight intro (no bow, entry, or taunt), per manifest
   notes.
3. previews/b4-ual2-Sword_Block.png — 390,012 B, md5
   808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 — PASS (on the manifest's own
   description, stated plainly).
   Orange mannequin with knees bent, one arm forward-down and the other
   back, stepping stance. That matches the manifest note for
   ual2-guard-sword / Sword_Block / frames 0-29 ("Sword block stance: knees
   bent, one arm forward-down, other arm back. Sword prop absent; guard arm
   pose only."). Honest limit: this single mid-frame does not show a raised
   blocking arm and there is no sword prop in the render — the PASS rests
   on the pose matching the manifest note, not on a raised-block read.
- Eye-check result: 3/3 PASS. No new previews rendered this run.

## 6. GUARD mapping
- guard (human-player + human-npc) => cmu-guard-13-17, 13_17 (Boxing)
  TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236),
  verified-direct-preview, previews/b2-guard-1317-3236.png (loader
  first-resolved for guard).
- guard (alternate clip, same action) => quat-guard-enter, Punch_Enter,
  frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png.
- guard-sword (human-player + human-npc) => ual2-guard-sword, Sword_Block,
  frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png.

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
- New files this run: /tmp/animw-0008a.txt, ~/animw-0008a.txt,
  lane-home animw-0008a.txt, hidden_files/animw-0008a.txt,
  hidden_files/worker-bulk-animw0008.txt,
  hidden_files/fetch_upstream_2815_animw0008_land.py,
  hidden_files/wh_batch2815_animw0008_fresh_upstream.json,
  hidden_files/2815-pages-animw0008.txt,
  hidden_files/wh_batch2815_animw0008_loader_check.mts,
  hidden_files/wh_batch2815_animw0008_loader_check.log, and this summary.

## 8. Next
- Next batch: NONE until a candidate dir gains a file. Land-series next
  after 2814 DANCE is 2815 GUARD (parallel run0015 lane, not claimed here),
  then 2816 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this
  run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from
  143_24, A_TPose) held with documented reasons (firsthand verified);
  Pages still HTTP 404 — playable/deployable NOT claimed.

## Self-verification (appended after first write)
- Lane-home BATCH count before this file: BATCH-*.md 2689; *-SUMMARY.md 2685; *-LAND-SUMMARY.md 268
animw-0008 final recount: see below
BATCH-*.md 2691; SUMMARY 2687; LAND 269
