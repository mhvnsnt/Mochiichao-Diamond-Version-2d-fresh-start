# BATCH 2825 RUN — LAND SUMMARY (run0105, 2026-12-05 01:05 CST autonomous-continue)

## Verdict
LANDED (local staging verification batch, no manifest change). RUN slot verified firsthand this run: fresh upstream 0/62 changed, loader 88/88, RUN eye-check 2/2 = 100% PASS. Playable/deployable NOT claimed (Pages 404, no playtest this run).

## Batch / run / rotation
- Batch 2825 RUN, worker series run0105, 2026-12-05 01:05 CST (07:05 UTC) autonomous-continue.
- Rotation WALK -> RUN -> DANCE -> GUARD. Chain: 2824 WALK -> 2825 RUN (this batch) -> next 2826 DANCE. Landing stands by ACTION (RUN).
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/ . Goal hidden_files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ .

## Scope
LOCAL-STAGING-ONLY. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written this run is NEW with a 2825/run0105-distinct name. Manifest/INVENTORY/loader READ-ONLY (upstream 0 changed, no new candidate file, so no manifest edit). No held confirmation items decided. CMU/open or Quaternius CC0 motion only, local staging only.

## Duplicate guard (before any 2825 write)
- Lane home BATCH-2825*: none (No such file).
- Hidden_files *batch2825*: none. *run0105*: none.
- Lane-home counts before (re-measured firsthand): BATCH-*.md 2704, *-SUMMARY.md 2700, *-LAND-SUMMARY.md 278 — matches parent-measured 2704/2700/278.
- No collision; landing proceeded.

## Gate probes (series run0105, firsthand, all rc=0)
- hidden_files/parent-probe-run0105a.txt: 42 B, md5 9fedcc01f0bcaf011831ba236c8f1487, create+append rc=0, content verified (probe create/append run0105).
- Lane home parent-probe-run0105b.txt: 42 B, same md5, rc=0.
- /tmp/parent-probe-run0105c.txt: 42 B, same md5, rc=0.
- ~/parent-probe-run0105d.txt: 42 B, same md5, rc=0.
- Bulk hidden_files/parent-bulk-run0105.txt: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- Gate FULL-OK both paths. Boot btime 1796448500 (up 1:38 at 07:06:58 UTC). Disk /home/hatch 150G total, 112G used, 37G free, 76% used.

## Previous-batch verification (firsthand stat/md5sum/wc, all match parent claims)
- BATCH-2824-WALK-LAND-SUMMARY.md: 16,496 B, 106 lines, md5 30ee6f345ea53820c67a40e25e331565 — MATCH.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d — MATCH.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — MATCH.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — MATCH.
- Baseline hidden_files/wh_batch2824_run0100_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — MATCH.

## Upstream re-verification (fresh fetch, firsthand)
- Script: hidden_files/fetch_upstream_2825_run0105_land.py (adapted from fetch_upstream_2824_run0100_land.py, same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects). Dest verified by grep before running: wh_batch2825_run0105_fresh_upstream.json. (Header comment still says Run0100-distinct dest from sed; dest line itself is correct 2825/run0105.)
- Run fresh rc=0. Dest: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- 6 dirs / 62 entries. Per-dir: AshLane-prototype public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart assets/free-pull-1/cmu-mocap/fighting 16; western-heart game/assets/anim/oss/community 11.
- cmp vs 2824 baseline: identical (rc=0). Changed 0/62 = 0% changed; 62/62 = 100% unchanged. No new candidate file, so manifest stays read-only (verification batch, no manifest change).
- Main heads from fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, PR #1889 workshop/studio); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432 workshop/studio). Matches parent-observed heads.
- Open PRs fresh-start: 14 numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429] incl 428/429 — matches parent.

## Pages check
- curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ saved as hidden_files/wh_batch2825_run0105_pages.html: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (GitHub Pages Site not found). Playable/deployable NOT claimed.

