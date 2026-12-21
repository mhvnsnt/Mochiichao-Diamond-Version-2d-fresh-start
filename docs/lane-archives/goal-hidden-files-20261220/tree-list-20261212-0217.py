import json,sys,urllib.request,urllib.error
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
st,tree=call(f"/repos/{R}/git/trees/main?recursive=1"); print(st,"truncated",tree.get("truncated") if st==200 else tree)
if st==200:
 paths=[t["path"] for t in tree["tree"] if t["path"].startswith("src/") and (t["path"].endswith(".tsx") or t["path"].endswith(".ts") or t["path"].endswith(".css"))]
 print(len(paths))
 for p in paths: print(p)
