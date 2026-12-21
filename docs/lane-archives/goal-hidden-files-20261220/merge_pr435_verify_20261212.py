#!/usr/bin/env python3
import json, sys, time, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; HEAD="f9e87a56b9c0a0b2f902cea8a3bbb2433ad350b2"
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
st,pr=call("GET",f"/repos/{R}/pulls/435")
print("pre",st,pr.get("state"),pr.get("mergeable_state"),pr["head"]["sha"])
assert pr["head"]["sha"]==HEAD and pr["mergeable_state"]=="clean" and not pr["merged"]
st,m=call("PUT",f"/repos/{R}/pulls/435/merge",{"sha":HEAD,"merge_method":"merge",
 "commit_title":"Merge PR #435: Fix browser tab title to Mochiichao: Diamond Version"})
print("merge",st,json.dumps(m)[:300]); assert st==200 and m.get("merged")
time.sleep(5)
st,main=call("GET",f"/repos/{R}/commits/main"); print("main",main["sha"],main["commit"]["message"][:90])
for p,sha,size in [("index.html","c83e016f89c9a38be29fcf8350ba1f6b1e364d45",899),
                   ("tests/e2e/gates.spec.ts","85670111348dc89af70928c9ad20383a0cc8e202",7927)]:
    st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main")
    print("on-main",p,st,f.get("sha"),f.get("size"),"MATCH" if f.get("sha")==sha and f.get("size")==size else "MISMATCH")
st,runs=call("GET",f"/repos/{R}/actions/runs?per_page=8")
for r in runs.get("workflow_runs",[]):
    print("run",r["id"],r["name"],r["head_sha"][:8],r["status"],r["conclusion"])
print(json.dumps({"merge_sha":m["sha"],"main_sha":main["sha"]}))
