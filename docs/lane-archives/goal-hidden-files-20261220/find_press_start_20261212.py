#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error, urllib.parse, base64
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0015")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=30) as r: return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
q=urllib.parse.quote(f"PRESS START repo:{R}")
st,d=get(f"/search/code?q={q}")
print("search",st, d.get("total_count") if st==200 else d)
if st==200:
    for it in d["items"][:10]: print(it["path"])
