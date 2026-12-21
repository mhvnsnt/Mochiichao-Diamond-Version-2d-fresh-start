#!/usr/bin/env python3
"""Check-only: main head, open PR numbers, Pages status for the fresh-start repo.
Reuses the registered custom.github-api credential surrogate mechanism only;
no credential value is read, logged, or embedded."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

BASE = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode("utf-8", errors="replace")[:500]}

def main():
    out = {}
    s, branch = get("/branches/main")
    out["branch_status"] = s
    out["main_sha"] = branch.get("commit", {}).get("sha") if isinstance(branch, dict) else None
    out["main_commit_message"] = branch.get("commit", {}).get("commit", {}).get("message") if isinstance(branch, dict) else None
    s, repo = get("")
    out["repo_status"] = s
    out["private"] = repo.get("private") if isinstance(repo, dict) else None
    out["visibility"] = repo.get("visibility") if isinstance(repo, dict) else None
    out["pushed_at"] = repo.get("pushed_at") if isinstance(repo, dict) else None
    s, pulls = get("/pulls?state=open&per_page=100")
    out["pulls_status"] = s
    out["open_pr_numbers"] = sorted(p["number"] for p in pulls) if isinstance(pulls, list) else pulls
    s, pages = get("/pages")
    out["pages_status"] = s
    out["pages_body"] = pages if s != 200 else {"html_url": pages.get("html_url")}
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
