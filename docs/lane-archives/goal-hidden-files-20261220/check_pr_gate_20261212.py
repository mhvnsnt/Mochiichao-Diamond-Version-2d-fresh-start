#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; PR=sys.argv[1]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0015")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            b=r.read();return r.status,(json.loads(b.decode()) if b else {})
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(errors="replace")[:600]
st,pr=call("GET",f"/repos/{R}/pulls/{PR}")
print("pr",st,pr.get("state"),"mergeable",pr.get("mergeable"),pr.get("mergeable_state"),"head",pr["head"]["sha"] if st==200 else pr)
st,files=call("GET",f"/repos/{R}/pulls/{PR}/files?per_page=100")
print("files",st,[(f["filename"],f["status"],f["additions"],f["deletions"]) for f in files] if st==200 else files)
head=pr["head"]["sha"]
st,checks=call("GET",f"/repos/{R}/commits/{head}/check-runs?per_page=100")
if st==200:
    for c in checks["check_runs"]: print("check",c["name"],c["status"],c["conclusion"])
else: print("checks",st,checks)
st,status=call("GET",f"/repos/{R}/commits/{head}/status")
print("status",st,status.get("state") if st==200 else status,
      [(s["context"],s["state"]) for s in status.get("statuses",[])] if st==200 else "")
