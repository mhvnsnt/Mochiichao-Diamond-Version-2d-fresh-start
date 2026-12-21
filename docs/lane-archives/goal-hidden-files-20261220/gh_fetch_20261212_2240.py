import base64,json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
 req=urllib.request.Request("https://api.github.com"+path)
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-2240")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read())
main=call(f"/repos/{R}/commits/main"); print("main",main["sha"][:8],main["commit"]["message"].splitlines()[0])
prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open",len(prs),[p["number"] for p in prs])
tree=call(f"/repos/{R}/git/trees/{main['commit']['tree']['sha']}?recursive=1")
paths=[t["path"] for t in tree["tree"] if t["path"].startswith("src/") and (t["path"].endswith(".tsx") or t["path"].endswith(".ts"))]
print("\n".join(paths))
# search key handlers mentioning Escape / pause
for p in paths:
 f=call(f"/repos/{R}/contents/{p}?ref=main")
 try: txt=base64.b64decode(f["content"]).decode()
 except Exception: continue
 if "Escape" in txt or "PAUSED" in txt or "pause" in txt.lower():
  hits=[l.strip()[:160] for l in txt.splitlines() if "Escape" in l or "pause" in l.lower()]
  print("\n==",p); print("\n".join(hits[:25]))
