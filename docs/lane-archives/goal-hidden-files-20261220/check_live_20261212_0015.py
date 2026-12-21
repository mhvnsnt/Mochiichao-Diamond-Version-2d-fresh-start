#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error, base64
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0015")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
st,d=get(f"/repos/{R}/commits/main"); print("main",st,d["sha"][:8] if st==200 else d, d["commit"]["message"][:100] if st==200 else "")
st,d=get(f"/repos/{R}/pulls?per_page=100&state=open"); print("openPRs",st,len(d) if st==200 else d, [p["number"] for p in d] if st==200 else "")
st,d=get(f"/repos/{R}/pages"); print("pages",st, d.get("status") if st==200 else d, d.get("html_url") if st==200 else "")
st,d=get(f"/repos/{R}/contents/index.html")
if st==200:
    txt=base64.b64decode(d["content"]).decode()
    print("index.html sha",d["sha"],"size",d["size"]); print(txt[:2000])
else: print("index.html",st,d)
# live site
try:
    with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=30) as r:
        body=r.read().decode(errors="replace"); print("live",r.status,len(body)); print(body[:800])
except Exception as e: print("live ERR",e)
