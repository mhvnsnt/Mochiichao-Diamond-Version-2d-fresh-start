"""Fresh main-head + open-PRs + Pages check for the 07:52 autonomous-continue run.

Own code for this run (not a re-run of any earlier run's script). Credential
pattern follows the custom.github-api connector doc: surrogate via
dynamic_credentials, api.github.com only, no redirects. Writes a trimmed
summary JSON to hidden_files.
"""
import json
import os
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def get(path):
    req = urllib.request.Request(BASE + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}


out = {}
s, repo = get("")
out["repo_pushed_at"] = repo.get("pushed_at")
out["repo_default_branch"] = repo.get("default_branch")
out["repo_has_pages"] = repo.get("has_pages")

s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = commit.get("sha")
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:120]

s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = sorted(
    [{"number": p["number"], "title": p["title"], "updated_at": p["updated_at"]}
     for p in prs],
    key=lambda x: x["number"],
) if isinstance(prs, list) else {"error": prs}

s, pages = get("/pages")
out["pages_status"] = s
out["pages_body"] = pages if s != 200 else {"status": pages.get("status")}

s, ghp = get("/branches/gh-pages")
out["gh_pages_branch_status"] = s

HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
path = os.path.join(HOME, "gh_check_0752_20261120.out.json")
json.dump(out, open(path, "w"), indent=1)
print("main:", out["main_short"], out["main_date"], "|", out["main_message"])
print("pushed_at:", out["repo_pushed_at"])
print("open PRs:", [p["number"] for p in out["open_prs"]] if isinstance(out["open_prs"], list) else out["open_prs"])
print("pages API:", out["pages_status"], "| gh-pages branch:", out["gh_pages_branch_status"])
print("written", path)