## Manifest + loader (read-only, firsthand)
- Manifest: 128 clips, 88 distinct actions, action_vocabulary 84 entries, counts files_pulled 58, total_bytes 115,629,453, previews_rendered 209, pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2, family-verified 0, not-visually-verified 0.
- On-disk: previews 209 files, retargeted 818 files, staging 41 files + staging-cape-jones 15 + staging-ual2 2 (58 staged total matches files_pulled). Staged missing 0/128, preview missing 0/128 (all clips with preview present).
- Pending_not_wired 3 with reasons present: intro (no intro-distinct segment; batch-8 full-frame proof, no bow/walk-in/taunt); attack-kick (from 143_24) (wired as attack-knee, no clean kick apex; batch-8 full-frame proof); A_TPose (bind pose, not a clip, never wired).
- Retarget: pending 128/128 = 100% pending (0 retargeted claimed). Retarget_pending_creatures dorowani/gabu NOT wired.
- Loader check: hidden_files/wh_batch2825_run0105_loader_check.mts run with /opt/hatch-image/bin/bun run against wiring-loader.ts (absolute paths), log hidden_files/wh_batch2825_run0105_loader_check.log (674 B, md5 f14a0ce05318f1e1a591dcd6a1de840a, rc=0). Log verbatim:
  clips: 128
  human-player: actions 88 resolve 88/88
  human-npc: actions 88 resolve 88/88
  human-player run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  human-npc run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  clip run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  clip run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png
  pending intro => null | reason: present
  pending attack-kick (from 143_24) => null | reason: present
  pending A_TPose => null | reason: present
  retarget: pending=128

## RUN eye-check (firsthand, viewed every primary preview with muse.read)
RUN-family derived from manifest action run: 2 clips. No supporting previews/ paths in notes beyond primaries (grep previews/ + run returns only these two).
1. quat-run / Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640 PNG. Seen: orange mannequin in forward-leaning sprint stride, front leg bent forward, rear leg back, arms bent pumping, on grey floor. Consistent with clip/frames/verification/notes (Forward-leaning sprint stride). PASS.
2. cj-run-02-03 / 02_03 (cape-jones motion), frames 1-174, verified-direct-preview, previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640 PNG. Seen: grey stick skeleton side view, long split stride legs front/back, arms bent opposite, upright torso. Consistent with frame-88 side run stride notes (longer stride + faster cadence than walks). PASS.
- Result: 2/2 = 100% PASS. Not claimed from loader lines alone; images viewed directly.

## RUN mapping
- Action run resolves (loader preference verified-direct-preview rank 0, first match) to quat-run Sprint_Loop frames 0-16 previews/run.png for both human-player and human-npc. Second wired run clip cj-run-02-03 (02_03, frames 1-174) is in manifest and listed by exhaustive clip lines but does not win playClip for run. Both clips characters human-player + human-npc, staged paths present, previews present.

## System state
- Boot btime 1796448500, up 1:38 at first check (07:06:58 UTC). Disk 37G free / 76% used. Fresh-start main 4d43886e, western-heart main 39c142e5. Pages 404. Open PRs 14 incl 428/429 pending Mars.

## Guardrails
- PR-only / no repo writes this run (local staging only). 0 deletions, 0 overwrites, no force-push, no history rewrite. Manifest/INVENTORY/loader untouched (md5s above unchanged). No held items decided. No proprietary files shipped. Printf lesson followed (printf with text as argument, no percent in format string).

## Next batch
2826 DANCE (rotation RUN -> DANCE), next autonomous-continue run, same gate/duplicate/upstream/loader/eye-check pattern with 2826-distinct names.

## Owed (with counts/percent)
- Retarget: 128/128 pending = 100% pending, 0% retargeted (Dorowani/Gabu not wired; needs rigging coordinator + render proof).
- Pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose) — reasons recorded, no segment invented.
- Pages: 404 (0% deployable claim; rebuild + playtest still owed, not this local batch).
- RUN verification itself: 2/2 = 100% done this batch.

## Self-verification
PENDING — first-write size/lines/md5 and after-counts appended below after verification (append to this NEW file only, never overwrite).
Self-verification correction (appended, first write verified): first-write size 9064 B, 90 lines, md5 49a334ce5de22dcdf1fb72cb51cef09b; after-counts BATCH-*.md 2705, *-SUMMARY.md 2701, *-LAND-SUMMARY.md 279 (+1 each from before 2704/2700/278); manifest md5s re-verified unchanged: wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9.
