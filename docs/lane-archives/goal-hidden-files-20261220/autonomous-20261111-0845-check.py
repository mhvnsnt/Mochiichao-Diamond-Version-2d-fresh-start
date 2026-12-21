#!/usr/bin/env python3
"""Check-only run 2026-11-11 08:45 CST: main head, repo flags, open PRs, PR #407 head, gh-pages branch. No writes to GitHub."""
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
            return resp.status, (json.loads(body.decode()) if body else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body}
out = {}
s, repo = get(f"/repos/{REPO}")
out["repo_status"] = s
if isinstance(repo, dict):
    out["repo_private"] = repo.get("private")
    out["repo_fork"] = repo.get("fork")
    out["repo_description"] = repo.get("description")
    out["repo_default_branch"] = repo.get("default_branch")
s, main = get(f"/repos/{REPO}/commits/main")
out["main_status"] = s
if isinstance(main, dict):
    out["main_sha"] = main.get("sha")
    out["main_date"] = main.get("commit", {}).get("committer", {}).get("date")
    out["main_msg"] = main.get("commit", {}).get("message")
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = [{"number": pr["number"], "title": pr.get("title"), "head": (pr.get("head", {}) or {}).get("sha", "")[:12], "mergeable_state": pr.get("mergeable_state")} for pr in prs]
else:
    out["open_prs_error"] = {"status": s, "body": str(prs)[:300]}
s, p407 = get(f"/repos/{REPO}/pulls/407")
if isinstance(p407, dict):
    out["pr407"] = {"state": p407.get("state"), "head": (p407.get("head", {}) or {}).get("sha", "")[:12], "mergeable_state": p407.get("mergeable_state")}
else:
    out["pr407_error"] = {"status": s, "body": str(p407)[:300]}
s, ghp = get(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages_branch_status"] = s
print(json.dumps(out, indent=2))
