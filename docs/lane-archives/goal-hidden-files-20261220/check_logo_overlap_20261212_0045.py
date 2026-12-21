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
st,main=call(f"/repos/{R}/commits/main"); print("main",st,main.get("sha"),main.get("commit",{}).get("message","")[:80])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=50"); print("open PRs",st,len(prs) if isinstance(prs,list) else prs,[p["number"] for p in prs] if isinstance(prs,list) else "")
# Pages
try:
 with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=30) as r:
  html=r.read().decode(errors="replace"); print("pages",r.status,re.findall(r'assets/index-[^"]+\.js',html),re.search(r"<title>([^<]*)</title>",html).group(1))
except Exception as e: print("pages ERR",e)
st,f=call(f"/repos/{R}/contents/src/components/game/TitleStartScreen.tsx?ref=main")
txt=base64.b64decode(f["content"]).decode(); print("TitleStartScreen",st,f["sha"],f["size"],"lines",txt.count(chr(10)))
open("/tmp/TitleStartScreen.tsx","w").write(txt)
for i,l in enumerate(txt.splitlines(),1):
 if re.search(r"Heavensent|logo|PRESS|yeti|studio|overlay|z-|absolute|bottom|preset",l,re.I):
  print(i,l.rstrip()[:200])
