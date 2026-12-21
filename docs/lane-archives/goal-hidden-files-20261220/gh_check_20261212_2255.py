import json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def call(path):
 req=urllib.request.Request("https://api.github.com"+path)
 req.add_header("Accept","application/vnd.github+json");req.add_header("User-Agent","Muse-autonomous-2255")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read())
m=call(f"/repos/{R}/commits/main"); print("main",m["sha"][:8],m["commit"]["message"].splitlines()[0])
prs=call(f"/repos/{R}/pulls?state=open&per_page=50"); print("open",len(prs),[(p["number"],p["title"][:50]) for p in prs])
import urllib.request as u
html=u.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=30).read().decode(errors="replace")
import re; print("pages js",re.findall(r'assets/index-[^"]+\.js',html))
