# BATCH-2828 WALK — LAND SUMMARY (run0120, 2026-12-05 01:20 CST autonomous-continue)

Verdict: LANDED. Local-staging-only verification. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only. Playable/deployable NOT claimed (Pages 404 this run).

Rotation: WALK -> RUN -> DANCE -> GUARD. Previous batch 2827 GUARD landed. This batch: 2828 WALK. Next: 2829 RUN. Landing stands by ACTION (WALK).

## Duplicate guard (before any 2828 write, firsthand)
- Lane home `BATCH-2828*`: none (ls: No such file or directory).
- hidden_files `*batch2828*`: none. `*run0120*`: none before my writes.
- Parent files listed separately (not duplicates): ac-0120-bulk.txt, ac-0120a.txt, ac-0120b.txt, fetch_upstream_parent_20261205_0120.py, wh_parent_20261205_0120_fresh_upstream.json.
- Lane-home counts before: BATCH-*.md 2709, *-SUMMARY.md 2705, *-LAND-SUMMARY.md 281, total files 4241.

## Gate probes (my own series run0120, NEW files, create + append, printf with text as argument)
- hidden_files/parent-probe-run0120a.txt: create rc=0, append rc=0, 58 B, md5 11e68d25f7874c9691471607a5aeb380, contents "parent-probe-run0120a create" / "parent-probe-run0120a append". FULL-OK.
- lane home parent-probe-run0120b.txt: create rc=0, append rc=0, 58 B, md5 0778584f5e4e6841a16fcfd69f5e6cf5, contents "parent-probe-run0120b create" / "parent-probe-run0120b append". FULL-OK.
- /tmp/parent-probe-run0120c.txt: create rc=0, append rc=0, 58 B, md5 42ba157792a6090c83dbe94e640c085e, contents "parent-probe-run0120c create" / "parent-probe-run0120c append". FULL-OK.
- ~/parent-probe-run0120d.txt: create rc=0, append rc=0, 58 B, md5 6606ea00e70efefd9b9cb8bfca93c062, contents "parent-probe-run0120d create" / "parent-probe-run0120d append". FULL-OK.
- hidden_files/parent-bulk-run0120.txt: 5500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0. FULL-OK.
- Boot btime 1796448500 (/proc/stat), uptime 1:53 at run start (07:22 UTC), load 1.24/2.35/2.48. Disk: /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M total, 79M used, 434M avail, 16%. Home writes healthy (all probes rc=0).

## Previous-batch verification (stat/md5sum/wc firsthand vs parent claims)
- BATCH-2827-GUARD-LAND-SUMMARY.md: 12351 B, 94 lines, md5 424c172ac28a06dc7f2bfbee8b03dbdb — MATCH (parent: 12351 B / 94 lines / 424c172a).
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d — MATCH (parent: 5fea771b).
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — MATCH (parent: a34f1491).
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH (parent: e0f9940c).
- hidden_files/wh_batch2827_run0115_fresh_upstream.json (baseline): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH (parent: 624099ff).
- hidden_files/wh_parent_20261205_0120_fresh_upstream.json (parent fresh fetch): 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — identical to baseline.
- 5/5 parent claims MATCH from my own measurements.

## Upstream re-verification (fresh fetch, run0120)
- Adapted hidden_files/fetch_upstream_2827_run0115_land.py to NEW hidden_files/fetch_upstream_2828_run0120_land.py (batch label + dest wh_batch2828_run0120_fresh_upstream.json; dest verified by grep before running: line 43 dest = ".../wh_batch2828_run0120_fresh_upstream.json"). Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects.
- Run rc=0. Dest hidden_files/wh_batch2828_run0120_fresh_upstream.json: 9200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries.
- cmp vs 2827 baseline: identical. Changed 0/62 = 0% (per-dir changed 0 in all 6 dirs, by name+sha+size). No new candidate — manifest editing NOT attempted (per scope, read-only stands).
- Main heads (fresh, this run): western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, "Merge pull request #1889 ..."); fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, "Merge pull request #432 ...").
- Open PRs fresh-start: 14 — numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to NEW hidden_files/wh_batch2828_run0120_pages.html: HTTP 404, curl rc=0, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Does NOT serve the game. Playable/deployable NOT claimed.

