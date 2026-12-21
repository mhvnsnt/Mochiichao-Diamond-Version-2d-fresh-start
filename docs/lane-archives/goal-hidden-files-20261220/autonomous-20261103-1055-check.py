#!/usr/bin/env python3
"""Check-only: live main head, open PRs, repo visibility for the fresh-start repo.
Reuses the registered custom.github-api credential flow (same as bin/github_api.py)."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")[:300]}

R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(f"/repos/{R}")
main = get(f"/repos/{R}/commits/main")
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {
    "repo_api": {
        "private": repo.get("private"), "fork": repo.get("fork"),
        "has_pages": repo.get("has_pages"), "pushed_at": repo.get("pushed_at"),
    },
    "main_sha": main.get("sha"),
    "main_commit_msg": (main.get("commit") or {}).get("message"),
    "main_commit_date": ((main.get("commit") or {}).get("committer") or {}).get("date"),
    "open_prs": [p["number"] for p in pulls] if isinstance(pulls, list) else pulls,
}
print(json.dumps(out, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-check-20261103-1055.json", "w") as f:
    json.dump(out, f, indent=2)
