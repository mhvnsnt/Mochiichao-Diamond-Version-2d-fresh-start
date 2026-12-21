import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, main = get(f"/repos/{repo}/commits/main")
s2, prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
s3, repo_obj = get(f"/repos/{repo}")
s4, ghp = get(f"/repos/{repo}/branches/gh-pages")
s5, pages = get(f"/repos/{repo}/pages")
print("MAIN", main["sha"][:7], main["commit"]["committer"]["date"], main["commit"]["message"].split("\n")[0])
print("OPEN_PRS", len(prs))
for p in prs:
    print(" PR", p["number"], p["title"][:90], "| head:", p["head"]["ref"], "| mergeable:", p.get("mergeable_state"))
print("REPO private=", repo_obj.get("private"), "fork=", repo_obj.get("fork"), "has_pages=", repo_obj.get("has_pages"), "default_branch=", repo_obj.get("default_branch"))
print("GH-PAGES branch status:", s4)
print("PAGES api status:", s5, (pages or {}).get("html_url") if pages else None)
json.dump({"main_sha": main["sha"], "main_date": main["commit"]["committer"]["date"],
           "main_msg": main["commit"]["message"].split("\n")[0],
           "open_prs": [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"], "mergeable_state": p.get("mergeable_state")} for p in prs],
           "repo_private": repo_obj.get("private"), "repo_fork": repo_obj.get("fork"),
           "repo_has_pages": repo_obj.get("has_pages"), "gh_pages_branch_status": s4, "pages_api_status": s5},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261105-0505.json","w"), indent=1)
