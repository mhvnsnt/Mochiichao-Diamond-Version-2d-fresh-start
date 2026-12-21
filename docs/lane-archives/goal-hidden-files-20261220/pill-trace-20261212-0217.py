import base64,json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def get(path):
 req=urllib.request.Request(f"https://api.github.com/repos/{R}/contents/{path}?ref=main",method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0217")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   d=json.loads(r.read().decode()); return base64.b64decode(d["content"]).decode(errors="replace")
 except urllib.error.HTTPError as e: return f"ERR {e.code}"
for p in ["src/index.css","src/assets/ui/mochiichao-ui.css"]:
 txt=get(p); print("===",p,len(txt))
 for i,line in enumerate(txt.splitlines(),1):
  if re.search(r"game-button",line):
   print(i,line.strip()[:200])
