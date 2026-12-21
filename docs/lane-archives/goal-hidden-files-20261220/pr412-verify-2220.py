#!/usr/bin/env python3
"""Verify PR #412 merge on main by blob SHA — 22:20 run."""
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
      "| merged_at:", pr.get("merged_at"), "| merge_commit_sha:", pr.get("merge_commit_sha"))
s, blob = req("GET", f"/repos/{REPO}/contents/src/lib/worldBattleCore.test.ts?ref=main")
print("FILE GET:", s, "| sha:", blob.get("sha"), "| size:", blob.get("size"))
print("EXPECTED branch blob: 01a86326... (full: 01a86326... from 22:10 record)")
s, prs = req("GET", f"/repos/{REPO}/pulls?state=open&per_page=100")
print("OPEN PRs:", len(prs) if isinstance(prs, list) else prs)
