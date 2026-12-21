#!/usr/bin/env python3
"""Upload the Ink dialogue exit/flag PR (step e) via the GitHub Contents API.

Mirrors the credential flow of custom.github-api's github_api.py (surrogate
via dynamic_credentials, same host allowlist, no redirects). Creates the
branch from main head, uploads the staged files from /tmp/ink-check/pr/,
then opens the PR. Idempotent-ish: re-running re-uploads identical blobs
(skipped when the blob SHA already matches) and reuses the open PR.
"""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com"
BRANCH = "feature/ink-dialogue-exit-flag-checks-20261112"
BASE_SHA = "a64d05c16180d6a5b40118e6b8f25100779d4eab"
STAGE = "/tmp/ink-check/pr"

# (repo path, staged filename, blob sha on main or None for new files)
FILES = [
    ("src/lib/wiring/validate-dialogue-cli.ts", "validate-dialogue-cli.ts", None),
    ("tests/dialogue-exit-flag.test.ts", "dialogue-exit-flag.test.ts", None),
    ("src/lib/wiring/validate-dialogue.ts", "validate-dialogue.ts",
     "54c2faf522424f5c021e19e011d977bfda689847"),
    ("package.json", "package.json",
     "e7b4ca1dcd4df2a4885c32cc114b45d61dc3fe6b"),
    (".github/workflows/ci-budgets.yml", "ci-budgets.yml",
     "1a8bd35e2485795ab55e04711336b8d3e6121f7d"),
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def req(method, path, payload=None):
    url = BASE + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data is not None:
        r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return e.code, {"error_body": body}

def main():
    # 1. Branch: create if missing.
    status, out = req("GET", f"/repos/{OWNER}/{REPO}/branches/{BRANCH}")
    if status == 200:
        print(f"branch exists: {BRANCH} @ {out['commit']['sha'][:8]}")
    elif status == 404:
        status, out = req("POST", f"/repos/{OWNER}/{REPO}/git/refs",
                          {"ref": f"refs/heads/{BRANCH}", "sha": BASE_SHA})
        if status not in (200, 201):
            print(f"BRANCH CREATE FAILED {status}: {json.dumps(out)[:500]}"); return 1
        print(f"branch created: {BRANCH} @ {BASE_SHA[:8]}")
    else:
        print(f"BRANCH CHECK FAILED {status}: {json.dumps(out)[:500]}"); return 1

    # 2. Upload files (one commit per file, Contents API).
    for repo_path, staged, base_sha in FILES:
        with open(f"{STAGE}/{staged}", "rb") as f:
            content = base64.b64encode(f.read()).decode()
        # Skip if the branch already has identical content.
        status, cur = req("GET", f"/repos/{OWNER}/{REPO}/contents/{repo_path}?ref={BRANCH}")
        if status == 200 and cur.get("content", "").replace("\n", "") == content:
            print(f"skip (identical on branch): {repo_path}"); continue
        payload = {"message": f"ink dialogue (e): {repo_path}",
                   "content": content, "branch": BRANCH}
        if status == 200 and cur.get("sha"):
            payload["sha"] = cur["sha"]
        status, out = req("PUT", f"/repos/{OWNER}/{REPO}/contents/{repo_path}", payload)
        if status not in (200, 201):
            print(f"UPLOAD FAILED {repo_path} {status}: {json.dumps(out)[:500]}"); return 1
        print(f"uploaded: {repo_path} commit {out['commit']['sha'][:8]}")

    # 3. Open PR if none open from this branch.
    status, prs = req("GET", f"/repos/{OWNER}/{REPO}/pulls?head={OWNER}:{BRANCH}&state=open")
    if status == 200 and prs:
        print(f"PR already open: #{prs[0]['number']} {prs[0]['html_url']}")
        return 0
    body = """Ink / inkjs dialogue with exit/flag checks — step (e).

What was already on main (NOT redone): inkjs ^2.4.0 in package.json, the
inkjs adapter + hand-shaped session (`src/lib/wiring/dialogue-ink.ts`),
the exit/flag validator (`src/lib/wiring/validate-dialogue.ts`), the
compiled Region 1 truck-start story (`region1-truck-start.ink` + `.json`),
and the truck-start scaffolding test. What was missing: the validator was
dead code — no CLI, no npm script, no CI step, no test that a dead end
fails. This PR wires it up, nothing else.

- NEW `src/lib/wiring/validate-dialogue-cli.ts`: script gate for
  `src/lib/wiring/dialogue/*.json` (mirrors `validate-tiled.ts`).
  Validates hand-shaped + compiled-ink files; region1-5 content-only
  files are SKIPPED explicitly (they are beats/entries source material,
  not dialogue yet — a later conversion step owns them), never silently.
  Exit 1 on any error, 0 on pass.
- `src/lib/wiring/validate-dialogue.ts`: adds the audit's
  "every flag set is read somewhere" as a WARNING (not an error): flags
  written but never read by a dialogue condition are surfaced (locked
  file: 10 dojo/iwao flags; truck start: 3 ink vars — consumed by
  game/progression code, reader to be recorded, not invented here).
- NEW `tests/dialogue-exit-flag.test.ts`: live files pass (locked 37
  knots / 189 stitches / 314 lines, truck start 7 knots, 0 errors);
  gate cases FAIL ON PURPOSE (dead-end stitch, flag read with no write,
  divert to a missing knot, choice to a missing stitch, declared flag
  never written); session exit/flag behaviour (exit ends, setFlags land
  on entry, gated choices hide until the flag is set).
- `package.json`: `validate:dialogue` script; new test added to
  `test:tests`. `.github/workflows/ci-budgets.yml`: new test in the
  vitest list + a `validate:dialogue` step after `validate:maps`.

Pokemon-first: a FireRed decomp event script is lock, faceplayer, msgbox,
flag set, then an exit — in that order, with a flag that stops the scene
repeating. The dead-end rule is that structure: a stitch with neither exit
nor a way onward strands the player, like a script that never releases.
No Pokemon dialogue text, town/character/species names, sprites, music,
or code in this PR; Mochiichao words only, in existing slots.

Baseline (verified before this PR, plain-node run of the validator):
locked file 0 errors / 1 warning; truck start 0 errors / 0 warnings;
region1-5 files are "unknown" format (content-only, skipped by the CLI).

Gate status: local verification in progress (see follow-up); do not merge
until build + lint + validate:reference + validate:dialogue pass and the
PR is mergeable CLEAN. No deletions, no force-push, no live DialogueBox
wiring (that is step (i)), no slots 047-146, no held item decided.
"""
    status, out = req("POST", f"/repos/{OWNER}/{REPO}/pulls",
                     {"title": "ink dialogue (e): exit/flag validator CLI + CI gate + tests",
                      "head": BRANCH, "base": "main", "body": body})
    if status not in (200, 201):
        print(f"PR CREATE FAILED {status}: {json.dumps(out)[:800]}"); return 1
    print(f"PR opened: #{out['number']} {out['html_url']} head {out['head']['sha'][:8]}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
