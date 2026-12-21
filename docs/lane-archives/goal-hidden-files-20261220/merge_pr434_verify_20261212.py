#!/usr/bin/env python3
import json, sys, time, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HEAD="0c95fef337380b53330b83b4b77c1e0112e96eca"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            b=r.read();return r.status,(json.loads(b.decode()) if b else {})
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(errors="replace")[:500]
st,pr=call("GET",f"/repos/{R}/pulls/434")
print("pre-merge",st,pr.get("state"),pr.get("mergeable_state"),pr["head"]["sha"])
assert pr["head"]["sha"]==HEAD and pr["mergeable_state"]=="clean" and not pr["merged"]
st,m=call("PUT",f"/repos/{R}/pulls/434/merge",{"sha":HEAD,"merge_method":"merge",
  "commit_title":"Merge PR #434: GitHub Actions Pages deploy + preserved boot-sounds in public/"})
print("merge",st,json.dumps(m)[:400])
assert st==200 and m.get("merged"), m
merge_sha=m["sha"]
time.sleep(5)
st,main=call("GET",f"/repos/{R}/commits/main")
print("main now",main["sha"],main["commit"]["message"][:100])
for p in [".github/workflows/deploy-pages.yml","public/boot-sounds/boot-sound-option-a-two-note-chime.wav",
"public/boot-sounds/boot-sound-option-b-rising-arpeggio.wav","public/boot-sounds/boot-sound-option-c-melodic-logo.wav",
"public/boot-sounds/index.html","public/quickest-2026-ways/index.html"]:
    st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main")
    print("on-main",p,st,f.get("size") if isinstance(f,dict) else f,f.get("sha") if isinstance(f,dict) else "")
st,runs=call("GET",f"/repos/{R}/actions/runs?per_page=10")
for r in runs.get("workflow_runs",[]):
    print("run",r["id"],r["name"],r["head_sha"][:8],r["status"],r["conclusion"],r["created_at"])
print(json.dumps({"merge_sha":merge_sha,"main_sha":main["sha"]}))
