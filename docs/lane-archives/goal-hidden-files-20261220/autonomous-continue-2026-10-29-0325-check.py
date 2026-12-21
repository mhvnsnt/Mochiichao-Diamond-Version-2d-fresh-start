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
        body = e.read().decode()[:500]
        return e.code, {"error": body}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, b = get(f"/repos/{R}/branches/main"); out["branch_main"] = {"status": s, "sha": b.get("commit",{}).get("sha") if isinstance(b,dict) else None, "message": (b.get("commit",{}).get("commit",{}).get("message","")[:200] if isinstance(b,dict) else ""), "parents": b.get("commit",{}).get("parents") if isinstance(b,dict) else None, "raw": b if s!=200 else None}
s, prs = get(f"/repos/{R}/pulls?state=open&per_page=100"); out["open_prs_status"]=s
if isinstance(prs, list):
    out["open_prs"]=[{"number":p["number"],"title":p["title"],"state":p["state"],"head":p["head"]["ref"],"base":p["base"]["ref"],"merged":p.get("merged")} for p in prs]
else: out["open_prs_raw"]=prs
for num in (99,100,101):
    s, p = get(f"/repos/{R}/pulls/{num}")
    out[f"pr{num}"]={"status":s,"state":p.get("state"),"merged":p.get("merged"),"mergeable_state":p.get("mergeable_state"),"title":p.get("title"),"head_sha":p.get("head",{}).get("sha") if isinstance(p.get("head"),dict) else None}
s, c = get(f"/repos/{R}/contents/src/assets/sprites-2d")
out["sprites_dir"]={"status":s,"count":len(c) if isinstance(c,list) else None,"raw":c if not isinstance(c,list) else None}
s, c = get(f"/repos/{R}/contents/docs/FREE-STACK-PRODUCTION-NOTES.md")
out["free_stack_doc"]={"status":s,"size":c.get("size") if isinstance(c,dict) else None}
print(json.dumps(out, indent=1)[:6000])
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-29-0325.json","w"), indent=1)
