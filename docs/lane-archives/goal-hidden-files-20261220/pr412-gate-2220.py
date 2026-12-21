#!/usr/bin/env python3
"""Check main head + PR #412 gate state — 22:20 run. Read-only."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}
s, main = req("GET", f"/repos/{REPO}/commits/main")
print("MAIN GET:", s, "| sha:", main.get("sha"))
s, pr = req("GET", f"/repos/{REPO}/pulls/412")
print("PR GET:", s, "| state:", pr.get("state"), "| merged:", pr.get("merged"),
      "| mergeable:", pr.get("mergeable"), "| mergeable_state:", pr.get("mergeable_state"))
print(" head:", pr.get("head", {}).get("sha"), "| base:", pr.get("base", {}).get("sha"))
head = pr.get("head", {}).get("sha")
if head:
    s2, runs = req("GET", f"/repos/{REPO}/commits/{head}/check-runs?per_page=50")
    print("check-runs GET:", s2)
    for cr in runs.get("check_runs", []):
        print("  -", cr.get("name"), "| status:", cr.get("status"), "| conclusion:", cr.get("conclusion"))
s, prs = req("GET", f"/repos/{REPO}/pulls?state=open&per_page=100")
print("OPEN PRs:", s, "| count:", len(prs) if isinstance(prs, list) else prs)
if isinstance(prs, list):
    for p in prs: print("  #", p.get("number"), p.get("title", "")[:80])
