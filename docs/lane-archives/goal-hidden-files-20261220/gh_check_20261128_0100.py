#!/usr/bin/env python3
"""Parent GitHub check for autonomous-continue run 2026-11-28 01:00 CST.
Read-only: repo object, main head, open PRs for the fresh-start repo.
Credential route: custom.github-api via dynamic_credentials, api.github.com only, no redirects.
"""
import json, sys, urllib.request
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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(f"/repos/{REPO}")
print(json.dumps({"repo": REPO, "private": repo.get("private"), "fork": repo.get("fork"),
                  "default_branch": repo.get("default_branch"), "pushed_at": repo.get("pushed_at")}))
c = get(f"/repos/{REPO}/commits/main")
print(json.dumps({"main_sha": c["sha"], "date": c["commit"]["committer"]["date"],
                  "message": c["commit"]["message"][:120]}))
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs), "open_pr_numbers": sorted([p["number"] for p in prs], reverse=True)}))
for p in sorted(prs, key=lambda x: -x["number"])[:6]:
    print(json.dumps({"pr": p["number"], "title": p["title"][:100], "updated_at": p["updated_at"], "draft": p.get("draft")}))
