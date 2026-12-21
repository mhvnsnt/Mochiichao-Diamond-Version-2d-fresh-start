# BATCH 2835 GUARD — LAND SUMMARY (run0155, 2026-12-05 01:55 CST autonomous-continue)

Verdict: LANDED — local-staging-only verification, all checks pass firsthand in this worker session.
Rotation: 2834 DANCE -> 2835 GUARD -> next 2836 WALK.
Scope held: NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader READ-ONLY and untouched. No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only. Playable/deployable NOT claimed.

## 1. Duplicate guard (before any 2835 write)
- lane home BATCH-2835*: none (ls rc=2, No such file or directory) — 0 pre-existing.
- hidden_files *batch2835* and *run0155*: none before this run's writes.
- Note: hidden_files parent-bulk-2835.txt / parent-probe-2835a.txt exist from 2026-11-23 (probe-number series, not batch2835/run0155 artifacts).
- Lane-home counts before (own ls): BATCH-*.md 2718, *-SUMMARY.md 2714, *-LAND-SUMMARY.md 288, total ls entries 4259.

## 2. Gate probes (series run0155, create + append, printf '%s\n' with text as argument)
- hidden_files/parent-probe-run0155a.txt: create rc=0, append rc=0, 44 B, md5 c7a3b1353fdffa1d6b868b53947af515, contents "probe run0155a create" / "probe run0155a append".
- lane-home parent-probe-run0155b.txt: create rc=0, append rc=0, 44 B, md5 96a291262d10ae85527eb2a49da85c77, contents "probe run0155b create" / "probe run0155b append".
- /tmp/parent-probe-run0155c.txt: create rc=0, append rc=0, 44 B, md5 8392681f542e621a74f9fec6964d0e04, contents "probe run0155c create" / "probe run0155c append".
- ~/parent-probe-run0155d.txt: create rc=0, append rc=0, 44 B, md5 cff665ac2eb350499f79f8dc428764f2, contents "probe run0155d create" / "probe run0155d append".
- hidden_files/parent-bulk-run0155.txt: rc=0, 5500 B exactly, md5 5fe9b0b8254bfe9081ce81a95df04ff2.
- Boot btime 1796456537 (/proc/stat). Date 2026-12-05 07:57:15 UTC. Disk: /home/hatch 150G total, 112G used, 37G avail, 76%; /tmp 512M total, 7.5M used, 505M avail, 2%.

## 3. Previous-batch verification (firsthand stat/md5sum/wc vs brief claims)
- BATCH-2834-DANCE-LAND-SUMMARY.md: 12544 B, 88 lines, md5 d5bfc33054db773cb19f698c41843611 — MATCH.
- wiring-manifest.json: 158555 B, md5 5fea771be977af36996052af5091355d — MATCH.
- INVENTORY.md: 64015 B, md5 a34f1491b0711723af27593d4d720659 — MATCH.
- wiring-loader.ts: 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH.
- hidden_files/wh_batch2834_run0150_fresh_upstream.json (baseline): 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH.
- hidden_files/wh_parent_20261205_0155_fresh_upstream.json (parent fresh fetch): 9200 B, md5 624099ffcbf609e540dd7239aad7c87d — MATCH; cmp vs baseline identical (rc=0).

## 4. Upstream re-verification (fresh fetch, run0155)
- Adapted hidden_files/fetch_upstream_2834_run0150_land.py to NEW hidden_files/fetch_upstream_2835_run0155_land.py (batch 2835/run0155, dest wh_batch2835_run0155_fresh_upstream.json; grep-verify before running: dest line correct, 0 occurrences of wh_batch2834 remain; cosmetic header "Run0150-distinct" left unchanged, dest unaffected). Script 2631 B, md5 d8b486cb31de389d2d76d62dd2bc3516.
- Same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects. Run rc=0, stderr empty.
- Dest wh_batch2835_run0155_fresh_upstream.json: 9200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. cmp vs 2834 baseline identical.
- Per-dir counts (62 total): AshLane-prototype public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart assets/free-pull-1/cmu-mocap/fighting 16; western-heart game/assets/anim/oss/community 11.
- Changed 0/62 = 0% (unchanged 62/62 = 100%). No new candidate, so manifest editing NOT attempted.
- Fresh main heads from fetch output: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z). Open PRs (fresh-start): 14 numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].

## 5. Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ to NEW hidden_files/wh_batch2835_run0155_pages.html: curl rc=0, HTTP 404, 9115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Playable/deployable NOT claimed regardless.

