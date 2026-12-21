import base64,json,sys,urllib.request,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def get(p):
 req=urllib.request.Request(f"https://api.github.com/repos/{R}/contents/{p}?ref=main",method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-20261212-1015")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r: f=json.loads(r.read().decode())
 return base64.b64decode(f["content"]).decode(errors="replace")
for p in ["src/world/WorldEngine.tsx","src/components/views/BattleView.tsx","src/components/game/GbaBattleScene.tsx","src/components/game/TitleScene.tsx","src/index.css"]:
 txt=get(p); print("\n==",p)
 for i,line in enumerate(txt.splitlines(),1):
  if re.search(r'text-\[(9|10)px\]|safe-area|100dvh|h-screen',line): print(i,line.strip()[:220])
