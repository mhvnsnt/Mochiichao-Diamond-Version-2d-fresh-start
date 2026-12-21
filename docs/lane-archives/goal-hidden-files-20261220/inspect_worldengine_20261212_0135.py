import base64,json,sys,urllib.request
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
 req=urllib.request.Request("https://api.github.com"+path)
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-20261212-0135")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read())
tree=call(f"/repos/{R}/git/trees/main?recursive=1")
paths=[t["path"] for t in tree["tree"] if "WorldEngine" in t["path"]]
print(paths)
for p in paths:
 f=call(f"/repos/{R}/contents/{p}?ref=main")
 txt=base64.b64decode(f["content"]).decode()
 open("/tmp/WorldEngine.txt","w").write(txt)
 print(p,f["sha"],f["size"],"lines",txt.count("\n"))
 for i,line in enumerate(txt.splitlines(),1):
  if "Talk to" in line or "follower" in line.lower() and ("prompt" in line.lower() or "interact" in line.lower()):
   print(i,line.strip()[:200])
