#!/usr/bin/env python3
"""Autonomous-continue check 2026-11-04 01:00 CST: main head, repo meta, open PRs, Pages API."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode("utf-8", errors="replace")[:500]}

out = {}
s, repo = get(f"/repos/{REPO}")
out["repo_status"] = s
out["repo"] = {k: repo.get(k) for k in ("full_name", "private", "visibility", "default_branch", "pushed_at")} if s == 200 else repo
s, main = get(f"/repos/{REPO}/commits/main")
out["main_status"] = s
if s == 200:
    out["main_sha"] = main.get("sha")
    c = main.get("commit", {})
    out["main_message"] = c.get("message", "")[:200]
    out["main_date"] = c.get("committer", {}).get("date")
else:
    out["main_error"] = main
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["prs_status"] = s
if s == 200:
    out["open_prs"] = [p["number"] for p in prs]
    out["open_pr_count"] = len(prs)
else:
    out["prs_error"] = prs
s, pages = get(f"/repos/{REPO}/pages")
out["pages_status"] = s
out["pages"] = pages if s == 200 else {"body": str(pages)[:300]}
print(json.dumps(out, indent=2))
