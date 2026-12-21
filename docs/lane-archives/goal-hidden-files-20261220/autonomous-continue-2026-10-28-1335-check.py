#!/usr/bin/env python3
"""Autonomous continue 13:30 check: BOTH repo names, main head, gh-pages, open PRs (read-only)."""
import json, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1335-check.json"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}

def check_repo(repo):
    r = {}
    _, main = call("GET", f"/repos/{OWNER}/{repo}/branches/main")
    if "commit" in main:
        r["main_sha"] = main["commit"]["sha"]
        r["main_message"] = main["commit"]["commit"]["message"][:200]
        print(repo, "MAIN:", r["main_sha"], r["main_message"][:120], flush=True)
    else:
        r["main_error"] = main
        print(repo, "MAIN ERROR:", main, flush=True)
    _, gp = call("GET", f"/repos/{OWNER}/{repo}/branches/gh-pages")
    if "commit" in gp:
        r["gh_pages_sha"] = gp["commit"]["sha"]
        print(repo, "GH-PAGES:", r["gh_pages_sha"], flush=True)
    else:
        r["gh_pages_error"] = gp
        print(repo, "GH-PAGES ERROR:", gp, flush=True)
    _, prs = call("GET", f"/repos/{OWNER}/{repo}/pulls?state=open&per_page=100")
    if isinstance(prs, list):
        r["open_prs"] = [(p["number"], p["title"][:80]) for p in prs]
        print(repo, "OPEN PRs:", r["open_prs"], flush=True)
    else:
        r["open_prs_error"] = prs
        print(repo, "OPEN PRs ERROR:", prs, flush=True)
    _, repoinfo = call("GET", f"/repos/{OWNER}/{repo}")
    if "full_name" in repoinfo:
        r["private"] = repoinfo.get("private")
        r["fork"] = repoinfo.get("fork")
        r["created_at"] = repoinfo.get("created_at")
        r["pushed_at"] = repoinfo.get("pushed_at")
        print(repo, "INFO private:", r["private"], "fork:", r["fork"], "created:", r["created_at"], "pushed:", r["pushed_at"], flush=True)
    return r

def pr_detail(repo, n):
    _, d = call("GET", f"/repos/{OWNER}/{repo}/pulls/{n}")
    if "mergeable" in d:
        print(repo, f"PR#{n}:", "mergeable", d.get("mergeable"), "state", d.get("mergeable_state"), "head", d.get("head",{}).get("sha"), flush=True)
        return {"mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"), "head": d.get("head",{}).get("sha")}
    print(repo, f"PR#{n} ERROR:", d, flush=True)
    return {"error": d}

def main():
    result = {}
    result["private_pr_details"] = {n: pr_detail("Mochiichao-Diamond-Version-2d-fresh-start", n) for n in (19, 20, 21, 22, 38, 5)}
    for repo in ("Mochiichao-Diamond-Version-2d-public-fork", "Mochiichao-Diamond-Version-2d-fresh-start"):
        result[repo] = check_repo(repo)
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2)
    print("WROTE", OUT)
    return 0

if __name__ == "__main__":
    sys.exit(main())
