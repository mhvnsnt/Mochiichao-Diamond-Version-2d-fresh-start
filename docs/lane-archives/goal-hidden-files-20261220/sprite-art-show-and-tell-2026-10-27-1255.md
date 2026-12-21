# Sprite Art show-and-tell run — 2026-10-27 ~12:55 CDT (scheduled 12:46 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1209.md (main f5fa59a4136a92baef842228c4987eb49db09f85, Gabu hand-fix 3/27, open PRs 6, plus 12:24 addendum: hand-fix continuation BLOCKED on libEGL).

## NEW since the last watermark (all verified via GitHub API this run)
- Main head moved f5fa59a4 → 345272f5 (verified twice: first snapshot dd407292 at 17:53:55Z, then re-check 345272f5 at 17:55:44Z).
- Merges since the watermark, in order:
  - PR #321 MERGED 17:16:17Z, merge 977bbb35, 1 file, +10/-0: DISC-TO-REPO RULE in repo AGENTS.md. (Opened in the last run; now shipped.)
  - PR #331 MERGED 17:47:16Z, merge 94eb6806, 1 file, +3/-0: "Add working method statement".
  - PR #329 MERGED 17:46:20Z, merge da665b20, 2 files, +140/-0: Dialogue attribution Region 1 (no display change).
  - PR #330 MERGED 17:49:41Z, merge 2c5b4232, 1,234 files, +27,800/-0: Player VFX BW2 30-degree set (204 sets, 51 creatures x 4, 1,122 cells). This is the sprite-art-relevant ship of this window; merged does not yet mean live (Pages rebuild + playtest still owed, not verified by this check).
  - PR #332 MERGED 17:50:37Z, merge 3afb9846, 2 files, +112/-0: Scene map FULL_WORLD key -> SceneId (no call-site).
  - PR #333 MERGED 17:53:56Z, merge dd407292, 98 files, +3,258/-0: Title-lane work archive (additions only).
  - PR #334 MERGED 17:55:44Z, merge 345272f5, 3 files, +20/-12: Cave guide NPC to cave_of_echoes (R1-BEAT5). Verified by re-check after the first snapshot.
- Open PRs: 6 at watermark → 11 at the first snapshot (adds #322, #323, #326, #327, #328, #334; #321 merged out), then #334 merged out → 10 after the re-check, barring any PR opened in the last minutes. Still open and still gated/held: #296 UNGATED DO NOT MERGE, #186 HELD, #320 (grew 19 files/+1,713 at watermark → 47 files/+2,701 now, still open, docs only), #322 (now +268/-33, 8 files — note the -33 contradicts its "0 deletions" wording; defer to API), #323, #326, #327, #328.
- Environment change: libEGL.so.1 is present again on disk at ~12:57 CDT (/lib/x86_64-linux-gnu/libEGL.so.1 -> libEGL.so.1.1.0, 72,312 bytes; ldconfig lists it; ~/workspace/tools/egl-real/ also present). This is the library whose absence killed the 12:21 CDT hand-fix continuation. It has been lost to VM replacements repeatedly before, so presence now is a condition to re-verify at launch, not a durable fix.

## UNCHANGED (this lane's own work)
- Gabu hand-fix still 3/27 frames (11%): gabu_ready_front_f1/f15/f30 only, in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/. 24/27 still owed (attack 5 + attack side 3 + walk 8 + idle 4 + hit 4). No new frame since 11:16 CDT.
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane files unchanged: sprite-art-lane-log.md mtime 2026-10-27 09:19 CDT; sprite-art/CHECKPOINT-COORDINATOR.md 2026-10-26; rigged/CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT. The only sprite-art/sprites-bake files newer than 12:09 CDT are the 12:16-12:24 hand-fix continuation files already reported in the last run's addendum.
- Disk: 27G free / 73% used (was 26G / 75% at 12:09).
- Running work: no Blender running at check time. One non-Blender worker seen: push_opponent_codetrue_resume2.py (PID 2122, opponent-art ship, other lane's job, still running) — not a Sprite Art bake, not duplicated by this run.

## Spawn decision — ONE checkpointed continuation for the Gabu hand-fix
- Condition met: owed item, no worker, no progress since 11:16 CDT across 2+ runs, and the blocking condition changed (libEGL present again). One subagent dispatched this run with an EGL-first gate: verify libEGL + no Blender running before launching; skip-if-on-disk, single Blender only; stop on first failure with no relaunch loops; append-only checkpoint update; NO PR, NO git ops, NO GLB upload, NO deletions, NO re-render of the 3 existing frames.
- Its result is NOT claimed here; it arrives via the dispatched agent. Do NOT present the hand-fix bake as complete, and do NOT claim playable: no Pages rebuild/playtest was verified by this check.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. Merges wave: #321 (DISC-TO-REPO rule), #329 (dialogue attribution), #330 (BW2 30-degree player set, 1,234 files — the sprite ship), #331, #332, #333, #334 (Cave guide). Main now 345272f5.
  2. Gabu hand-fix: still 3/27, continuation re-dispatched with an EGL-first gate because libEGL is present again; result pending, not claimed.
  3. Open PRs now 10 (after #334 merged out); #296 still ungated, #186 still held, #320 still open docs-only.
- Do NOT re-report #319, the 12:09 Gabu ready frames, or the 12:24 EGL block as new (all already reported); the new facts are the merges, the #320 growth, and libEGL's return.
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; hand-fix remaining 24 frames (continuation dispatched); hand-moving GIF re-send; Pages rebuild + playtest after the #330/#333/#334 merges.
