#!/usr/bin/env python3
import sys, urllib.request, re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def raw(path):
    req=urllib.request.Request(f"https://api.github.com/repos/{R}/contents/{path}?ref=main")
    req.add_header("Accept","application/vnd.github.raw+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-Autonomous-0835")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r: return r.read().decode(errors="replace")
for path in ["src/components/game/GameShell.tsx","src/components/game/MenuList.tsx"]:
    t=raw(path); open("/tmp/"+path.rsplit("/",1)[-1],"w").write(t)
    print(path,len(t))
    for i,line in enumerate(t.splitlines(),1):
        if re.search(r'w-\[|max-w|text-\[|text-xs|384|pause|Pause',line): print(i,line.strip()[:200])
