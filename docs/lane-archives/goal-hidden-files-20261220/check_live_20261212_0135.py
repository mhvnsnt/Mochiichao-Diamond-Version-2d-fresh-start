import json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
 req=urllib.request.Request("https://api.github.com"+path)
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-20261212-0135")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return r.status,json.loads(r.read())
st,m=call(f"/repos/{R}/commits/main"); print("main",m["sha"][:8],m["commit"]["message"].splitlines()[0])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open PRs",len(prs),[p["number"] for p in prs])
st,repo=call(f"/repos/{R}"); print("private",repo["private"])
for url in ["https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/","https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/boot-sounds/"]:
 try:
  with urllib.request.urlopen(url,timeout=30) as r:
   body=r.read().decode(errors="replace"); print(url,r.status,re.findall(r"assets/index-[\w-]+\.js",body)[:1])
 except urllib.error.HTTPError as e: print(url,e.code)
