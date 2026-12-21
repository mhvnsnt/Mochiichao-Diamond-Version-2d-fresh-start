# Persona-mode dialogue presentation, Tier 1 — checkpoint 2026-10-26

PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/167
Branch: feature/persona-dialogue-tier1-1 | State: open, mergeable true, mergeable_state clean, NOT merged (parent merge call)
Base at branch creation: main as of upload (pre-PR #165); current main 37364fb5 (PR #165 checkpoint-system) touches only AGENTS.md + docs/checkpoint-system.md — no overlap with this PR's files.

## Files (4, 0 file deletions, +188/-4 where -4 = replaced lines in DialogueBox)
- src/lib/personaDialogue.ts (new) — blob bdccfabf1c991d7e630f391a55bf406b8ebaebe6
- src/components/game/DialogueBox.tsx (modified) — blob 732eb0c6807143ee8a6f42ed43ca0c4a94129044
- src/world/WorldEngine.tsx (modified) — blob 1d7f6f76e1c3d2d745d61dd8d88f25298c62dc7b
- docs/ui-art/persona-dialogue-tier1.md (new) — blob bfe4287b0dd03cf2e3fcda01bd12bd78552df40b
All 4 branch blob SHAs verified identical to local files.

## Local worktree (kept, do not delete)
~/workspace/mochiichao-work/persona-dialogue-t1, branch feature/persona-dialogue-tier1-1, local commit acc2bf95.
NOTE: remote branch history differs from local (4 API-upload commits, same file contents/blobs) because git push had no credential helper. Do NOT force-push local over remote.

## Verification
- npm run build (Vite) PASS: built 1m56s, index-BvnT0Xa0.js 1,270.32 kB
- npx tsc --noEmit PASS (no errors)
- NOT verified: live playtest (needs browser: Luigi island dialogue framing on/off, ordinary NPC default unchanged)
- Pre-existing main issue (not this PR): package.json/package-lock.json out of sync (npm ci refuses; easystarjs missing from lock). Local build used npm install; lockfile change restored out of PR.

## Status / percentages
- Presentation mode infrastructure: 100% (lib + DialogueBox prop)
- Luigi Castagnoli scene wiring: 100% (canonical hooks: FullWorldMaps id luigi_castagnoli + humanSheets castagnoli routing)
- Mysterious Figure scene wiring: 0% — BLOCKED: no NPC, slot, or scene exists in the repo; none invented. Unblocks when human lane lands a real Mysterious Figure scene/slot; then add its canonical id/name to personaPresentationForNpc.
- Tier 1 overall: 3/4 = 75% (mode, Luigi, doc done; Mysterious Figure scene blocked). Character coverage: 1/2 = 50%.
- Tier 2: queued, not started, not this PR. No publish, no gh-pages, no Netlify touch, no merge by this worker.
