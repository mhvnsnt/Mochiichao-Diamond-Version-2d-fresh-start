#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; HEAD="49cb936a10dce67c2f3cbd3a6ed19ca2f7481104"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0015")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            b=r.read();return r.status,(json.loads(b.decode()) if b else {})
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(errors="replace")[:800]
st,checks=call(f"/repos/{R}/commits/{HEAD}/check-runs?per_page=100")
for c in checks["check_runs"]:
    print(c["name"],c["id"],c["status"],c["conclusion"],c.get("details_url"))
    if c["name"]=="playwright":
        print(json.dumps(c.get("output"),indent=1)[:3000])
        st,ann=call(f"/repos/{R}/check-runs/{c['id']}/annotations")
        print("annotations",st,json.dumps(ann)[:3000])
st,runs=call(f"/repos/{R}/actions/runs?head_sha={HEAD}&per_page=20")
for r in runs.get("workflow_runs",[]):
    print("run",r["id"],r["name"],r["status"],r["conclusion"],r["html_url"])
    st,jobs=call(f"/repos/{R}/actions/runs/{r['id']}/jobs?per_page=20")
    for j in jobs.get("jobs",[]):
        print(" job",j["id"],j["name"],j["status"],j["conclusion"])
        for s in j.get("steps",[]):
            if s["conclusion"] not in ("success","skipped",None): print("  step",s["name"],s["conclusion"])
