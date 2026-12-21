"""Fresh main-head + open-PRs + Pages check for the 01:06 sprite-art show-and-tell run.

Same credential pattern as prior gh_check scripts: surrogate via
dynamic_credentials, api.github.com only, no redirects. Writes a trimmed
summary JSON to home disk (hidden_files).
"""
import json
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
out["repo_status"] = s
out["repo_pushed_at"] = repo.get("pushed_at")
s, branch = get("/branches/main")
out["branch_status"] = s
out["main_head"] = branch.get("commit", {}).get("sha")
out["main_commit_date"] = branch.get("commit", {}).get("commit", {}).get("committer", {}).get("date")
s, prs = get("/pulls?state=open&per_page=100")
out["prs_status"] = s
out["open_prs"] = sorted([p["number"] for p in prs]) if isinstance(prs, list) else prs
s, pages = get("/pages")
out["pages_status"] = s
out["pages_error"] = pages.get("message") if isinstance(pages, dict) else str(pages)[:200]

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/gh_check_0106.out.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
