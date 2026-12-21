# Sprite Art show-and-tell — 2026-10-28 16:26 CDT run: NEW LANE-RELEVANT MERGE (PR #74)

- Live main head MOVED since the 16:16 run: 04e462a6313abe9c5118d1ce7b046c41cdfcd94e -> 84011c1ff7b631722be477fd09279257024f55e6, verified via GitHub API branches/main.
- REPORTABLE — PR #74 MERGED 2026-10-28T21:22:31Z: "Species core: Dorowani (147) + Gabu (148) - first two of Gen 2 (owner lock 2026-10-28)", merge commit 84011c1ff7b631722be477fd09279257024f55e6, 4 files, +89/-10, branch feature/dorowani-gabu-core-records-20261028.
  - src/data/core/species.json (+60/-2): Dorowani 147 + Gabu 148 added; species count 47 -> 49. Base stats and dexText are NULL/owed (owner-set canon, never invented); types are signature-derived and flagged on the records. This is a DATA record landing, NOT new sprite art — no new sprite image file landed in this interval, so there is no new art image to attach for this batch.
  - src/data/core/learnsets.json (+17/-1): empty, flagged-owed learnset rows for 147 and 148 (TBD register W8).
  - tools/validate_data_core.py (+11/-7): canon shape updated to 001-047 + 147/148, count check 49.
  - show/production/agent-commons/CLAIMS.md (+1/-0): board row for the species-records landing.
  - 0 sprite paths in PR #74 (no src/assets/sprites*, no sprite-art/ paths) — the lane relevance is the creatures themselves: Dorowani/Gabu are the sprite lane's rigged/baked Gen 2 starters, and this is their owner-locked core-record landing.
- Also merged in the same interval, NON-sprite: PR #73 (Agent Commons speed-test coordination note, TAG-TEAM thread 9), merge 2026-10-28T21:18:16Z — not a sprite-lane result on its own.
- Open PRs: 23 (unchanged count from 16:16; #73/#74 left the open list, no new open PR appeared). PR #4 "[UNGATED — DO NOT MERGE YET] Docs: sprite lane disc-to-repo audit + Mars-word dossier" still open, unchanged.
- Local lane files unchanged: lane log mtime 2026-10-27 09:19 CDT, CHECKPOINT-COORDINATOR 2026-10-26 03:37 CDT, CHECKPOINT-V2-VERIFICATION 2026-10-27 01:19 CDT; find for files modified since 16:16 in sprite-art/ and sprites-bake/ = 0 files.
- Bake/render counts unchanged: sprites-bake total 10,561 files, rigged/v2-proof 67 files (sheets-rigged counts measured this run differ from the 16:16 note's 27/31 by counting method — recursive counts are dorowani 63, gabu 68 — but no file changed since 16:16 per the find check, so this is a counting-method difference, not new renders).
- No Blender/bake process running (pgrep -x blender exit 1); no direct subagents active or recent.
- No continuation spawned: owed items (Wispkin V1-as-main restore, Phase A gate definition) remain Mars-decision-gated, so the 2+ run idle-spawn rule does not trigger. PR #20 disc cleanup remains eligible but is a separate step, not done by this run (bytes cleaned: 0).
- Sources: GitHub API check saved as sprite-art-show-and-tell-2026-10-28-1626-check.out in hidden_files; PR #74 file/patch detail fetched via GitHub API this run; local mtime/find/render-count/process checks this run. Run also appended to ~/memory/2026-10-28.md. Goal timeline entry added for the PR #74 landing.
