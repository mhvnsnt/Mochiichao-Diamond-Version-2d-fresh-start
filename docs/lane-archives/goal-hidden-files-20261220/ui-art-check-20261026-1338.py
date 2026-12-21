#!/usr/bin/env python3
"""Read-only UI-lane check: open PRs + status of #178/#179 + main head.
No writes to the repo, no token printed."""
import json, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request(BASE + path, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
        raw = resp.read().decode()
        return resp.status, json.loads(raw) if raw else {}

_, branch = get(f"/repos/{OWNER}/{REPO}/branches/main")
main_sha = branch["commit"]["sha"]
print("main:", main_sha)
for n in (178, 179):
    _, pr = get(f"/repos/{OWNER}/{REPO}/pulls/{n}")
    print(n, "state=", pr.get("state"), "merged=", pr.get("merged"),
          "mergeable=", pr.get("mergeable"), "mergeable_state=", pr.get("mergeable_state"),
          "head=", (pr.get("head") or {}).get("sha"),
          "merged_at=", pr.get("merged_at"),
          "title=", pr.get("title"),
          "add=", pr.get("additions"), "del=", pr.get("deletions"),
          "files=", pr.get("changed_files"))
_, prs = get(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("open_count:", len(prs))
for pr in prs:
    print("OPEN", pr["number"], (pr.get("head") or {}).get("sha"), pr.get("title"))
