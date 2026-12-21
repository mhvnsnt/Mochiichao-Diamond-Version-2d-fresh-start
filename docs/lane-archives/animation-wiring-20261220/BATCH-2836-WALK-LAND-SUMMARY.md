# BATCH 2836 WALK — LAND SUMMARY (run0200, 2026-12-05 02:00 CST autonomous-continue)

Verdict: LANDED — local-staging-only verification, all checks pass firsthand in this worker session.
Rotation: 2835 GUARD -> 2836 WALK -> next 2837 RUN.
Scope held: NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only. Playable/deployable NOT claimed.

## 1. Duplicate guard (before any 2836 write)
- lane home BATCH-2836*: none (ls rc=2, No such file or directory) — 0 pre-existing.
- hidden_files *batch2836* and *run0200*: none before this run's writes.
- Lane-home counts before (own ls): BATCH-*.md 2720, *-SUMMARY.md 2716, *-LAND-SUMMARY.md 289, total ls entries 4263.

## 2. Gate probes (series run0200, create + append, printf '%s\n' with text as argument)
- hidden_files/parent-probe-run0200a.txt: create rc=0, append rc=0, 44 B, md5 8f1207501afe9d355b7269499b679f17, contents "probe run0200a create" / "probe run0200a append".
- lane-home parent-probe-run0200b.txt: create rc=0, append rc=0, 44 B, md5 74188eea298a8538a0f466bd09869b9d, contents "probe run0200b create" / "probe run0200b append".
- /tmp/parent-probe-run0200c.txt: create rc=0, append rc=0, 44 B, md5 41b5d106586db97b2c8459d9d5e17ed4, contents "probe run0200c create" / "probe run0200c append".
- ~/parent-probe-run0200d.txt: create rc=0, append rc=0, 44 B, md5 e17a29497130fe47502cf12e54cf4ed1, contents "probe run0200d create" / "probe run0200d append".
- hidden_files/parent-bulk-run0200.txt: rc=0, 5500 B exactly, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Boot btime 1796456537 (/proc/stat). Date 2026-12-05 08:02:27 UTC. Disk: /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M total, 11M used, 502M avail, 3%.

## 3. Previous-batch verification (firsthand stat/md5sum/wc vs brief claims)
- BATCH-2835-GUARD-LAND-SUMMARY.md: 10174 B, 91 lines, md5 b39f1ec73ae198d72cc7806f09dddf58 — MATCH.
- wiring-manifest.json: 158555 B, md5 5fea771be977af36996052af5091355d — MATCH.
- INVENTORY.md: 64015 B, md5 a34f1491b0711723af27593d4d720659 — MATCH.
- wiring-loader.ts: 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH.
- hidden_files/wh_batch2835_run0155_fresh_upstream.json (baseline): 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH.
- hidden_files/wh_parent_20261205_0200_fresh_upstream.json (parent fresh fetch): 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH; cmp vs baseline identical (rc=0).

## 4. Upstream re-verification (fresh fetch, run0200)
- Adapted hidden_files/fetch_upstream_2835_run0155_land.py to NEW hidden_files/fetch_upstream_2836_run0200_land.py (batch 2836/run0200, dest wh_batch2836_run0200_fresh_upstream.json; grep-verify before running: dest line correct, 0 occurrences of wh_batch2835 remain; cosmetic header "Run0150-distinct" left unchanged, dest unaffected). Script 2630 B, md5 fa52a4df6d07471726e981945eb3a127.
- Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects. Run rc=0, stderr empty.
- Dest wh_batch2836_run0200_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. cmp vs 2835 baseline identical.
- Per-dir counts (62 total): AshLane-prototype public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart assets/free-pull-1/cmu-mocap/fighting 16; western-heart game/assets/anim/oss/community 11.
- Changed 0/62 = 0% (unchanged 62/62 = 100%). No new candidate, so manifest editing NOT attempted.
- Fresh main heads from fetch output: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z). Open PRs (fresh-start): 14 numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## 5. Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to NEW hidden_files/wh_batch2836_run0200_pages.html: curl rc=0, HTTP 404, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Playable/deployable NOT claimed regardless.

