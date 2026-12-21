import json, sys, os, subprocess
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
pulls_open = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {"main": main["commit"]["sha"], "main_commit_date": main["commit"]["commit"]["committer"]["date"],
 "main_message": main["commit"]["commit"]["message"].splitlines()[0],
 "recent_commits": [[c["sha"], c["commit"]["committer"]["date"], c["commit"]["message"].splitlines()[0]] for c in commits],
 "open_prs": [[p["number"], p["title"], p["head"]["sha"]] for p in pulls_open]}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261104-1545-check.json","w"), indent=1)
# extra: repo + pages status (best-effort, errors recorded not hidden)
try:
    repo = get(f"/repos/{R}")
    out["repo_api"] = {"private": repo.get("private"), "fork": repo.get("fork"), "has_pages": repo.get("has_pages"), "created_at": repo.get("created_at"), "description": repo.get("description"), "default_branch": repo.get("default_branch")}
except Exception as e:
    out["repo_api_error"] = str(e)
try:
    pages = get(f"/repos/{R}/pages")
    out["pages_api"] = {"status": pages.get("status"), "html_url": pages.get("html_url")}
except Exception as e:
    out["pages_api_error"] = str(e)
try:
    ghp = get(f"/repos/{R}/branches/gh-pages")
    out["gh_pages_branch"] = ghp["commit"]["sha"]
except Exception as e:
    out["gh_pages_branch_error"] = str(e)
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261104-1545-check.json","w"), indent=1)
print(json.dumps({"repo_api": out.get("repo_api"), "pages_api": out.get("pages_api"), "pages_api_error": out.get("pages_api_error"), "gh_pages_branch_error": out.get("gh_pages_branch_error")}, indent=1))
