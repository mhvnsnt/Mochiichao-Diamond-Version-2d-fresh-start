# BATCH ANIMW-0437 HIT-REACTIONS — CHECK SUMMARY

- Run label: animw-0437 HIT-REACTIONS (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-28 04:37 CST (2026-11-28 10:37 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, hit/reaction
  family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2764 run0435 baseline (identical bytes).
- Parallel-lane note: batch 2764 WALK was in-flight under the
  autonomous-continue lane (worker run0435) when this run started and landed
  during it (BATCH-2764-WALK-LAND-SUMMARY.md, 13,120 B, md5
  3b334d3c0098f5d22b58bcfe835bedad, mtime 2026-11-28 10:37:59 UTC, read
  header firsthand). This run claimed no slot and wrote no run0435 file.

## 1. Gate probes (own series animw-0437a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0437a gate create 1" / "animw-0437a gate append 2", 52 B each,
  md5 9a44e63e5158fc5f7d726bf68021db0d):
  /tmp/animw-0437a.txt, ~/animw-0437a.txt,
  lane-home animw-0437a.txt, goal hidden_files/animw-0437a.txt
- Bulk write: hidden_files/worker-bulk-animw0437.txt, 5,500 B,
  md5 4d7369bf5176fd1ae39bb78d2f56c7e7 — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: btime 1795858388 — same boot as the 2763/2764 runs; no new reboot
  during this run. Disk: 76 percent used / 36G free.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: wh_batch_animw0437_check_run.py (3,793 B, md5
  9476a5d1fa07e4fc7bffebbb1c077e35; adapted from the animw0427 script;
  baseline = 2764 run0435 fresh file).
- Fresh record: hidden_files/wh_batchanimw0437_land_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2764 run0435 baseline, same md5).
- Head/PRs: hidden_files/wh_batchanimw0437_head_prs.json (657 B, md5
  af1d3d1efa2d7c80ae1f64cff6c2b8cb).
- Entry-level comparison (name/sha/size/type, normalized) vs 2764 run0435
  baseline: ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors. Changed: 0/62 =
  0 percent.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head UNCHANGED since 2764: 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a
  (2026-11-27T22:08:24Z, Merge PR #1868). Open PRs observed: 34.
  No candidate-dir change — no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B) —
  UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) — untouched.
- Clips: 128, 0 missing staged_path, 0 missing preview. Previews: 209 present.
- Verification mix: verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24),
  A_TPose — see manifest pending_not_wired reasons.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent;
  clips 128; actions resolving per slot 88/88 = 100 percent (both slots,
  see loader sweep); pending 3 held with reasons; retarget 0/128 =
  0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw0437_loader_check.mts (2,146 B, md5
  c405d84eb90f665d280c2a27cab72b21; fresh for this run; hit family +
  spot-check set + full both-slot sweep).
- Log: wh_batch_animw0437_loader_check.log (7,014 B, md5
  b56b44ebdacf699b8224f4b295a0b493), exit 0.
- clips: 128, actions human-player: 88, actions human-npc: 88
- Hit-family resolutions (all as required):
  hit => quat-hit | Hit_Chest | 0-8 | partial-direct-preview
  hit-knockback => ual2-hit-knockback | Hit_Knockback | 0-20 | verified-direct-preview
  reaction-anger => cj-reaction-anger-18-10 | 18_10 | 1-1806 (preview 1522) | verified-direct-preview
  reaction-laugh => cj-reaction-laugh-13-14 | 13_14 | 1-2425 (preview 1168) | verified-direct-preview
  reaction-yes => ual2-reaction-yes | Yes | 0-60 | partial-direct-preview
  reaction-no => ual2-reaction-no | Idle_No_Loop | 0-60 | partial-direct-preview
- Hit-family clips exhaustive: 7 clips across 6 actions (hit x2 incl.
  quat-hit-head Hit_Head 0-10 partial, hit-knockback, reaction-anger,
  reaction-laugh, reaction-yes, reaction-no).
