> **PAUSED by Marq on 2026-12-13. Read [`MUSE_PAUSE.md`](MUSE_PAUSE.md) first and do no work here until Marq says to resume.**

# HANDOFF — Mochiichao-Diamond-Version-2d-fresh-start

**Last updated: 2026-11-22 (America/New_York).**
**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (PUBLIC, ~970 MB), default branch `main`.
**Purpose of this file:** any agent that picks up work here reads this FIRST, then the linked docs. It states what we've done, where we're at, and what we're working toward — so the owner can say "go to this repo, pick up the work" and you just know. Update this file in the same PR whenever the state changes (add, don't delete).

## 1. What this repo is

The LIVE Diamond repo for the Mochiichao show — the 2D Diamond version. Cleaned-history copy, Stage B build 2026-10-29, pre-swap. The Mochiichao show is full Pokemon-anime production. The split: **Diamond feeds Crystal one way; Crystal keeps everything; building focus stays on Crystal and its playable slice.** The sanitize rule holds across all of it: cries, literal dialogue, logos, and images never go in. The public fork (`Mochiichao-Diamond-Version-2d-public-fork`) is reference-only now — Diamond work lands HERE, never there.

## 2. Where we're at

### DONE
- **M1 owner directive (2026-10-31):** M1 ONLY — M1 is the face, all game work to M1 + Crystal. (`M1-OWNER-DIRECTIVE.md`.)
- **Regions 3–5 NPC wiring (2026-11-13, PR #427 merged):** R5-047 Mythar wired, 77/136; audit parity 124/130.
- **Stage B build (2026-10-29):** cleaned-history copy, pre-swap, landed as this repo.

### IN PROGRESS
- **Open PRs:** #47 (stage: traversal build parts 1+2, full-tree snapshot — composition order 1 of 2); #48 (stage: 3D world full-tree snapshot — composition order 2 of 2); #49 (records: battle-payoff lane records — audit, spec, in-game proof); #51 (teardown Shadow of War N1/N2: rivalry module + trait schema); #52 (teardown Spore T1/T2: part grammar + derivation core). Next step: work the staging PRs in composition order (#47, then #48), then the battle-payoff records.
- Last push 2026-11-20.

### BLOCKED
- Nothing recorded as blocked.

## 3. What we're working toward

Diamond as the feeder into Crystal, and the playable slice. Bar for done: full Pokemon-anime production standard — real animation, real cuts, the sanitize rule held (no cries, no literal dialogue, no logos, no images), and every wired region audited with in-game proof before it counts.

## 4. Standing rules that apply here

- **Branch → PR → merge, always.** Never push to main directly. Add-only, zero-conflict PRs, no force pushes.
- **Checkpoint-and-save law:** CHECKPOINT.md first, update after every step; the repo is the save; resume, never restart.
- **No-temp-storage law:** nothing in /tmp or any wipeable location, ever. Everything goes straight into the repo or a durable folder the second it exists.
- **Real-source-only:** every part comes from the actual source code and files, wired up fully. No hand-tooled lookalikes, no fake panels.
- **M1 ONLY directive (owner, 2026-10-31):** M1 is the face; all game work goes to M1 + Crystal.
- **Sanitize rule:** cries, literal dialogue, logos, and images never go in.
- **Pre-made parts first:** use existing parts/kits before building anything new.
- **Anti-clobber / no-data-loss:** never wipe or overwrite another lane's work.

## 5. Key files and paths

| What | Where |
|---|---|
| M1 directive (read first) | `M1-OWNER-DIRECTIVE.md` |
| Canon + bible | `CANON.md`, `GAME-BIBLE.md`, `SEQUENCE-PLAN.md` |
| Work log | `WORKLOG.md` |
| Agent rules | `AGENTS.md`, `WORKING-METHOD.md` |
| Show | `show/` |
| App / source | `app/`, `src/`, `index.html`, `package.json` |
| Docs | `docs/` |
| Staging | `staging/` |
| Sprites | `sprite-art/`, `sprites-bake/`, `pokebw2/`, `pokefirered-leafgreen/`, `pokeheartgold/` |

## 6. Open decisions needing the owner

- **Staging PRs #47 / #48:** composition order is stated (1 of 2, then 2 of 2) — if the order ever changes, that's his call.
- **Battle-payoff records (#49):** what counts as proof for a battle payoff — audit + spec + in-game proof is the stated bar; he judges the renders.
- **Public fork vs this repo:** already decided — this repo is live, the fork is reference-only. Do not re-decide it in a lane.

## 7. How to pick up

1. Read this HANDOFF.md first, then `M1-OWNER-DIRECTIVE.md`, `CANON.md`, and `GAME-BIBLE.md`, then `WORKLOG.md`.
2. Check the open PRs (#47, #48, #49, #51, #52) before starting anything — work them in composition order.
3. Resume from the stated next step — never restart, never re-derive finished work.
4. Land work branch → PR → merge, add-only. Stage finished work to the repo as it lands.
5. Update this HANDOFF.md in the same PR when the state changes. Verify with your own eyes before claiming anything done.

<!-- STANDING-RULES-2026-12-16 -->
## Standing rules (owner, 2026-12-16 — correct by default, never make him repeat these)

- 2D IS 2D, 3D IS 3D LAW (user, 2026-12-16): across all show/cartoon/anime repos, 2D and 3D versions stay separate unless he merges them. Some shows are 2D-only, some 3D-only, some (e.g. Cape Jones) have both. 2D means real 2D animation: drawings, Grease Pencil rigs, generated images/frames and video made the 2D way. 3D means real 3D models/rigs animated the 3D way. Never present 3D from a flat angle or 2.5D as the 2D version, and never present 2D/2.5D as the 3D version. Higgsfield/Kling 4.5/Wan/GPT-6.3 Astra (reel 2026-12-16) get researched, pulled in and wired into all show/cartoon/anime repos under this law: generated video is a 2D-route tool (panels/frames to shots, Grease Pencil cleanup/rigs) and, for 3D shows, previz/reference/inserts only; final 3D stays real 3D rigs in Godot/Blender.

- FINISH FIRST LAW (user, 2026-12-16, all games/shows/everything): agents keep building pipelines, tests, inventories and fixes around the work instead of finishing anything; an animator/studio would have finished Episode 1 by now, AI is supposed to help not hinder, and he has nothing finished to show. From now on every project drives ONE locked-scope finished thing first (rough cut episode, playable match/build) with draft-first proof he can watch/play, polish after. No new pipeline/inventory/perfection lane may jump ahead of the finishable deliverable; reports lead with the finished/watchable/playable thing or exactly what blocks it.

- READY BEFORE CREDITS (user, 2026-12-16): never spend generation credits/money until everything is ready first (script locked, model sheets, start/end frames, prompts, voice, edit timeline) and shown to him; jumping the gun and spending to do it wrong is the failure he keeps catching. Prefer free top-level routes that do as good or better (open weights, daily free tiers) before paid credits.

- ACCOUNTS/TOOLS WIRED INTO REPOS (user, 2026-12-16): everything that can go into show/game work (tools, accounts he authorises, credit routes, top industry-standard method) gets wired directly inside the repos as a non-secret registry/pipeline pack, so he never has to repeat "go get this, go use this, find the best way" to agents again. He has Google AI Pro Flow credits, including a second Google account Marquise Whitaker Gmail account with way more Flow/Veo credits; Higgsfield free account holds 10 welcome credits untouched. No passwords/credential values in repos, ever; saved logins stay in Secure Vault, agent clicks Google/account/Continue.

- CORRECT BY DEFAULT (user, 2026-12-16): work should be done so correct that all he has to do is come in with new ideas. He should not still be repeating something said three months ago a hundred times a day. Every standing rule is applied without being re-asked, checked against the repos/memory/registry before acting and before reporting; if he has to repeat a rule, that is an agent failure to record and fix permanently, not a new instruction.

Tools/accounts registry: docs/higgsfield-anime-pipeline/TOOLS_AND_ACCOUNTS.md in show repos (Flow Pro primary incl. Marquise Whitaker Gmail Pro pool, Higgsfield free 10cr held). Anti-slop: locked model sheets, storyboard start/end frames, Frames-to-Video + Ingredients, one action per short shot, draft-select-retake, Grease Pencil cleanup, edit/sound/captions; never one-prompt text-to-video as finished shot.
<!-- /STANDING-RULES-2026-12-16 -->
