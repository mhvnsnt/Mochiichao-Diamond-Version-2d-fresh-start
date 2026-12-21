#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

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
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": e.code, "body": e.read().decode("utf-8", errors="replace")}))
        sys.exit(1)

repo = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print(json.dumps({
    "repo_private": repo.get("private"),
    "repo_fork": repo.get("fork"),
    "repo_has_pages": repo.get("has_pages"),
    "repo_open_issues": repo.get("open_issues_count"),
    "repo_pushed_at": repo.get("pushed_at"),
    "main_sha": main.get("sha"),
    "main_message": (main.get("commit") or {}).get("message"),
    "main_date": ((main.get("commit") or {}).get("committer") or {}).get("date"),
    "open_prs": sorted(p["number"] for p in prs),
}, indent=2))
