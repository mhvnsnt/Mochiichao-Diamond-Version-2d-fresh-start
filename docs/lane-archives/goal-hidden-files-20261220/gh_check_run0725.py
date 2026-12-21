#!/usr/bin/env python3
"""Parent firsthand GitHub check for autonomous-continue run 2026-11-28 07:25 CST (run0725).
Fresh reads only via custom.github-api credential route (api.github.com, no redirects):
fresh-start main head, western-heart main head, fresh-start open PRs,
gh-pages branch presence, title lane files on main via Contents API.
"""
import json, sys, urllib.request, urllib.error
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

try:
    b = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
    print(json.dumps({"gh_pages_branch": b["name"], "sha": b["commit"]["sha"]}))
except urllib.error.HTTPError as e:
    print(json.dumps({"gh_pages_branch": None, "http_status": e.code}))

for path in ("src/lib/titleCardEffects.ts", "docs/title-backgrounds-layer-map.md"):
    f = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/{path}?ref=main")
    print(json.dumps({"path": path, "size": f["size"], "sha": f["sha"]}))