## Manifest + loader (read-only, derived firsthand)
- Clips total 128, distinct actions 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (matches manifest counts block). Retarget: pending 128/128 (unchanged, by design).
- pending_not_wired 3, reasons present for all 3: intro; attack-kick (from 143_24); A_TPose.
- WALK family derived firsthand from wiring-manifest.json (parent derivation re-verified, MATCH):
  - Strict action walk = 3 clips: quat-walk Walk_Loop frames 0-32 previews/walk.png; cj-walk-02-01 02_01 (cape-jones motion) frames 1-344 previews/b5-walk-0201-173-side.png; cj-walk-07-01 07_01 (cape-jones motion) frames 1-317 previews/b5-walk-0701-159-side.png.
  - WALK family incl. variants (2824 convention) = 7 clips: the 3 above plus quat-crouch-walk Crouch_Fwd_Loop frames 0-48 previews/b3-quat-Crouch_Fwd_Loop.png; quat-walk-formal Walk_Formal_Loop frames 0-32 previews/b3-quat-Walk_Formal_Loop.png; ual2-walk-carry Walk_Carry_Loop frames 0-48 previews/b4-ual2-Walk_Carry_Loop.png; ual2-walk-zombie Zombie_Walk_Fwd_Loop frames 0-32 previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
  - All 7 are verified-direct-preview, characters [human-player, human-npc].
  - Supporting previews named in those clips' manifest notes (regex for previews/ paths in notes): none in any of the 7 (0 supporting owed).
- Loader check: NEW hidden_files/wh_batch2828_run0120_loader_check.mts (WALK family filter actions ["walk","crouch-walk","walk-formal","walk-carry","walk-zombie"], exhaustive clip lines for all, pending intro/attack-kick/A_TPose, retarget counts, absolute paths), run with /opt/hatch-image/bin/bun run, rc=0, log hidden_files/wh_batch2828_run0120_loader_check.log (2504 B, md5 de36fc4dd23d7da50f1c77d8e78edc42; .mts 1937 B, md5 a8a3a9b1059cce8e9fecd64220c30f90). Log verbatim:

```
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
human-player crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png
human-player walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png
human-player walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png
human-player walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png
human-npc walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
human-npc crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png
human-npc walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png
human-npc walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png
human-npc walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png
clip walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
clip crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png
clip walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png
clip walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png
clip walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png
clip walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png
clip walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128
```

## WALK eye-check (every WALK-family primary preview viewed directly; supporting frames in notes: none)
1. previews/walk.png — 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640 PNG. I see an orange mannequin mid-stride on a grey floor, one leg forward / one back, arms down at sides swinging, head slightly down. Consistent with quat-walk (Walk_Loop, frames 0-32, verified-direct-preview, notes "Walk stride, one leg forward / one back"). PASS.
2. previews/b5-walk-0201-173-side.png — 319455 B, md5 c467137825e49f00278b72c3183fd784, 640x640 PNG. I see a grey stick figure in side view mid-stride, one leg forward / one back, arms swinging. Consistent with cj-walk-02-01 (02_01 (cape-jones motion), frames 1-344, preview frame 173 side, verified-direct-preview, notes "Mid-stride walk at Blender frame 173 (side): one leg forward, one back, arms swinging"). PASS.
3. previews/b5-walk-0701-159-side.png — 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640 PNG. I see a grey stick figure in side view mid-stride, one leg forward / one back. Consistent with cj-walk-07-01 (07_01 (cape-jones motion), frames 1-317, preview frame 159 side, verified-direct-preview, notes "Mid-stride walk at Blender frame 159 (side): one leg forward, one back"). PASS.
4. previews/b3-quat-Crouch_Fwd_Loop.png — 384484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640 PNG. I see an orange mannequin in a deep crouch, knees bent, torso leaning forward, hands down near the knees, feet staggered mid-stride. Consistent with quat-crouch-walk (Crouch_Fwd_Loop, frames 0-48, verified-direct-preview, notes "Crouched forward-moving pose: knees bent, torso leaning forward, mid-stride. Distinct from crouch idle (static deep crouch)"). PASS.
5. previews/b3-quat-Walk_Formal_Loop.png — 381257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640 PNG. I see an orange mannequin upright and stiff mid-stride, arms held at sides, one leg forward. Consistent with quat-walk-formal (Walk_Formal_Loop, frames 0-32, verified-direct-preview, notes "Formal walk: upright, stiff, arms at sides, one leg forward — a formal/stiff gait, distinct from the relaxed Walk_Loop"). PASS.
6. previews/b4-ual2-Walk_Carry_Loop.png — 386824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640 PNG. I see an orange mannequin mid-stride with both hands raised forward and cupped as if carrying, no carried object visible. Consistent with ual2-walk-carry (Walk_Carry_Loop, frames 0-48, verified-direct-preview, notes "Carry walk: mid-stride, both hands forward cupped as if carrying. Carried object absent; hand pose + stride only"). PASS.
7. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640 PNG. I see an orange mannequin hunched with head down, arms hanging forward-down, legs in a shambling stagger. Consistent with ual2-walk-zombie (Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview, notes "Zombie walk: hunched shambling stride, arms forward-down"). PASS.
- Eye-check result: 7/7 PASS = 100% (supporting 0/0, none owed).

