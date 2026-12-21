#!/usr/bin/env python3
import json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; HEAD="aaa3a1edec854e8f7c297ab3b8ce0fde1739d8ad"; FILES={"src/components/game/TitleStartScreen.tsx":("f5dfbe26abcd0973aa81f10eaddf8145770568cf",13865),"src/components/IntroSequence.tsx":("d9d15ea45ba183d90adca7110fff4633f488b542",67802)}
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0045")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
for attempt in range(24):
 st,pr=call("GET",f"/repos/{R}/pulls/438")
 st2,checks=call("GET",f"/repos/{R}/commits/{HEAD}/check-runs?per_page=50")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(attempt,"pr",pr.get("state"),pr.get("mergeable_state"),"changed",pr.get("changed_files"),"+",pr.get("additions"),"-",pr.get("deletions"),runs,flush=True)
 assert pr["head"]["sha"]==HEAD
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral") for _,_,c in runs),runs
  assert all(c=="success" for n,_,c in runs if n in ("guard","playwright","budgets")),runs
  break
 time.sleep(20)
else:
 print("CI not finished; not merging"); sys.exit(2)
st,pr=call("GET",f"/repos/{R}/pulls/438"); print("pre-merge",pr.get("mergeable_state"),pr.get("merged"))
assert pr["mergeable_state"]=="clean" and not pr["merged"] and pr["changed_files"]==2
st,files=call("GET",f"/repos/{R}/pulls/438/files"); print("files",[(f["filename"],f["status"],f["additions"],f["deletions"]) for f in files])
assert len(files)==2 and all(f["status"]=="modified" for f in files)
st,m=call("PUT",f"/repos/{R}/pulls/438/merge",{"sha":HEAD,"merge_method":"merge","commit_title":"Merge PR #438: Title subtitle SVG stars instead of tofu boxes"})
print("merge",st,json.dumps(m)[:300]); assert st==200 and m.get("merged")
time.sleep(5)
st,main=call("GET",f"/repos/{R}/commits/main"); print("main",main["sha"],main["commit"]["message"][:90])
for p,(b,sz) in FILES.items():
 st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main")
 print("on-main",p,st,f.get("sha"),f.get("size"),"MATCH" if f.get("sha")==b and f.get("size")==sz else "MISMATCH")
print(json.dumps({"merge_sha":m["sha"],"main_sha":main["sha"]}))
