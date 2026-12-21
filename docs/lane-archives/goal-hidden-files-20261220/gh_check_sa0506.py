#!/usr/bin/env python3
"""Sprite Art show-and-tell GitHub check for 2026-11-28 04:56 CST run.
custom.github-api route, api.github.com only, no redirects."""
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

me = get("/user")
print(json.dumps({"me_login": me.get("login"), "me_id": me.get("id")}))

for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:100]}))

for n in (428, 429):
    try:
        pr = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls/{n}")
        print(json.dumps({"pr": n, "state": pr["state"], "merged": pr.get("merged"), "title": pr["title"][:100], "mergeable_state": pr.get("mergeable_state"), "updated_at": pr["updated_at"], "head_sha": pr["head"]["sha"]}))
    except Exception as e:
        print(json.dumps({"pr": n, "error": str(e)[:200]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs), "open_pr_numbers": sorted(p["number"] for p in prs)}))
