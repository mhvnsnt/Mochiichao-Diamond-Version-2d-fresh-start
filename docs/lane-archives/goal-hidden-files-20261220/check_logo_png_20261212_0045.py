#!/usr/bin/env python3
import base64,json,struct,sys,urllib.request,urllib.error,re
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
st,f=call(f"/repos/{R}/contents/src/assets/ui/m-heavensent-studios-logo.png?ref=main")
raw=base64.b64decode(f["content"]); w,h=struct.unpack(">II",raw[16:24]); print("logo png",st,w,h,"aspect",round(w/h,3),"bytes",len(raw))
open("/tmp/heavensent-logo.png","wb").write(raw)
# find IntroSequence path via tree
st,tree=call(f"/repos/{R}/git/trees/main?recursive=1")
paths=[t["path"] for t in tree.get("tree",[]) if "IntroSequence" in t["path"]]
print("intro paths",paths,"truncated",tree.get("truncated"))
for p in paths:
 st,f=call(f"/repos/{R}/contents/{p}?ref=main")
 if st!=200: print(p,st); continue
 txt=base64.b64decode(f["content"]).decode(); print(p,f["size"])
 for i,l in enumerate(txt.splitlines(),1):
  if re.search(r"heavensent|944|PRESS",l,re.I): print(" ",i,l.rstrip()[:220])
