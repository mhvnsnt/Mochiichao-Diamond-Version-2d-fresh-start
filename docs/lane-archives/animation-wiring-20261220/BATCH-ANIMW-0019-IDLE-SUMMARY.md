# BATCH ANIMW-0019 IDLE — CHECK SUMMARY

- Run label: animw-0019 IDLE (scheduled mochiichao-animation-wiring-continue run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 02:37 CST scheduled run (2026-12-05 08:37 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, IDLE family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are closed decisions (no segment exists; no segment invented). Upstream has no new candidate file since the animw-0017 baseline (identical bytes).
- Parallel-lane note: batch 2844 SIT landed during this run (BATCH-2844-SIT-LAND-SUMMARY.md, 8,491 B, 84 lines, md5 3654f513ca1c463344205deabb316245, verified firsthand). animw-0018 upstream fetch exists in hidden_files (08:07 UTC, md5 624099ffcbf609e540dd7239aad7c87d, identical baseline) with no animw-0018 summary file on disk; this run used the distinct animw-0019 label and claimed no slot.
- Boot: btime 1796456537 (same boot as animw-0017 and 2844). Disk: 76 percent used / 37G free (/home/hatch 150G, 112G used); /tmp 5 percent used (489M avail).

## 1. Gate probes (own series animw-0019a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0019 gate create 1" / "animw-0019 gate append 2", 50 B each, md5 0a9fb55fec98f4115dd5e4ff03906bdf): /tmp/animw-0019a.txt, ~/animw-0019a.txt, lane-home animw-0019a.txt, goal hidden_files/animw-0019a.txt
- Bulk write: hidden_files/worker-bulk-animw0019.txt, 5,500 B, md5 7af85a2dc46cd3900c77986351a8045b — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0019 write: BATCH-ANIMW-0019* none, hidden_files/*animw0019* none — PASS.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Script: hidden_files/fetch_upstream_animw0019.py (adapted from fetch_upstream_animw0017.py; dest verified by grep before the fetch ran: line 43 dest = ".../wh_animw0019_fresh_upstream.json"; 0 remaining animw0017 references; same 6 candidate dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0019_fresh_upstream.json (9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the animw-0017 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889). Fresh-start main head UNCHANGED: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432).
- Open PRs fresh-start: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 + PR #429 still pending Mars.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (hidden_files/animw0019-pages.txt). Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Consequence: no file pulled, no manifest edit, no loader change this run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B, 3,310 lines) — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B, 414 lines) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B, 258 lines) — untouched.
- Previous batches verified firsthand: BATCH-2844-SIT-LAND-SUMMARY.md 8,491 B, 84 lines, md5 3654f513ca1c463344205deabb316245; BATCH-ANIMW-0017-WALK-SUMMARY.md 10,740 B, 76 lines, md5 e754cc65dfbca8a4ad46495459894299.
- Lane-home counts before this file (measured this run): BATCH-*.md 2,729; *-LAND-SUMMARY.md 298; maxdepth-1 files 4,305; recursive files 5,395. Previews on disk: 209.
- Clips: 128. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 128, previews_rendered 209, pending_actions 3.
- Distinct clip actions: 88. Pending actions still 3, all closed: intro, attack-kick (from 143_24), A_TPose — reasons present 3/3 = 100 percent. No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending, unchanged, by design).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- IDLE staged files: all 14 idle-containing clips' staged files exist with manifest-matching sizes (Quaternius glTF 2,459,987 B x6, UAL2 GLB 7,914,300 B x6, cape-jones 140_06.bvh 2,692,800 B, 140_07.bvh 933,574 B).

## 4. Loader check (bun, exit 0)

- Script: hidden_files/wh_animw0019_loader_check.mts (1,725 B, 23 lines, md5 73dedf7b1b2f311b3443b5285945f8e4; IDLE family idle/idle-hold/idle-foldarms/idle-lantern/idle-lean/idle-shield/idle-ninja/idle-zombie/swim-idle/attack-pistol-idle/attack-spell-idle/attack-sword-idle, plus pending/retarget reporting and full both-slot sweep).
- Log: hidden_files/wh_animw0019_loader_check.log (13,110 B, 58 lines, md5 3060c6ca03143c736a68bdf4b37da051), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- IDLE-family resolutions (identical for both slots):
  idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  idle-hold => quat-idle-hold | Idle_Torch_Loop | frames 0-30 | verified-direct-preview | previews/b3-quat-Idle_Torch_Loop.png
  idle-foldarms => ual2-idle-foldarms | Idle_FoldArms_Loop | frames 0-60 | verified-direct-preview | previews/b4-ual2-Idle_FoldArms_Loop.png
  idle-lantern => ual2-idle-lantern | Idle_Lantern_Loop | frames 0-60 | verified-direct-preview | previews/b4-ual2-Idle_Lantern_Loop.png
  idle-lean => ual2-idle-lean | Idle_Rail_Loop | frames 0-60 | verified-direct-preview | previews/b4-ual2-Idle_Rail_Loop.png
  idle-shield => ual2-idle-shield | Idle_Shield_Loop | frames 0-60 | verified-direct-preview | previews/b4-ual2-Idle_Shield_Loop.png
  idle-ninja => ual2-idle-ninja | NinjaJump_Idle_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-NinjaJump_Idle_Loop.png
  idle-zombie => ual2-idle-zombie | Zombie_Idle_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Idle_Loop.png
  swim-idle => quat-swim-idle | Swim_Idle_Loop | frames 0-80 | verified-direct-preview | previews/b3-quat-Swim_Idle_Loop.png
  attack-pistol-idle => quat-attack-pistol-idle | Pistol_Idle_Loop | frames 0-40 | verified-direct-preview | previews/b3-quat-Pistol_Idle_Loop.png
  attack-spell-idle => quat-attack-spell-idle | Spell_Simple_Idle_Loop | frames 0-50 | verified-direct-preview | previews/b3-quat-Spell_Simple_Idle_Loop.png
  attack-sword-idle => quat-attack-sword-idle | Sword_Idle | frames 0-40 | verified-direct-preview | previews/b3-quat-Sword_Idle.png
  Exhaustive clip lines add: clip idle => cj-idle-140-06 (140_06 cape-jones motion, frames 1-3563, previews/b5-idle-14006-1782.png) and clip idle => cj-idle-140-07 (140_07 cape-jones motion, frames 1-1236, previews/b5-idle-14007-619.png).
- First-resolved idle = quat-idle (manifest index 0) for both slots; cj-idle-140-06 (index 117) and cj-idle-140-07 (index 118) remain wired as alternates at equal verified-direct-preview rank (stable sort, first in manifest order wins). All other idle variants are sole clips for their actions.
- pending intro / attack-kick (from 143_24) / A_TPose => null with reasons present. retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- IDLE family: strict action idle = 3 clips (quat-idle, cj-idle-140-06, cj-idle-140-07) plus idle variants idle-hold, idle-foldarms, idle-lantern, idle-lean, idle-shield, idle-ninja, idle-zombie, swim-idle, attack-pistol-idle, attack-spell-idle, attack-sword-idle = 14 distinct previews, all present on disk, all md5/size verified. Result: 14/14 = 100 percent PASS.
- previews/idle.png — 379,394 B, md5 7805f8f2dfd9ce1098ca8c436e633457 — PASS. I see a gold mannequin standing upright, arms relaxed at sides, head slightly down, feet planted. Consistent with quat-idle (Idle_Loop, frames 0-60, verified-direct-preview, notes "Standing idle, arms relaxed").
- previews/b5-idle-14006-1782.png — 343,531 B, md5 9fd49e42b13fec488e5972404fbf8b12 — PASS. I see a grey stick skeleton standing, arms hanging down at sides, legs in a relaxed stance. Consistent with cj-idle-140-06 (140_06 cape-jones motion, frames 1-3563, verified-direct-preview, standing idle, feet planted, arms relaxed).
- previews/b5-idle-14007-619.png — 346,865 B, md5 c47c9f5c33c5d64b7933f84848fc8762 — PASS. I see a grey stick skeleton standing in a near-identical relaxed stance, arms down. Consistent with cj-idle-140-07 (140_07 cape-jones motion, frames 1-1236, verified-direct-preview).
- previews/b3-quat-Idle_Torch_Loop.png — 374,530 B, md5 88424b7999f5a6c4974cfd1e61a73c06 — PASS. I see the gold mannequin standing with one hand raised cupped at chest height, other hand at side, no prop in render. Consistent with quat-idle-hold (Idle_Torch_Loop, frames 0-30, verified-direct-preview).
- previews/b4-ual2-Idle_FoldArms_Loop.png — 375,261 B, md5 756d86b4ebca081e7f3bf219e361c202 — PASS. I see the gold mannequin standing with arms folded across the chest. Consistent with ual2-idle-foldarms (Idle_FoldArms_Loop, frames 0-60, verified-direct-preview).
- previews/b4-ual2-Idle_Lantern_Loop.png — 383,162 B, md5 70fae520702f8a7189945ade96d96ed2 — PASS. I see the gold mannequin standing with one arm extended forward cupped, other arm at side, no lantern prop. Consistent with ual2-idle-lantern (Idle_Lantern_Loop, frames 0-60, verified-direct-preview).
- previews/b4-ual2-Idle_Rail_Loop.png — 385,373 B, md5 1497af42557eb7cf55fd384c07744fc7 — PASS. I see the gold mannequin leaning forward, both hands down together in front, no rail prop. Consistent with ual2-idle-lean (Idle_Rail_Loop, frames 0-60, verified-direct-preview).
- previews/b4-ual2-Idle_Shield_Loop.png — 376,071 B, md5 a1f8fb2447573d1ce6d4a14983e38a0a — PASS. I see the gold mannequin standing sideways with both hands forward at waist/chest height in a shield-hold pose, no shield prop. Consistent with ual2-idle-shield (Idle_Shield_Loop, frames 0-60, verified-direct-preview).
- previews/b4-ual2-NinjaJump_Idle_Loop.png — 376,085 B, md5 d1b4363e552b972f48ace47f2757c60b — PASS. I see the gold mannequin in a deep crouch, one arm extended sideways, one leg raised bent. Consistent with ual2-idle-ninja (NinjaJump_Idle_Loop, frames 0-48, verified-direct-preview).
- previews/b4-ual2-Zombie_Idle_Loop.png — 393,721 B, md5 e7b9f4c5584822627e392f94bc2bc3b4 — PASS. I see the gold mannequin hunched, head down, arms dangling low. Consistent with ual2-idle-zombie (Zombie_Idle_Loop, frames 0-32, verified-direct-preview).
- previews/b3-quat-Swim_Idle_Loop.png — 377,604 B, md5 2ae3b8687c55bf3a731ec172bdaa6577 — PASS. I see the gold mannequin upright with arms out to the sides, legs below, no water. Consistent with quat-swim-idle (Swim_Idle_Loop, frames 0-80, verified-direct-preview).
- previews/b3-quat-Pistol_Idle_Loop.png — 381,248 B, md5 b9932ee40742a5b50854e8673afff3e5 — PASS. I see the gold mannequin standing with both hands together forward low, head down, no prop. Consistent with quat-attack-pistol-idle (Pistol_Idle_Loop, frames 0-40, verified-direct-preview).
- previews/b3-quat-Spell_Simple_Idle_Loop.png — 368,039 B, md5 16ba3d0e162477582ab2a9f25bba6bf4 — PASS. I see the gold mannequin standing with both hands held forward cupped, no effect. Consistent with quat-attack-spell-idle (Spell_Simple_Idle_Loop, frames 0-50, verified-direct-preview).
- previews/b3-quat-Sword_Idle.png — 383,288 B, md5 368c1a56540dd8ac5581623d1851daa9 — PASS. I see the gold mannequin standing with one hand down at the side in a grip pose, head down, no blade prop. Consistent with quat-attack-sword-idle (Sword_Idle, frames 0-40, verified-direct-preview).

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No Tekken-derived or unclear-origin file pulled or staged. No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

2844 SIT landed via the parallel worker during this run; next land rotation is per parent dispatch. Owed with counts: this check IDLE 14/14 = 100 percent PASS (strict idle 3/3 + variants 11/11); upstream changed 0/62 = 0 percent; loader resolve 88/88 = 100 percent both slots; pending 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Next unwired batch: NONE — inventory fully wired (128/128 = 100 percent of wireable clips; 3 closed pending decisions remain).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 13413 B, md5 to be recorded in run log; manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
