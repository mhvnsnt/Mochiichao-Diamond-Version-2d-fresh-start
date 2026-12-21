#!/usr/bin/env python3
import json, sys, urllib.request, re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-Autonomous-20261212-0835")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
        return json.loads(r.read().decode())
main=call(f"/repos/{R}/commits/main")
pulls=call(f"/repos/{R}/pulls?state=open&per_page=100")
repo=call(f"/repos/{R}")
req=urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",headers={"User-Agent":"Muse-check"})
with urllib.request.urlopen(req,timeout=30) as r:
    html=r.read().decode(errors="replace"); status=r.status
print(json.dumps({"main":main["sha"],"msg":main["commit"]["message"][:120],"private":repo["private"],
 "open":[p["number"] for p in pulls],"pages_status":status,
 "js":re.findall(r'assets/[\w.-]+\.js',html),"title":re.search(r'<title>(.*?)</title>',html).group(1) if '<title>' in html else None},indent=1))
