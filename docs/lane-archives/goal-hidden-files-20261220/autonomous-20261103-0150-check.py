#!/usr/bin/env python3
"""Check-only: main head, open PRs, Pages status for mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.
Reuses the custom.github-api surrogate credential flow (api.github.com only, no redirects)."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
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

repo = get(REPO)
branch = get(REPO + "/branches/main")
pulls = get(REPO + "/pulls?state=open&per_page=100")
pages = get(REPO + "/pages")
out = {
    "repo_private": repo.get("private"),
    "repo_fork": repo.get("fork"),
    "repo_has_pages": repo.get("has_pages"),
    "repo_pushed_at": repo.get("pushed_at"),
    "repo_open_issues": repo.get("open_issues_count"),
    "main_sha": branch.get("commit", {}).get("sha") if isinstance(branch, dict) else None,
    "main_commit_msg": branch.get("commit", {}).get("commit", {}).get("message") if isinstance(branch, dict) else None,
    "open_prs": [p.get("number") for p in pulls] if isinstance(pulls, list) else pulls,
    "pages_status": pages.get("status") if isinstance(pages, dict) else pages,
    "pages_error": pages.get("error") if isinstance(pages, dict) else None,
}
print(json.dumps(out, indent=2))
