#!/usr/bin/env python3
"""Check-only GitHub state for mochiichao-autonomous-continue, 2026-11-05 13:10 CST.
Reuses the custom.github-api credential flow (dynamic_credentials surrogate).
No writes, no PRs, no merges."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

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
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}

out = {}
out["repo"] = get(f"/repos/{REPO}")
out["open_prs"] = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["pages"] = get(f"/repos/{REPO}/pages")
out["gh_pages_branch"] = get(f"/repos/{REPO}/branches/gh-pages")
out["recent_commits"] = get(f"/repos/{REPO}/commits?per_page=5")
print(json.dumps(out, indent=2))
