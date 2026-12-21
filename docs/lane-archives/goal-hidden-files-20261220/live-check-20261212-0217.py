import json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0217")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   return r.status,json.loads(r.read().decode())
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:400]
st,main=call(f"/repos/{R}/commits/main"); print("main_status",st)
if st==200: print("main",main["sha"][:8],main["commit"]["message"].splitlines()[0][:120])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("prs_status",st)
if st==200: print("open_prs",len(prs),[p["number"] for p in prs])
try:
 with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=60) as r:
  html=r.read().decode(errors="replace"); print("pages",r.status,re.findall(r"index-[A-Za-z0-9_-]+\.js",html))
except Exception as e: print("pages_error",type(e).__name__,str(e)[:200])
