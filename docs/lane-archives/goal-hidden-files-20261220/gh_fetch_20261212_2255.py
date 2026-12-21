import base64,json,sys,urllib.request,os
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def fetch(p):
 req=urllib.request.Request(f"https://api.github.com/repos/{R}/contents/{p}?ref=main"); req.add_header("Accept","application/vnd.github+json"); req.add_header("User-Agent","Muse-2255")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: f=json.loads(r.read())
 return base64.b64decode(f["content"]).decode()
for p in ["src/components/game/MenuList.tsx","src/App.tsx"]:
 txt=fetch(p); open("/tmp/"+os.path.basename(p),"w").write(txt); print(p,len(txt))
 # grep pause
 for i,l in enumerate(txt.splitlines(),1):
  if "ause" in l or "MenuList" in l: print(i,l[:180])
