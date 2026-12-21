import base64,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0055")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read().decode())
for p in ["src/components/game/TitleStartScreen.tsx"]:
 f=get(f"/repos/{R}/contents/{p}?ref=main"); txt=base64.b64decode(f["content"]).decode()
 open("/tmp/TitleStartScreen.tsx","w").write(txt); print(p,f["sha"],f["size"],len(txt.splitlines()))
 for i,l in enumerate(txt.splitlines(),1):
  if any(s in l for s in ["DIAMOND","RESET","✦","✕","PRESS"]): print(i,l.strip()[:200])
# list src tree to find IntroSequence
t=get(f"/repos/{R}/git/trees/main?recursive=1")
paths=[x["path"] for x in t["tree"] if "Intro" in x["path"] or "Title" in x["path"]]
print("title_paths",paths)
for p in ["src/components/IntroSequence.tsx","src/lib/fonts.ts"]:
 try:
  f=get(f"/repos/{R}/contents/{p}?ref=main"); txt=base64.b64decode(f["content"]).decode(); print(p,f["sha"],f["size"])
  for i,l in enumerate(txt.splitlines(),1):
   if any(s in l for s in ["DIAMOND VERSION","✦","PINNED"]): print(i,l.strip()[:220])
 except Exception as e: print(p,"ERR",e)
