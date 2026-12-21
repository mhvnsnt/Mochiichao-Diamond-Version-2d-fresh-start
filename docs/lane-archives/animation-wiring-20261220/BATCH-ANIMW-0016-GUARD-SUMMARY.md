# BATCH ANIMW-0016 GUARD — CHECK SUMMARY

- Run label: animw-0016 GUARD (scheduled mochiichao-animation-wiring-continue run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 01:47 CST scheduled run (2026-12-05 07:47 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, GUARD family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are closed decisions (no segment exists; no segment invented). Upstream has no new candidate file since the 2832 baseline (identical bytes).
- Parallel-lane note: batch 2833 RUN landed during this run by a parallel worker (BATCH-2833-RUN-LAND-SUMMARY.md, 10,851 B, 85 lines, md5 f9e78362078021081e1cf5911c96c96e, observed firsthand). This run claimed no slot and wrote only animw0016-distinct files plus this summary. Rotation position after 2833 RUN is 2834 DANCE.
- Boot note: btime 1796456537 — a VM reboot occurred between the 2832 run (btime 1796448500) and this run; /tmp was wiped (3.1M used at probe time). No lane-home files were lost (counts below match 2832's after-counts plus the parallel 2833 file and this run's probe).

## 1. Gate probes (own series animw-0016a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0016 gate create 1" / "animw-0016 gate append 2", 50 B each, md5 854e59678238699d4a82fdd272d7ecee): /tmp/animw-0016a.txt, ~/animw-0016a.txt, lane-home animw-0016a.txt, goal hidden_files/animw-0016a.txt
- Bulk write: hidden_files/worker-bulk-animw0016.txt, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Boot: btime 1796456537 (new boot since 2832; see boot note above). Disk: 76 percent used / 37G free (/home/hatch 150G, 112G used); /tmp 1 percent used (509M avail). Uptime 6 min at 07:48 UTC, load 3.96/3.08/1.48.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: hidden_files/fetch_upstream_animw0016.py (2,592 B, md5 54ef134173af95d93cbb9a548a0d2b34; dest verified by grep before the fetch ran: line 43 dest = ".../wh_animw0016_fresh_upstream.json"; same 6 candidate dirs, api.github.com only, no redirects).
- Fresh record: hidden_files/wh_animw0016_fresh_upstream.json (9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2832 run0140 baseline, cmp rc=0).
- Per-dir counts (6 dirs, 62 entries total):
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED since 2832: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889). Fresh-start main head UNCHANGED: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432). Neither head touches any of the 6 candidate dirs.
- Open PRs re-verified firsthand this run via the same API route: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566 (hidden_files/animw0016-pages.txt). Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Consequence: no file pulled, no manifest edit, no loader change this run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B, 3,310 lines) — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B, 414 lines) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B, 258 lines) — untouched.
- Previous batches verified firsthand: BATCH-2832-WALK-LAND-SUMMARY.md 13,170 B, 137 lines, md5 8ed2864d3dfd384cf1b552deabb52e50 (post-append file; its self-verification first-write md5 cd88a620... predates its own append line); BATCH-ANIMW-0015-RUN-SUMMARY.md 9,652 B, 78 lines, md5 7eca6f27abf29d57e946dc1ec40e8df6; parallel BATCH-2833-RUN-LAND-SUMMARY.md 10,851 B, 85 lines, md5 f9e78362078021081e1cf5911c96c96e (observed firsthand, not claimed). Mismatches: none.
- Lane-home counts before this file (measured 07:48 UTC, includes 2833 + this run's lane probe): BATCH-*.md 2,716; *-SUMMARY.md 2,712; *-LAND-SUMMARY.md 287; total entries 4,256.
- Staging totals: 58 files (staging 41 / 69,784,272 B + staging-cape-jones 15 / 37,930,757 B + staging-ual2 2 / 7,914,424 B = 115,629,453 B) — match manifest counts exactly. Previews on disk: 209.
- Clips: 128, staged missing 0/128 = 0 percent, previews missing 0/128 = 0 percent (firsthand existence check this run over all 128 clips staged_path and preview fields).
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453, clips_wired 128, previews_rendered 209, pending_actions 3.
- Distinct clip actions: 88. Action vocabulary: 84 entries.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24), A_TPose — see manifest pending_not_wired reasons. No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)

- Script: hidden_files/wh_animw0016_loader_check.mts (1,611 B, 23 lines, md5 465471e8409cb487a09c557d22331cab; GUARD family guard + guard-sword, 3 clips derived from the manifest this run, plus pending/retarget reporting and full both-slot sweep).
- Log: hidden_files/wh_animw0016_loader_check.log (8,972 B, 29 lines, md5 7032e06da63f17e4977d7fedeed8e927), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- GUARD-family resolutions (loader lines exactly as printed):
  human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  human-player guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
  human-npc guard => cmu-guard-13-17 (same as human-player)
  human-npc guard-sword => ual2-guard-sword (same as human-player)
  Exhaustive clip lines: clip guard => cmu-guard-13-17; clip guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png; clip guard-sword => ual2-guard-sword.
- First-resolved guard = cmu-guard-13-17 (trimmed boxing guard hold) for both slots; quat-guard-enter remains wired as the alternate guard-entry clip. Guard-sword is a separate action (ual2-guard-sword sole clip).
- pending intro / attack-kick (from 143_24) / A_TPose => null with reasons present. retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- GUARD family: strict action guard = 2 clips (cmu-guard-13-17, quat-guard-enter) plus guard-sword (ual2-guard-sword, separate action) = 3 distinct previews, all present on disk, all md5/size verified. Supporting previews named in those clips' manifest notes: none in any of the 3 (0 supporting owed). Result: 3/3 = 100 percent PASS (supporting 0/0, none owed).
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822 — PASS. I see a grey stick figure with both forearms raised in front of the face/head, feet planted in a wide staggered stance, torso upright. Consistent with cmu-guard-13-17 (13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM, preview 3236, verified-direct-preview, notes "feet planted, fists up in front of face/chest, torso upright").
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5 6300c69db666290eca34df1d2aceaf60 — PASS. I see an orange mannequin with both fists up at face height, stepping forward, torso upright. Consistent with quat-guard-enter (Punch_Enter, frames 0-20, verified-direct-preview — the guard-entry clip the manifest pending notes describe as "fists up, stepping — wired as guard, not intro").
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b — PASS. I see an orange mannequin in a bent-knee block stance, arms held out and down to the sides, no prop in the render. Consistent with ual2-guard-sword (Sword_Block, frames 0-29, verified-direct-preview, sword-block stance, no prop).

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No Tekken-derived or unclear-origin file pulled or staged. No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

2834 DANCE remains the parallel rotation's next slot. Owed with counts: this check GUARD 3/3 = 100 percent PASS (strict guard 2/2 + guard-sword 1/1; supporting 0/0, none owed); upstream changed 0/62 = 0 percent; loader resolve 88/88 = 100 percent both slots; pending 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Next unwired batch: NONE — inventory fully wired (128/128 = 100 percent of wireable clips; 3 closed pending decisions remain).