## 6. Manifest + loader (read-only, derived firsthand)
- Clips total 128. Distinct actions 88.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (total 128).
- Retarget counts: pending 128/128 = 100% (0 retargeted).
- pending_not_wired: 3 entries, reasons present 3/3 = 100% (intro; attack-kick (from 143_24); A_TPose).
- GUARD family derived firsthand (strict action == "guard"): 2 clips — MATCHES parent-derived claim.
  - cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | characters [human-player, human-npc].
  - quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png | characters [human-player, human-npc].
  - Supporting previews re-derived by regexing previews/ paths in those clips' notes: none for either (empty lists) — MATCHES claim.

## 7. Loader check (run0155)
- NEW hidden_files/wh_batch2835_run0155_loader_check.mts (GUARD filter actions ["guard"], exhaustive guard clip lines, pending intro/attack-kick (from 143_24)/A_TPose, retarget counts, absolute paths; modelled on wh_batch2834_run0150_loader_check.mts): 1830 B, md5 8d84f18ba15d193ad3d28820c631b56c.
- Run with /opt/hatch-image/bin/bun run: rc=0. Log hidden_files/wh_batch2835_run0155_loader_check.log: 878 B, md5 0ba8b098c2b11dbd995514b9bd382ef9.
- Resolve: human-player 88/88 = 100%, human-npc 88/88 = 100%.
- Log verbatim:
clips: 128
human-player: actions 88 resolve 88/88
human-npc: actions 88 resolve 88/88
human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
human-npc guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
clip guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
clip guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png
pending intro => null | reason: present
pending attack-kick (from 143_24) => null | reason: present
pending A_TPose => null | reason: present
retarget: pending=128

## 8. GUARD eye-check (direct read-tool view)
- previews/b2-guard-1317-3236.png: 343278 B, md5 572dbcce1e9e95ced921fd38a9800822. Seen: grey stick-figure skeleton on a grey ground plane, wide staggered stance with feet planted, both arms bent upward with hands in front of face/chest height, torso upright. Consistent with manifest notes (feet planted, fists up in front of face/chest, torso upright; held guard trim, not whole boxing file). PASS.
- previews/b3-quat-Punch_Enter.png: 380967 B, md5 6300c69db666290eca34df1d2aceaf60. Seen: orange mannequin figure, both fists raised at face height, staggered/stepping legs entering stance. Consistent with manifest notes (guard ENTRY, fists raised at face, stepping forward; not held guard, not intro). PASS.
- Supporting previews: none found (section 6), so none to view. Eye-check 2/2 = 100%.

## 9. GUARD mapping (from loader log, rank verified in wiring-loader.ts firsthand)
- human-player guard winner: cmu-guard-13-17. human-npc guard winner: cmu-guard-13-17.
- Wired non-winner: quat-guard-enter (Punch_Enter, frames 0-20, verified-direct-preview).
- Reason verified in wiring-loader.ts: playClip rank switch at line 208 (const rank), verified-direct-preview returns 0 at lines 210-211; sort at line 226 (matches.sort((a, b) => rank(a) - rank(b))); winner taken as matches[0] at line 227. Both guard clips are verified-direct-preview (rank 0 tie), so stable sort keeps manifest order and cmu-guard-13-17 (listed first) wins on both slots; quat-guard-enter remains wired as the non-winner.

## 10. Owed / counts with percentages
- Wiring: clips 128 wired in manifest; actions 88 distinct. Loader resolve 88/88 = 100% human-player, 88/88 = 100% human-npc.
- Pending: 3/3 = 100% with reasons present (intro, attack-kick (from 143_24), A_TPose) — all still NOT wired by design, playClip null for each.
- Retarget: pending 128/128 = 100%; retargeted 0/128 = 0% (owed: all 128, pending rig proof; Dorowani/Gabu NOT wired).
- Upstream changed: 0/62 = 0% (unchanged 62/62 = 100%).
- GUARD eye-check: 2/2 = 100% PASS.
- GUARD family: 2 clips wired; winner 1 per slot, non-winner 1.

## 11. Guardrails held
- Local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only, untouched (md5s in section 3). No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed (Pages HTTP 404).
- Pages/PR state: Pages 404 (section 5); open PRs 14 [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; fresh-start main 4d43886e6b0122c8160409a41c6a2b096ec63fed; western-heart main 39c142e5add6e38fc4afa3833681181f5ea13155.
- Next batch: 2836 WALK.

Self-verification PENDING
Correction (append only): first-write BATCH-2835-GUARD-LAND-SUMMARY.md was 9589 B, 90 lines, md5 bab43ffb358d1ce1cb5670886428a26b. After-counts: BATCH-*.md 2719, *-SUMMARY.md 2715, *-LAND-SUMMARY.md 289, total ls entries 4262 (before 4259; +1 land summary, +1 parent-probe-run0155b.txt, +1 concurrent animw-0017a.txt not created by this worker). Manifest md5s unchanged after write: wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9. Self-verification PENDING corrected to VERIFIED.
