#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            b=r.read(); return r.status,(json.loads(b.decode()) if b else {})
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")[:500]
st,d=call("POST",f"/repos/{R}/pages",{"build_type":"workflow"})
print("POST pages workflow:",st,json.dumps(d)[:500] if not isinstance(d,str) else d)
st,d=call("GET",f"/repos/{R}/pages")
print("GET pages:",st,json.dumps({k:d.get(k) for k in ("status","build_type","html_url","source")}) if isinstance(d,dict) else d)
st,d=call("GET",f"/repos/{R}/pulls/434")
print("PR434:",st,json.dumps({k:d.get(k) for k in ("state","mergeable","mergeable_state","merged")}) if isinstance(d,dict) else d)
st,d=call("GET",f"/repos/{R}/commits/0c95fef337380b53330b83b4b77c1e0112e96eca/check-runs")
if st==200:
    print("checks:",json.dumps([{"name":c["name"],"status":c["status"],"conclusion":c["conclusion"]} for c in d["check_runs"]]))
else:
    print("checks:",st,d)
