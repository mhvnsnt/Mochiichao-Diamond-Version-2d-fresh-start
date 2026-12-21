#!/usr/bin/env python3
"""Open the CI heap-fix PR: give the ci-budgets job 4 GB Node heap.

Root cause (verified 2026-11-12 18:20 run from Actions job logs):
PRs #407/#408/#409 all fail the `budgets` check at the Typecheck step with
`npx tsc --noEmit` dying "JavaScript heap out of memory", exit 134, 0 TS
errors. The repo's tsconfig includes src + tests + tools with
resolveJsonModule, so tsc exceeds Node's default ~2 GB heap on the runner.
Fix: job-level NODE_OPTIONS=--max-old-space-size=4096 in ci-budgets.yml.
The fix PR's own CI run is the self-test (it runs the fixed workflow).
After this merges to main, #407-#409 need a merge-main to pick it up
(pull_request workflows run from the PR merge commit).

PR-only, 1 file changed, 0 deletions. Branch from main cce252c3."""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/ci-budgets-heap-20261112"
MAIN_SHA = "cce252c3206926b2e8202c35a6dcce063b837ea7"
PATH = ".github/workflows/ci-budgets.yml"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}

# 1. Branch must not already exist.
s, o = req("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
if s == 200:
    print("branch already exists, aborting:", o.get("object", {}).get("sha"))
    sys.exit(1)
print("branch absent, creating from main", MAIN_SHA[:7])
s, o = req("POST", f"/repos/{REPO}/git/refs",
           {"ref": f"refs/heads/{BRANCH}", "sha": MAIN_SHA})
print("create branch:", s, o.get("ref", o))
if s != 201:
    sys.exit(1)

# 2. Fetch current workflow file from main, verify content matches expectation.
s, o = req("GET", f"/repos/{REPO}/contents/{PATH}?ref=main")
if s != 200:
    print("fetch main file failed:", s, o)
    sys.exit(1)
cur = base64.b64decode(o["content"]).decode()
blob_sha = o["sha"]
assert "run: npx tsc --noEmit" in cur, "unexpected main content"
assert "NODE_OPTIONS" not in cur, "heap fix already present"
print("main blob sha:", blob_sha, "bytes:", len(cur))

new = cur.replace(
    "  budgets:\n    runs-on: ubuntu-latest\n",
    "  budgets:\n    runs-on: ubuntu-latest\n"
    "    # tsc --noEmit OOMs at Node's default ~2 GB heap on this repo\n"
    "    # (tsconfig includes src + tests + tools with resolveJsonModule;\n"
    "    # PRs #407/#408/#409 all died with \"JavaScript heap out of memory\",\n"
    "    # exit 134, 0 TS errors). Give every Node step 4 GB of heap.\n"
    "    env:\n"
    "      NODE_OPTIONS: --max-old-space-size=4096\n")
assert new != cur and "max-old-space-size=4096" in new

# 3. Commit the updated file to the branch (Contents API).
s, o = req("PUT", f"/repos/{REPO}/contents/{PATH}",
           {"message": "CI: give budgets job 4 GB Node heap (tsc OOM, PRs #407-409)",
            "content": base64.b64encode(new.encode()).decode(),
            "branch": BRANCH, "sha": blob_sha})
print("upload:", s, o.get("content", {}).get("sha", o))
if s not in (200, 201):
    sys.exit(1)

# 4. Open the PR.
body = "\n".join([
    "CI fix: the `budgets` check fails on every current PR at the Typecheck step, not on code.",
    "",
    "Root cause (verified from the Actions job logs this run):",
    "- PR #407 (job 130397113393), #408 (job 130970003012), #409 (job 130981511115) all die in `npx tsc --noEmit` with `FATAL ERROR: JavaScript heap out of memory`, exit code 134, 0 `error TS` lines.",
    "- The repo tsconfig includes `src` + `tests` + `tools` with `resolveJsonModule`, so tsc exceeds Node's default ~2 GB heap on the runner.",
    "",
    "Fix: job-level `NODE_OPTIONS: --max-old-space-size=4096` in `.github/workflows/ci-budgets.yml` (1 file, 0 deletions). This PR's own CI run is the self-test — it runs the fixed workflow.",
    "",
    "Follow-up after merge: PRs #407/#408/#409 need a merge-main to pick up the fixed workflow (pull_request workflows run from the PR merge commit).",
    "",
    "Not in this PR: no game code, no art, no other workflow changes; Pages publish still held separately.",
])
s, o = req("POST", f"/repos/{REPO}/pulls",
           {"title": "CI: give budgets job 4 GB Node heap (tsc OOM, PRs #407-409)",
            "head": BRANCH, "base": "main", "body": body})
print("PR create:", s)
print(json.dumps(o, indent=2)[:2000])
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261112-1820-pr-result.json", "w") as f:
    json.dump({"status": s, "pr": o}, f, indent=2)
