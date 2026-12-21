#!/usr/bin/env python3
"""Autonomous continue check 2026-11-06 03:40 CST. Read-only GitHub API + Pages checks.
Compares against 03:35 state: main 0df573a2e82fe30ce64a9d4abf85cdae6f559361,
open PRs [47,48,49,50,51,52,53,54,55,56,57,58,223,312], Pages 404, repo public."""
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
            return resp.status, (json.loads(body.decode("utf-8")) if body else {})
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", errors="replace") or "{}")

def raw_get(url):
    req = urllib.request.Request(url, method="GET")
    req.add_header("User-Agent", "Muse-Pages-Check")
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return resp.status, resp.read()[:200].decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200].decode("utf-8", errors="replace")
    except Exception as e:
        return "ERR", str(e)

out = {}
s, repo = get(f"/repos/{REPO}")
out["repo_status"] = s
out["repo_private"] = repo.get("private") if isinstance(repo, dict) else None
out["repo_default_branch"] = repo.get("default_branch") if isinstance(repo, dict) else None
out["repo_pushed_at"] = repo.get("pushed_at") if isinstance(repo, dict) else None

s, commit = get(f"/repos/{REPO}/commits/main")
out["main_commit_status"] = s
out["main_head"] = commit.get("sha") if isinstance(commit, dict) else None
out["main_head_msg"] = (commit.get("commit", {}).get("message", "")[:120]) if isinstance(commit, dict) else None
out["main_head_date"] = (commit.get("commit", {}).get("committer", {}).get("date")) if isinstance(commit, dict) else None

s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["prs_status"] = s
if isinstance(prs, list):
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_prs_detail"] = [{"n": p["number"], "title": p["title"][:80], "head": p["head"]["sha"][:12]} for p in prs]
else:
    out["open_prs"] = None
    out["open_prs_error"] = prs

s, ghp = get(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages_branch_status"] = s

s, pages = get(f"/repos/{REPO}/pages")
out["pages_api_status"] = s
if isinstance(pages, dict):
    out["pages_status"] = pages.get("status")
    out["pages_url"] = pages.get("html_url")
    out["pages_source"] = pages.get("source")

st, _ = raw_get("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["live_pages_get"] = st

print(json.dumps(out, indent=2))
