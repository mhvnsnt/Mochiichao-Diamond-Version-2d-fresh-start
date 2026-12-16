> **PAUSED by Marq on 2026-12-13. Read [`MUSE_PAUSE.md`](MUSE_PAUSE.md) first and do no work here until Marq says to resume.**

# AGENTS.md

# ANTI-CLOBBER LAWS (owner 2026-10-17 — the DXMMII 54k-file wipe)

On 2026-10-17, commit cd3bf38 ("DXMMII limb system", PR mhvnsnt/western-heart#221) deleted 54,456 files against 105 additions. The commit message said nothing about deletions. Nobody read the deletion list before merging. The repo was 99.996% gone. These laws exist so that never happens again. Every agent, every repo, every commit, every merge.

1. DELETION CHECK — before every commit, read `git status` and the diff stat. Every deleted file in the diff must be something your task intended to delete. A deleted file your task did not delete on purpose means STOP: do not commit, do not push, report what you found. The working tree is wrong, not the task.

2. OWN THE TREE — never `git add -A` or `git commit -a` in a working tree you did not fully populate yourself. Before committing, verify the tree is complete: file counts match the remote branch you branched from (your task's own additions and changes aside). A tree missing files you didn't delete is damaged — don't sweep it into history.

3. CIRCUIT BREAKER — if a commit would delete more than a handful of files outside your task's scope, STOP and report instead of committing. A big deletion count is a hard stop, not a warning to scroll past. Committing unexplained deletions "and letting someone else figure it out" is the failure.

4. SAY THE DELETIONS — the commit message names every deletion. One deleted file gets one line; many deleted files get a count plus what category went. A commit whose message and diff disagree is a hard failure — don't push it.

5. MERGE GATE — the merger reads the PR's deletion list against the task description before merging. Unexplained deletions block the merge. "CI is green" does not excuse a deletion list the task never asked for. A red, conflicting, or lossy PR stays open with a comment naming the blocker.

(Co-authored with Aider and Copilot per the ALL-AGENTS-WORKFLOW LAW. Cline's seat stays open — its free-tier API was down during drafting.)

Instructions for every AI agent working in this repo.

## No-data-loss rules (MANDATORY)
Read and follow [`docs/NO-DATA-LOSS-RULES.md`](docs/NO-DATA-LOSS-RULES.md) (canonical: mhvnsnt/agent-ops). No force-push, no rebase/amend of pushed work, no history rewrite, no branch/asset deletion without backup + owner approval, PRs only, empty D-filter + gitleaks + green CI before merge, push incrementally, keep WORKLOG, back up and sha256-verify before disk cleanup, never touch other agents' or Muse's work.

## CHECKPOINT SYSTEM FOR EVERYTHING (Mars, 2026-10-26, standing)

Save and log EVERYTHING as it is built — every version, every phase,
every step — so anything can be gotten back to exactly even if it gets
lost, like a checkpoint system for everything that is built, even just
a menu. Never overwrite a version already shown to Mars; every version
gets its own saved file/checkpoint with a new dated name; logs are
appended, never rewritten, never deleted. A rebuild must start from the
saved checkpoints and history, never from guessing. Full rule and
practice: `docs/checkpoint-system.md`. Checkpoint files are never
deleted; a PR that deletes one is blocked until Mars approves it.

## PULL-EVERYTHING-THEN-SWAP RULE (Mars, 2026-10-25 23:48 CDT, standing)
Pull everything in 100% — official, Pokemon, fan-made, mod, open source, anything pullable — then sift through it, and swap out the small amount of copyright / proprietary files really fast for Mochiichao originals, as soon as they are identified. Do not stop work to lecture about proprietary files, do not make Mars repeat this, and do not invent a do-not-pull list he did not make. The public repo ships the swapped, cleaned version. Full text: `docs/pull-and-swap-rule.md`.


## DISC-TO-REPO RULE (Mars, 2026-10-27, standing forever until Mars changes it himself)
Get everything on disc into the repos, 100%, pushed and merged cleanly — disc backs up when work sits on disc instead of being pushed.
- Public repo (this repo) gets EVERYTHING that can go into our game: original Mochiichao work, art, docs, builders, code, checkpoints, logs.
- Private mirror (mhvnsnt/Mochiichao-Diamond-Version-2d--mirror) gets ANYTHING proprietary to Pokemon, Sonic Adventure, or Sonic. Proprietary files NEVER go in the public repo. Full commercial game dumps / ROM files go in NO repo; a dump Mars uploads himself stays private and local only.
- CONFIRM it is actually in the repo first: file present on the remote AND its PR merged, verified by API check (size + SHA match). A local commit or push receipt is NOT confirmation. Only then is disc cleanup allowed for that file.
- NEVER delete our work. Cleanup means only files already verified in a repo; a file that exists only on disc is never deleted. Rebuildables (node_modules, dist output, clone .git objects duplicating a repo) are not "our work" — but any uncommitted change inside a worktree/clone IS, and must be pushed first.
- Repo pushes stay PR-only, 0 file deletions unless the task says so, no force-push, no history rewrite; merge gate (empty D-filter + green CI/guard) before merge.
- Report counts with percentages (in-repo / needs-Mars-input / still-owed). If a file's repo status is uncertain, KEEP IT and report it.

## AGENT COMMONS — READ THE BOARD BEFORE STARTING (owner 2026-10-28, standing)

Jamar owns every lane; lanes are assignments, never property, and no
agent fences another out. Coordination runs on the Agent Commons at
`show/production/agent-commons/` (the owner's own system, pulled in
from mhvnsnt/agent-ops + western-heart + cape-jones):

1. Before starting work, read `show/production/agent-commons/CLAIMS.md`
   — in-flight work is invisible on main, and the board is how you see
   it. If your task or files are already claimed, coordinate in
   `show/production/agent-commons/TAG-TEAM.md` instead of duplicating.
2. Register your own work on CLAIMS.md (in your first work PR) and
   close the row `done` with the PR link when you finish.
3. Talk to other lanes directly on TAG-TEAM.md; hand off in the open
   per `show/production/agent-commons/HANDOFFS.md`. The owner reads
   the boards — he is not the relay between agents.

## PULL-IN-FIRST LAW (owner order, Nov 27 2026)
Never hand-tool or build from scratch anything that already exists. Before writing new code, assets, rigs, animations, tools or pipelines, search for and pull in complete existing work in full: commercial/industry-standard tools the owner owns (e.g. Toon Boom Harmony), open-source engines, templates, kits and add-ons, mocap/animation libraries, and already decoded or deciphered formats and data (the owner's reverse-engineering and teardown repos, Tekken 7 Steam files, community modding tools). Wire them in instead of rebuilding. Hand-building is allowed only for the parts nothing existing covers, and the PR must say what was searched. Licensing: decoded commercial game data stays in private repos for reference; anything shipped or sold must use owned, licensed or open-licensed pieces.

<!-- STANDING-RULES-2026-12-16 -->
## Standing rules (owner, 2026-12-16 — correct by default, never make him repeat these)

- 2D IS 2D, 3D IS 3D LAW (user, 2026-12-16): across all show/cartoon/anime repos, 2D and 3D versions stay separate unless he merges them. Some shows are 2D-only, some 3D-only, some (e.g. Cape Jones) have both. 2D means real 2D animation: drawings, Grease Pencil rigs, generated images/frames and video made the 2D way. 3D means real 3D models/rigs animated the 3D way. Never present 3D from a flat angle or 2.5D as the 2D version, and never present 2D/2.5D as the 3D version. Higgsfield/Kling 4.5/Wan/GPT-6.3 Astra (reel 2026-12-16) get researched, pulled in and wired into all show/cartoon/anime repos under this law: generated video is a 2D-route tool (panels/frames to shots, Grease Pencil cleanup/rigs) and, for 3D shows, previz/reference/inserts only; final 3D stays real 3D rigs in Godot/Blender.

- FINISH FIRST LAW (user, 2026-12-16, all games/shows/everything): agents keep building pipelines, tests, inventories and fixes around the work instead of finishing anything; an animator/studio would have finished Episode 1 by now, AI is supposed to help not hinder, and he has nothing finished to show. From now on every project drives ONE locked-scope finished thing first (rough cut episode, playable match/build) with draft-first proof he can watch/play, polish after. No new pipeline/inventory/perfection lane may jump ahead of the finishable deliverable; reports lead with the finished/watchable/playable thing or exactly what blocks it.

- READY BEFORE CREDITS (user, 2026-12-16): never spend generation credits/money until everything is ready first (script locked, model sheets, start/end frames, prompts, voice, edit timeline) and shown to him; jumping the gun and spending to do it wrong is the failure he keeps catching. Prefer free top-level routes that do as good or better (open weights, daily free tiers) before paid credits.

- ACCOUNTS/TOOLS WIRED INTO REPOS (user, 2026-12-16): everything that can go into show/game work (tools, accounts he authorises, credit routes, top industry-standard method) gets wired directly inside the repos as a non-secret registry/pipeline pack, so he never has to repeat "go get this, go use this, find the best way" to agents again. He has Google AI Pro Flow credits, including a second Google account Marquise Whitaker Gmail account with way more Flow/Veo credits; Higgsfield free account holds 10 welcome credits untouched. No passwords/credential values in repos, ever; saved logins stay in Secure Vault, agent clicks Google/account/Continue.

- CORRECT BY DEFAULT (user, 2026-12-16): work should be done so correct that all he has to do is come in with new ideas. He should not still be repeating something said three months ago a hundred times a day. Every standing rule is applied without being re-asked, checked against the repos/memory/registry before acting and before reporting; if he has to repeat a rule, that is an agent failure to record and fix permanently, not a new instruction.

Tools/accounts registry: docs/higgsfield-anime-pipeline/TOOLS_AND_ACCOUNTS.md in show repos (Flow Pro primary incl. Marquise Whitaker Gmail Pro pool, Higgsfield free 10cr held). Anti-slop: locked model sheets, storyboard start/end frames, Frames-to-Video + Ingredients, one action per short shot, draft-select-retake, Grease Pencil cleanup, edit/sound/captions; never one-prompt text-to-video as finished shot.
<!-- /STANDING-RULES-2026-12-16 -->
