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
        return e.code, {"error": e.code, "body": e.read().decode()[:300]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
rs, repo = get(f"/repos/{R}")
ms, main = get(f"/repos/{R}/branches/main")
ps, pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
gs, pages = get(f"/repos/{R}/pages")
print("repo_status:", rs, "private:", repo.get("private"), "visibility:", repo.get("visibility"), "fork:", repo.get("fork"))
sha = main.get("commit",{}).get("sha")
print("main_status:", ms, "sha:", sha)
print("main_message:", main.get("commit",{}).get("commit",{}).get("message","")[:160])
if isinstance(pulls, list):
    print("open_prs_status:", ps, "count:", len(pulls))
    for p in pulls: print("  PR", p["number"], p["title"][:90], "| head:", p["head"]["sha"][:8])
else: print("open_prs_error:", ps, pulls)
print("pages_status:", gs, pages.get("message") if isinstance(pages, dict) else pages)
if sha and sha != "5fba75a0836606a0226c8c54f470fd931c4077e3":
    cs, commit = get(f"/repos/{R}/commits/{sha}")
    print("new_head_commit_status:", cs, commit.get("commit",{}).get("message","")[:200] if isinstance(commit, dict) else commit)
