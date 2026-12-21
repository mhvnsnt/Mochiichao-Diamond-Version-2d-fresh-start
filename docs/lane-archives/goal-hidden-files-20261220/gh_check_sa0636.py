#!/usr/bin/env python3
"""Sprite Art show-and-tell GitHub check for 2026-11-28 06:36 CST run.
custom.github-api route, api.github.com only, no redirects."""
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
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"_http_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}

me = get("/user")
print(json.dumps({"me_login": me.get("login"), "me_id": me.get("id"), "error": me.get("_http_error")}))

for repo in ("mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "mhvnsnt/western-heart"):
    c = get(f"/repos/{repo}/commits/main")
    if "_http_error" in c:
        print(json.dumps({"repo": repo, "error": c["_http_error"]}))
    else:
        print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:120]}))

for n in (428, 429):
    pr = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls/{n}")
    if "_http_error" in pr:
        print(json.dumps({"pr": n, "error": pr["_http_error"]}))
    else:
        print(json.dumps({"pr": n, "state": pr["state"], "merged": pr.get("merged"), "title": pr["title"][:100], "mergeable_state": pr.get("mergeable_state"), "updated_at": pr["updated_at"], "head_sha": pr["head"]["sha"]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
if isinstance(prs, list):
    print(json.dumps({"open_pr_count": len(prs), "open_pr_numbers": sorted(p["number"] for p in prs)}))
else:
    print(json.dumps({"open_pr_error": prs}))

pages = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pages")
print(json.dumps({"pages": pages.get("_http_error", pages) if isinstance(pages, dict) else pages}))
