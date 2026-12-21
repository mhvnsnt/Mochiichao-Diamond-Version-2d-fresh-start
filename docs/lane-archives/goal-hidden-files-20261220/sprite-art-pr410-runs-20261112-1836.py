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
s,cr=call(f"/repos/{OWNER}/{REPO}/commits/7175b086acaa1306f4180aff156b2498dd312641/check-runs?per_page=100")
out["check_runs_status"]=s
if s==200:
    out["runs"]=[{"id":r["id"],"name":r["name"],"status":r["status"],"conclusion":r.get("conclusion"),
      "started_at":r.get("started_at"),"completed_at":r.get("completed_at"),"details_url":r.get("details_url"),
      "head_sha":r["head_sha"][:7]} for r in cr.get("check_runs",[])]
s,wr=call(f"/repos/{OWNER}/{REPO}/actions/runs?head_sha=7175b086acaa1306f4180aff156b2498dd312641&per_page=20")
out["wf_status"]=s
if s==200:
    out["wf_runs"]=[{"id":w["id"],"name":w["name"],"event":w["event"],"status":w["status"],"conclusion":w.get("conclusion"),
      "created_at":w["created_at"],"updated_at":w["updated_at"],"head_branch":w["head_branch"],"html_url":w["html_url"]} for w in wr.get("workflow_runs",[])]
print(json.dumps(out,indent=2))
