#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error, hashlib, os
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path,method="GET")
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-sprite-art-20261212")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            return r.status,json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(errors="replace")[:500]
st,main=call(f"/repos/{R}/commits/main"); print("main",st,main.get("sha"),main.get("commit",{}).get("message","")[:160],main.get("commit",{}).get("committer",{}).get("date"))
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open",st,len(prs) if isinstance(prs,list) else prs,[p["number"] for p in prs] if isinstance(prs,list) else "")
for n in (443,444,445,446,447,448,449,450,451,452):
    st,pr=call(f"/repos/{R}/pulls/{n}"); pr=pr if isinstance(pr,dict) else {}; print(f"pr{n}",st,pr.get("state"),"merged",pr.get("merged"),"merged_at",pr.get("merged_at"),"merge_commit",pr.get("merge_commit_sha"),"changed",pr.get("changed_files"),"+",pr.get("additions"),"-",pr.get("deletions"),pr.get("title"))
    st,files=call(f"/repos/{R}/pulls/{n}/files?per_page=100"); print(f"pr{n}_files",st,[(f["filename"],f["status"],f["additions"],f["deletions"]) for f in files] if isinstance(files,list) else files)
for p in ["/home/hatch/workspace/mochiichao-work/sprite-art-lane-log.md","/home/hatch/workspace/mochiichao-work/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md","/home/hatch/workspace/mochiichao-work/sprite-art/CHECKPOINT-COORDINATOR.md"]:
    d=open(p,'rb').read(); print("file",p,len(d),hashlib.md5(d).hexdigest()[:8])
base="/home/hatch/workspace/mochiichao-work/sprites-bake"
for sub in sorted(os.listdir(base)):
    full=os.path.join(base,sub)
    if os.path.isdir(full):
        pngs=sum(1 for _,_,fs in os.walk(full) for f in fs if f.lower().endswith(".png"))
        allf=sum(len(fs) for _,_,fs in os.walk(full))
        if pngs: print("bake",sub,pngs,allf)
