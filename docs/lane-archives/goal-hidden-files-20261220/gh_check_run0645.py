#!/usr/bin/env python3
"""Parent firsthand GitHub check for autonomous-continue run 2026-11-28 06:45 CST (run0645).
Fresh reads only via custom.github-api credential route (api.github.com, no redirects):
fresh-start main head, western-heart main head, fresh-start open PRs.
"""
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

for repo in ("mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "mhvnsnt/western-heart"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"],
                      "date": c["commit"]["committer"]["date"],
                      "message": c["commit"]["message"][:80]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs),
                  "open_pr_numbers": sorted(p["number"] for p in prs),
                  "pr428_open": any(p["number"] == 428 for p in prs),
                  "pr429_open": any(p["number"] == 429 for p in prs)}))
