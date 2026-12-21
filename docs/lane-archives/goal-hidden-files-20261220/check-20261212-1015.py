import json,sys,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-autonomous-20261212-1015")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
  return r.status,json.loads(r.read().decode())
st,main=call(f"/repos/{R}/commits/main"); print("main",st,main["sha"][:8],main["commit"]["message"].splitlines()[0])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open PRs",len(prs),[(p["number"],p["title"][:50]) for p in prs])
st,repo=call(f"/repos/{R}"); print("private",repo["private"],"default",repo["default_branch"])
# Pages
req=urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",headers={"User-Agent":"Muse-check"})
try:
 with urllib.request.urlopen(req,timeout=30) as r:
  html=r.read().decode(errors="replace"); print("pages",r.status,re.findall(r'assets/index-[^"]+\.js',html),re.search(r'<title>([^<]*)</title>',html).group(1) if re.search(r'<title>([^<]*)</title>',html) else None)
except urllib.error.HTTPError as e: print("pages",e.code)
