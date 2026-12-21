import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode(errors="replace")[:300]}
repo="/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main=get(repo+"/commits/main?per_page=1")
pulls=get(repo+"/pulls?state=open&per_page=100")
print(json.dumps({"main_sha": main.get("sha"), "main_date": (main.get("commit") or {}).get("committer",{}).get("date"), "main_msg": (main.get("commit") or {}).get("message","")[:160],
 "open_prs": len(pulls) if isinstance(pulls,list) else pulls,
 "pr_numbers": sorted([p["number"] for p in pulls], reverse=True) if isinstance(pulls,list) else [],
 "pr_heads": {p["number"]: (p.get("head") or {}).get("sha","")[:8] for p in pulls} if isinstance(pulls,list) else {}}))
