#!/usr/bin/env python3
"""Parent-side check for 2026-11-28 03:30 CST autonomous-continue run:
fresh-start main head + open PRs via custom.github-api route."""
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

repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
c = get(f"/repos/{repo}/commits/main")
print(json.dumps({"repo": repo, "main_sha": c["sha"],
                  "date": c["commit"]["committer"]["date"],
                  "message": c["commit"]["message"][:100]}))

prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print(json.dumps({"open_prs": len(prs),
                  "numbers": sorted(p["number"] for p in prs)}))
for p in sorted(prs, key=lambda x: x["number"]):
    print(json.dumps({"pr": p["number"], "title": p["title"][:90],
                      "updated": p["updated_at"]}))

wh = get("/repos/mhvnsnt/western-heart/commits/main")
print(json.dumps({"repo": "mhvnsnt/western-heart", "main_sha": wh["sha"],
                  "date": wh["commit"]["committer"]["date"],
                  "message": wh["commit"]["message"][:100]}))
