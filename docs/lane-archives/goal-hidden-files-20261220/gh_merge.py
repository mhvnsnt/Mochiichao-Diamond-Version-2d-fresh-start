#!/usr/bin/env python3
"""Merge one gate-checked PR via the GitHub API (parent role).

Usage: gh_merge.py <pr-number> [merge_method]
Reuses the custom.github-api connector's surrogate credential flow
(same as bin/github_api.py / hidden_files/gh_pr_check.py).
Only call after firsthand verification: PR open, mergeable true,
mergeable_state clean, all check-runs success on the head, base = live main.
"""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def merge(pr_number, method="merge"):
    url = f"https://api.github.com/repos/{OWNER}/{REPO}/pulls/{pr_number}/merge"
    body = json.dumps({"merge_method": method}).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="PUT")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", errors="replace"))


if __name__ == "__main__":
    n = sys.argv[1]
    m = sys.argv[2] if len(sys.argv) > 2 else "merge"
    status, out = merge(n, m)
    print(json.dumps({"http": status, **out}, indent=2))
    sys.exit(0 if out.get("merged") else 1)