- Spot-checks (all as required): run, walk, idle, dance, guard resolve to
  their settled clips; intro / attack-kick (from 143_24) / A_TPose => null
  with their documented pendingReasons.
- Full sweep: human-player 88/88 = 100 percent, human-npc 88/88 =
  100 percent.

## 5. Eye-check — HIT/REACTION family, 7 previews / 7 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/hit.png — ce24ff2e, 382,468 B — CONSISTENT (partial stays).
   Gold mannequin standing, head bowed, arms hanging: a recoil/flinch
   settle frame. Single frame cannot show the 0-8-frame snap; record is
   partial-direct-preview and stays partial. No upgrade claimed.
2. previews/b3-quat2-Hit_Head-0_75.png — 4355e1af, 379,490 B — CONSISTENT
   (partial stays). Same bowed-head standing read as Hit_Chest at the
   0.75 beat; record partial-direct-preview, stays partial.
3. previews/b4-ual2-Hit_Knockback.png — 5120d85e, 382,350 B — PASS.
   Mannequin knocked down on the ground, legs out, propped on one arm:
   clear knockback/down read. Matches verified-direct-preview record.
4. previews/b2-anger-1810-1522.png — cfa7afe3, 341,767 B — PASS.
   Stick figure, one fist raised bent near head height, other arm extended:
   animated angry-gesture read. Matches verified-direct-preview record.
5. previews/b2-laugh-1314-1168.png — c7badb48, 336,588 B — PASS.
   Stick figure, both arms thrown wide/up, head tilted: exuberant laugh
   gesture read. Matches verified-direct-preview record.
6. previews/b7-ual2-Idle_No_Loop-14-front.png — 42295d71, 384,635 B —
   CONSISTENT (partial stays). Front standing idle; the head-shake beat
   (frames ~10-30) is motion a single front frame cannot show. Record
   partial-direct-preview with documented shake beat; stays partial.
7. previews/b4-ual2-Yes-0_25.png — 4508ffa5, 374,202 B — CONSISTENT
   (partial stays). Mannequin with one fist raised in front in a
   fist-pump/affirmative beat, turned stance. Record
   partial-direct-preview; stays partial.
- Eye-check: 7/7 = 100 percent consistent with records (3 verified PASS
  outright; 4 partials confirmed consistent and left partial — no
  verification upgrade claimed from single frames).

## 6. System state
- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used);
  /tmp tmpfs 512M total, 19M used, 494M available (4 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ :
  HTTP 404, 9,115 B (GitHub Pages Site not found), md5
  1eb970ce5a18bec7165f016df8238566, checked firsthand this run. Pages
  still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## 7. Guardrails kept
- Local staging only. No GitHub push, no work-clone git changes,
  no src/assets/ changes, no clobbering other lanes. No file pulled
  (upstream identical). No payments, no Kaggle, no paid tools.
- No Tekken-derived or unclear-origin file touched; the 3 pending
  actions stay unwired (closed decisions, no segment invented).
- No collapse during this run. Boot unchanged (btime 1795858388).
- New files this run: animw-0437a.txt (4 paths), hidden_files/
  worker-bulk-animw0437.txt, wh_batch_animw0437_check_run.py,
  wh_batch_animw0437_loader_check.mts, wh_batch_animw0437_loader_check.log,
  hidden_files/wh_batchanimw0437_land_fresh_upstream.json,
  hidden_files/wh_batchanimw0437_head_prs.json,
  /tmp/animw0437-pages.html, and this summary.

## 8. Next
- Next unwired batch: NONE — appears only when a candidate dir gains a file.
- Next run: re-verify upstream vs this run's animw-0437 baseline; eye-check
  the next un-checked family (e.g. farm / interact / cast).
- Owed: retarget 0/128 = 0 percent (all pending); pending_not_wired 3 held
  with documented reasons; Pages still 404 — live deploy/playtest not claimed.