## WALK mapping (from loader log this run)
- playClip winner action walk: human-player -> quat-walk (Walk_Loop, frames 0-32); human-npc -> quat-walk (same). First-resolved among the 3 walk clips (all verified-direct-preview, equal rank, manifest order).
- playClip winner action crouch-walk: human-player -> quat-crouch-walk (Crouch_Fwd_Loop, frames 0-48); human-npc -> quat-crouch-walk (same). Sole crouch-walk clip.
- playClip winner action walk-formal: human-player -> quat-walk-formal (Walk_Formal_Loop, frames 0-32); human-npc -> quat-walk-formal (same). Sole walk-formal clip.
- playClip winner action walk-carry: human-player -> ual2-walk-carry (Walk_Carry_Loop, frames 0-48); human-npc -> ual2-walk-carry (same). Sole walk-carry clip.
- playClip winner action walk-zombie: human-player -> ual2-walk-zombie (Zombie_Walk_Fwd_Loop, frames 0-32); human-npc -> ual2-walk-zombie (same). Sole walk-zombie clip.
- Wired walk clips that do not win: cj-walk-02-01 (02_01 (cape-jones motion), frames 1-344) and cj-walk-07-01 (07_01 (cape-jones motion), frames 1-317) — alternate walk sources in the INDEX.json walk slot per their manifest notes (02_01 + 07_01); quat-walk wins as first-resolved at equal verification rank. Both remain wired and eye-checked PASS this run.

## System state
- Boot btime 1796448500, uptime 1:54 at land-file write (2026-12-05 07:22 UTC / 01:22 CST), load 1.73/2.29/2.45. Disk /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M, 79M used, 434M avail, 16%. Home writes healthy (all probes rc=0).

## Guardrails held
PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched. No held items decided. No proprietary files shipped. Printf lesson honoured (printf with text as argument, no percent sign in format string).

## Next batch
2829 RUN (rotation WALK -> RUN -> DANCE -> GUARD). Owed with counts: this batch WALK 7/7 primary clips eye-checked = 100% PASS (supporting 0/0, none owed); upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending_not_wired 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Owed next: 2829 RUN land (1 batch), then rotation continues. Pages still 404 (1/1 check this run = not deployable; playable/deployable NOT claimed).

Self-verification PENDING
Self-verification correction (appended, NEW file only): first-write verified 14698 B, 105 lines, md5 3787a23ef41543139d2b55e53d136996; after-counts BATCH-*.md 2710 (was 2709, +1 this file), *-SUMMARY.md 2706 (was 2705, +1 this file), *-LAND-SUMMARY.md 282 (was 281, +1 this file), total files 4243 (was 4241; +1 parent-probe-run0120b.txt, +1 this file); manifest md5s unchanged (wiring-manifest.json 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c). PENDING line above stands as written; this line corrects it to VERIFIED.
