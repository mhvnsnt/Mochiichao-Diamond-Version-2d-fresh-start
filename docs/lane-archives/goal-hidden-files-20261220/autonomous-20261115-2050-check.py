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
mb=get(f"/repos/{R}/branches/main")
print("MAIN:", mb.get("commit",{}).get("sha"), "|", mb.get("commit",{}).get("commit",{}).get("message","")[:120])
print("MAIN date:", mb.get("commit",{}).get("commit",{}).get("committer",{}).get("date"))
pulls=get(f"/repos/{R}/pulls?state=open&per_page=100")
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls), [p["number"] for p in pulls])
    for p in pulls: print("  ", p["number"], p["title"][:90], "|", p.get("mergeable_state"), "| head:", p["head"]["sha"][:8])
else:
    print("OPEN PRs error:", pulls)
pages=get(f"/repos/{R}/pages")
print("PAGES API:", pages if isinstance(pages, dict) and "error" in pages else {k: pages.get(k) for k in ("status","url","html_url","build_type")})
json.dump({"main":mb,"pulls":pulls,"pages":pages}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261115-2050-check.json","w"), indent=1, default=str)
print("written check json")