## 6. Manifest + loader (read-only, derived firsthand)
- Clips total 128. Distinct actions 88.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (total 128).
- Retarget counts: pending 128/128 = 100% (0 retargeted).
- pending_not_wired: 3 entries, reasons present 3/3 = 100% (intro; attack-kick (from 143_24); A_TPose).
- WALK family derived firsthand (strict action == "walk"): 3 clips — MATCHES parent-derived claim.
  - quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | characters [human-player, human-npc], manifest index 1.
  - cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png | characters [human-player, human-npc], manifest index 114.
  - cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png | characters [human-player, human-npc], manifest index 115.
  - Supporting previews re-derived by regexing previews/ paths in those clips' notes: none for any (empty lists) — MATCHES claim.

## 7. Loader check (run0200)
- NEW hidden_files/wh_batch2836_run0200_loader_check.mts (WALK filter actions ["walk"], exhaustive walk clip lines, pending intro/attack-kick (from 143_24)/A_TPose, retarget counts, absolute paths; modelled on wh_batch2835_run0155_loader_check.mts): 1821 B, md5 ed59b832e207838c917d3f85baf6a29c.
- Run with /opt/hatch-image/bin/bun run: rc=0. Log hidden_files/wh_batch2836_run0200_loader_check.log: 814 B, md5 ce96f1067d69a0090d62eca3de889dab.
- Resolve: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Log verbatim:
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
human-npc walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
clip walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
clip walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png
clip walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128

## 8. WALK eye-check (direct read-tool view)
- previews/walk.png: 378836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Seen: orange/gold mannequin figure with white joints on a grey ground plane, mid-stride with one leg forward and one back, arms at sides. Consistent with manifest notes (Walk stride, one leg forward / one back). PASS.
- previews/b5-walk-0201-173-side.png: 319455 B, md5 c467137825e49f00278b72c3183fd784. Seen: grey stick-figure skeleton in side view, one leg forward and bent, one leg back extended, arms hanging at sides. Consistent with manifest notes (mid-stride walk at Blender frame 173 side: one leg forward, one back, arms swinging). PASS.
- previews/b5-walk-0701-159-side.png: 325027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Seen: grey stick-figure skeleton in side view, one leg forward, one leg back, upright torso. Consistent with manifest notes (mid-stride walk at Blender frame 159 side: one leg forward, one back). PASS.
- Supporting previews: none found (section 6), so none to view. Eye-check 3/3 = 100%.

## 9. WALK mapping (from loader log, rank verified in wiring-loader.ts firsthand)
- human-player walk winner: quat-walk. human-npc walk winner: quat-walk.
- Wired non-winners: cj-walk-02-01 (02_01 cape-jones motion, frames 1-344, verified-direct-preview) and cj-walk-07-01 (07_01 cape-jones motion, frames 1-317, verified-direct-preview).
- Reason verified in wiring-loader.ts: playClip rank switch at line 208 (const rank), verified-direct-preview returns 0 at lines 210-211; sort at line 226 (matches.sort((a, b) => rank(a) - rank(b))); winner taken as matches[0] at line 227. All three walk clips are verified-direct-preview (rank 0 tie), so stable sort keeps manifest order and quat-walk (index 1, listed first) wins on both slots; cj-walk-02-01 and cj-walk-07-01 remain wired as the non-winners.

## 10. Owed / counts with percentages
- Wiring: clips 128 wired in manifest; actions 88 distinct. Loader resolve 88/88 = 100% human-player, 88/88 = 100% human-npc.
- Pending: 3/3 = 100% with reasons present (intro, attack-kick (from 143_24), A_TPose) — all still NOT wired by design, playClip null for each.
- Retarget: pending 128/128 = 100%; retargeted 0/128 = 0% (owed: all 128, pending rig proof; Dorowani/Gabu NOT wired).
- Upstream changed: 0/62 = 0% (unchanged 62/62 = 100%).
- WALK eye-check: 3/3 = 100% PASS.
- WALK family: 3 clips wired; winner 1 per slot, non-winners 2.

## 11. Guardrails held
- Local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only, untouched (md5s in section 3). No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed (Pages HTTP 404).
- Pages/PR state: Pages 404 (section 5); open PRs 14 [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed; western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155.
- Next batch: 2837 RUN.

Self-verification PENDING
Correction (append only): first-write BATCH-2836-WALK-LAND-SUMMARY.md was 9827 B, 92 lines, md5 7a1f25117007a4d198841a5adc4b564d. After-counts: BATCH-*.md 2721, *-SUMMARY.md 2717, *-LAND-SUMMARY.md 290, total ls entries 4265 (before 4263; +1 land summary, +1 parent-probe-run0200b.txt). Manifest md5s unchanged after write: wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9. Self-verification PENDING corrected to VERIFIED.
