#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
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
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r: return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
st,d=get(f"/repos/{R}/git/trees/main?recursive=1")
print(st, "truncated", d.get("truncated") if st==200 else d, "count", len(d.get("tree",[])) if st==200 else "")
if st==200:
    paths=[t["path"] for t in d["tree"] if t["path"].startswith("src/")]
    for p in paths: print(p)
    open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/main_tree_20261212.json","w").write(json.dumps(d))
