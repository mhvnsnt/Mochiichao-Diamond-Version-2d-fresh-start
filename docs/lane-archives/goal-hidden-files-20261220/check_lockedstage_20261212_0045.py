#!/usr/bin/env python3
import base64,json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0045")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:400]
for p in ["src/components/game/LockedStage.tsx","src/assets/ui/m-heavensent-studios-logo.png"]:
 st,f=call(f"/repos/{R}/contents/{p}?ref=main"); print(p,st,f.get("sha"),f.get("size"))
 if p.endswith(".tsx") and st==200:
  txt=base64.b64decode(f["content"]).decode(); print(txt[:3000])
# search code for heavensent usage
st,res=call(f"/search/code?q=heavensentLogo+repo:{R}")
print("search",st,[i["path"] for i in res.get("items",[])] if isinstance(res,dict) else res)
