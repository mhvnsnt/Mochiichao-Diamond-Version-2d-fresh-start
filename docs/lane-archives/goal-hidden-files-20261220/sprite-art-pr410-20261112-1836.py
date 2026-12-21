import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
    req=urllib.request.Request("https://api.github.com"+path, method="GET")
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req,timeout=120) as r: return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read().decode() or "{}")
out={}
s,pr=call(f"/repos/{OWNER}/{REPO}/pulls/410")
out["status"]=s
if s==200:
    out.update({"number":pr["number"],"title":pr["title"],"state":pr["state"],"merged":pr["merged"],
      "mergeable":pr.get("mergeable"),"mergeable_state":pr.get("mergeable_state"),
      "head":pr["head"]["sha"],"base":pr["base"]["ref"],"branch":pr["head"]["ref"],
      "created_at":pr["created_at"],"updated_at":pr["updated_at"],"user":pr["user"]["login"],
      "additions":pr.get("additions"),"deletions":pr.get("deletions"),"changed_files":pr.get("changed_files"),
      "body":(pr.get("body") or "")[:800]})
    s2,files=call(f"/repos/{OWNER}/{REPO}/pulls/410/files?per_page=100")
    if s2==200: out["files"]=[{"f":f["filename"],"status":f["status"],"add":f["additions"],"del":f["deletions"]} for f in files]
    s3,cr=call(f"/repos/{OWNER}/{REPO}/commits/{pr['head']['sha']}/check-runs?per_page=100")
    if s3==200: out["runs"]=[{"name":r["name"],"conclusion":r.get("conclusion"),"status":r.get("status")} for r in cr.get("check_runs",[])]
    else: out["runs_error"]=s3
print(json.dumps(out,indent=2))
