import json, sys, urllib.request, urllib.error, shutil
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
out={}
out["repo"]=get(f"/repos/{R}")
out["main_branch"]=get(f"/repos/{R}/branches/main")
out["open_pulls"]=get(f"/repos/{R}/pulls?state=open&per_page=100")
out["recent_commits"]=get(f"/repos/{R}/commits?per_page=5")
mb = out["main_branch"]
print("MAIN:", mb.get("commit",{}).get("sha"), "|", mb.get("commit",{}).get("commit",{}).get("message","")[:120].replace("\n"," / "), "|", mb.get("commit",{}).get("commit",{}).get("committer",{}).get("date"))
print("REPO private:", out["repo"].get("private"), "fork:", out["repo"].get("fork"), "has_pages:", out["repo"].get("has_pages"), "default:", out["repo"].get("default_branch"), "size_kb:", out["repo"].get("size"))
pulls=out["open_pulls"]
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls), [p["number"] for p in pulls])
    for p in pulls: print("  ", p["number"], p["title"][:100], "| mergeable_state:", p.get("mergeable_state"), "| head:", p["head"]["sha"][:8])
else:
    print("OPEN PRs error:", pulls)
rc = out["recent_commits"]
if isinstance(rc, list):
    for c in rc: print("COMMIT:", c["sha"][:8], c["commit"]["committer"]["date"], c["commit"]["message"][:100].replace("\n"," / "))
print("DISK home:", shutil.disk_usage("/home/hatch"))
print("DISK tmp:", shutil.disk_usage("/tmp"))
json.dump(out, open("/tmp/autonomous-20261108-0755-check.json","w"), indent=1, default=str)
print("written /tmp/autonomous-20261108-0755-check.json")
