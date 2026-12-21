import base64,json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
 req=urllib.request.Request("https://api.github.com"+path)
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261213-0015")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return r.status,json.loads(r.read().decode())
st,m=call(f"/repos/{R}/commits/main"); print("main",m["sha"][:8],m["commit"]["message"].splitlines()[0])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open PRs",len(prs),[p["number"] for p in prs])
for p in ["src/components/views/PcView.tsx"]:
 st,f=call(f"/repos/{R}/contents/{p}?ref=main"); txt=base64.b64decode(f["content"]).decode()
 open("/tmp/PcView.tsx","w").write(txt); print(p,len(txt),f["sha"][:8])
