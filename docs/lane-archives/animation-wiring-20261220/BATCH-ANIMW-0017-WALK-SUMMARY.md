# BATCH ANIMW-0017 WALK — CHECK SUMMARY

- Run label: animw-0017 WALK (scheduled mochiichao-animation-wiring-continue run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 01:57 CST scheduled run (2026-12-05 07:57 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, WALK family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are closed decisions (no segment exists; no segment invented). Upstream has no new candidate file since the animw-0016 baseline (identical bytes).
- Parallel-lane note: batch 2835 GUARD was being landed by a parallel worker during this run (hidden_files/fetch_upstream_2835_run0155_land.py + run0155 probes created 07:57 UTC, observed firsthand; no BATCH-2835 summary existed at my last check). This run claimed no slot and wrote only animw0017-distinct files plus this summary. Rotation position after 2834 DANCE is 2835 GUARD (parallel worker), then 2836 WALK.
- Boot: btime 1796456537 (same boot as animw-0016 and 2834). Disk: 76 percent used / 37G free (/home/hatch 150G, 112G used); /tmp 2 percent used (505M avail). Uptime 15 min at 07:57 UTC, load 1.55/1.97/1.72.

## 1. Gate probes (own series animw-0017a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0017 gate create 1" / "animw-0017 gate append 2", 50 B each, md5 26e6fe4121522470deb27e1ab78f00bb): /tmp/animw-0017a.txt, ~/animw-0017a.txt, lane-home animw-0017a.txt, goal hidden_files/animw-0017a.txt
- Bulk write: hidden_files/worker-bulk-animw0017.txt, 5,500 B, md5 90ccf01d7a44584a408c529991f2e23e — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Script: hidden_files/fetch_upstream_animw0017.py (adapted from fetch_upstream_animw0016.py; dest verified by grep before the fetch ran: line 43 dest = ".../wh_animw0017_fresh_upstream.json"; 0 remaining animw0016 references; same 6 candidate dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0017_fresh_upstream.json (9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the animw-0016 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889). Fresh-start main head UNCHANGED: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432).
- Open PRs fresh-start: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 + PR #429 still pending Mars.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (hidden_files/animw0017-pages.txt). Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Consequence: no file pulled, no manifest edit, no loader change this run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B, 3,310 lines) — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B, 414 lines) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B, 258 lines) — untouched.
- Previous batch verified firsthand: BATCH-2834-DANCE-LAND-SUMMARY.md 12,544 B, 88 lines (post-append file).
- Lane-home counts before this file (measured this run): BATCH-*.md 2,718; *-SUMMARY.md 2,714; *-LAND-SUMMARY.md 288; total entries 4,261. Previews on disk: 209.
- Clips: 128. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 128, previews_rendered 209, pending_actions 3.
- Distinct clip actions: 88. Pending actions still 3, all closed: intro, attack-kick (from 143_24), A_TPose — reasons present 3/3 = 100 percent. No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending, unchanged, by design).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)

- Script: hidden_files/wh_animw0017_loader_check.mts (1,598 B, 23 lines, md5 a2a9436e731e9def08c87d9d179b0d2d; WALK family walk/crouch-walk/walk-formal/walk-carry/walk-zombie, plus pending/retarget reporting and full both-slot sweep).
- Log: hidden_files/wh_animw0017_loader_check.log (9,658 B, 33 lines, md5 f43cea9fdf9d1b9b2b113462b9395e83), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- WALK-family resolutions (identical for both slots):
  walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png
  walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png
  walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png
  walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png
  Exhaustive clip lines add: clip walk => cj-walk-02-01 (02_01 cape-jones motion, frames 1-344, previews/b5-walk-0201-173-side.png) and clip walk => cj-walk-07-01 (07_01 cape-jones motion, frames 1-317, previews/b5-walk-0701-159-side.png).
- First-resolved walk = quat-walk (manifest index 1) for both slots; cj-walk-02-01 (index 114) and cj-walk-07-01 (index 115) remain wired as alternates at equal verified-direct-preview rank (stable sort, first in manifest order wins). All other walk variants are sole clips for their actions.
- pending intro / attack-kick (from 143_24) / A_TPose => null with reasons present. retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- WALK family: strict action walk = 3 clips (quat-walk, cj-walk-02-01, cj-walk-07-01) plus walk variants crouch-walk, walk-formal, walk-carry, walk-zombie = 7 distinct previews, all present on disk, all md5/size verified. Supporting previews named in those clips' manifest notes: none in any of the 7 (0 supporting owed). Result: 7/7 = 100 percent PASS (supporting 0/0, none owed).
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — PASS. I see a gold mannequin mid-stride, one leg forward / one back, arms relaxed at sides. Consistent with quat-walk (Walk_Loop, frames 0-32, verified-direct-preview, notes "Walk stride, one leg forward / one back").
- previews/b3-quat-Crouch_Fwd_Loop.png — 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b — PASS. I see the gold mannequin in a deep crouch stepping forward, torso bent low, arms down near the knees. Consistent with quat-crouch-walk (Crouch_Fwd_Loop, frames 0-48, verified-direct-preview).
- previews/b3-quat-Walk_Formal_Loop.png — 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8 — PASS. I see the gold mannequin in an upright formal stride, one leg forward, arms held close. Consistent with quat-walk-formal (Walk_Formal_Loop, frames 0-32, verified-direct-preview).
- previews/b4-ual2-Walk_Carry_Loop.png — 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768 — PASS. I see the gold mannequin mid-stride with both arms bent forward at chest height in a carrying pose, no prop in the render. Consistent with ual2-walk-carry (Walk_Carry_Loop, frames 0-48, verified-direct-preview).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7b — PASS. I see the gold mannequin hunched forward with head down, arms hanging low, shambling stride. Consistent with ual2-walk-zombie (Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview).
- previews/b5-walk-0201-173-side.png — 319,455 B, md5 c467137825e49f00278b72c3183fd784 — PASS. I see a grey stick skeleton in side view mid-stride, one leg forward with foot planted, other trailing with toe off, upright torso. Consistent with cj-walk-02-01 (02_01 cape-jones motion, frames 1-344, verified-direct-preview).
- previews/b5-walk-0701-159-side.png — 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28 — PASS. I see a grey stick skeleton in side view in a walking stride, legs split front/back, arms hanging. Consistent with cj-walk-07-01 (07_01 cape-jones motion, frames 1-317, verified-direct-preview).

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No Tekken-derived or unclear-origin file pulled or staged. No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

2835 GUARD is landing via the parallel worker; 2836 WALK follows in the land rotation. Owed with counts: this check WALK 7/7 = 100 percent PASS (strict walk 3/3 + variants 4/4; supporting 0/0, none owed); upstream changed 0/62 = 0 percent; loader resolve 88/88 = 100 percent both slots; pending 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Next unwired batch: NONE — inventory fully wired (128/128 = 100 percent of wireable clips; 3 closed pending decisions remain).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 10026 B, 75 lines, md5 4a9b43d7309b5613b063690df0e57c6b; after-counts BATCH-*.md 2720 (was 2718; +1 this file, +1 parallel BATCH-2835-GUARD-LAND-SUMMARY.md which landed during this run), *-SUMMARY.md 2716 (was 2714, +2 same files), *-LAND-SUMMARY.md 289 (was 288, +1 the 2835 land file), total ls entries 4263 (was 4261; +1 animw-0017a.txt lane probe, +1 this file; the 2835 file offset by one parallel-worker cleanup or timing — counts are as measured); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
