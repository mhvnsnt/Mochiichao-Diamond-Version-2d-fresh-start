#!/usr/bin/env python3
import json, sys, urllib.request, base64, re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path, raw=False):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github.raw+json" if raw else "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-Autonomous-0835")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
        b=r.read(); return b.decode(errors="replace") if raw else json.loads(b.decode())
tree=call(f"/repos/{R}/git/trees/main?recursive=1")
src=[t["path"] for t in tree["tree"] if t["path"].startswith("src/") and t["type"]=="blob"]
print("src files",len(src))
for p in src:
    if p.endswith((".css",)) or "Pause" in p or "pause" in p or "Hud" in p or "HUD" in p: print(p)
css=call(f"/repos/{R}/contents/src/index.css?ref=main",raw=True)
open("/tmp/index-main.css","w").write(css)
print("css bytes",len(css))
for i,line in enumerate(css.splitlines(),1):
    if re.search(r'384|width|max-width|font-size|@media|dvh|touch',line): print(i,line.strip()[:160])
