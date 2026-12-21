#!/usr/bin/env python3
"""Fetch PR #365 files/state only. Read-only."""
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
pr = get(f"/repos/{REPO}/pulls/365")
files = get(f"/repos/{REPO}/pulls/365/files?per_page=100")
print(json.dumps({"number": pr.get("number"), "title": pr.get("title"), "state": pr.get("state"),
                  "merged": pr.get("merged"), "merge_commit_sha": pr.get("merge_commit_sha"),
                  "additions": pr.get("additions"), "deletions": pr.get("deletions"),
                  "changed_files": pr.get("changed_files"),
                  "files": [f.get("filename") for f in files if isinstance(f, dict)]}, indent=2))
