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
    except Exception as e:
        return {"error": str(e)[:200]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
mb=get(f"/repos/{R}/branches/main")
pulls=get(f"/repos/{R}/pulls?state=open&per_page=100")
print("MAIN:", mb.get("commit",{}).get("sha"), "|", mb.get("commit",{}).get("commit",{}).get("message","")[:120], "|", mb.get("commit",{}).get("commit",{}).get("committer",{}).get("date"))
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls), [p["number"] for p in pulls])
    for p in pulls: print("  ", p["number"], p["title"][:100], "| head:", p["head"]["sha"][:8], "| draft:", p.get("draft"), "| created:", p.get("created_at"))
else:
    print("OPEN PRs error:", pulls)
closed=get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
if isinstance(closed, list):
    for p in closed:
        if p.get("merged_at"): print("MERGED:", p["number"], p["title"][:100], "| merged_at:", p["merged_at"], "| merge_sha:", p.get("merge_commit_sha"))
json.dump({"main":mb,"open_pulls":pulls,"closed":closed}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261109-0236-raw.json","w"), indent=1, default=str)
