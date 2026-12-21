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
s,j=call(f"/repos/{OWNER}/{REPO}/actions/jobs/131600191842")
out["status"]=s
if s==200:
    out["name"]=j.get("name"); out["conclusion"]=j.get("conclusion")
    out["steps"]=[{"name":st["name"],"status":st["status"],"conclusion":st.get("conclusion"),
      "started_at":st.get("started_at"),"completed_at":st.get("completed_at")} for st in j.get("steps",[])]
print(json.dumps(out,indent=2))
