import base64,json,sys,urllib.request
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(p):
 req=urllib.request.Request(f"https://api.github.com/repos/{R}/contents/{p}?ref=main")
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-2240")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: f=json.loads(r.read())
 return base64.b64decode(f["content"]).decode()
for p in ["src/App.tsx","src/components/views/GardenView.tsx","src/components/views/RingCaptureView.tsx","src/components/views/CheatConsoleView.tsx","src/components/views/CreatureModeView.tsx","src/components/SaveMenu.tsx"]:
 txt=get(p); open("/tmp/"+p.split("/")[-1],"w").write(txt)
 print("\n==",p,len(txt))
 for i,l in enumerate(txt.splitlines(),1):
  if any(k in l for k in ["Escape","returnToPause","backToPause","onClose","onBack","setView","'LOAD'","LOAD","PAUSE","pause"]):
   print(i,l.strip()[:200])
