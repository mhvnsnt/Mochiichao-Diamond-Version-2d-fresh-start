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
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode()[:500]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out={}
out["repo"]=get(f"/repos/{R}")
out["main_branch"]=get(f"/repos/{R}/branches/main")
out["open_pulls"]=get(f"/repos/{R}/pulls?state=open&per_page=100")
out["latest_closed"]=get(f"/repos/{R}/pulls?state=closed&per_page=5&sort=updated&direction=desc")
print("MAIN:", out["main_branch"].get("commit",{}).get("sha"), "|", (out["main_branch"].get("commit",{}).get("commit",{}).get("message") or "")[:120])
print("REPO private:", out["repo"].get("private"), "fork:", out["repo"].get("fork"), "default:", out["repo"].get("default_branch"), "has_pages:", out["repo"].get("has_pages"))
pulls=out["open_pulls"]
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls))
    for p in pulls: print(" ", p["number"], (p["title"] or "")[:90], "| mergeable_state:", p.get("mergeable_state"), "| head:", (p["head"]["sha"] or "")[:8])
else: print("OPEN PRs error:", pulls)
lc=out["latest_closed"]
if isinstance(lc, list):
    for p in lc[:3]:
        print("CLOSED:", p["number"], "merged:", p.get("merged_at"), (p["title"] or "")[:80])
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261105-2155.json","w"), indent=1, default=str)
print("written /tmp check json")
