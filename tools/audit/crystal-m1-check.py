#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Crystal-Version-2d"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path, data=data, method=method)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=90) as r:
            b=r.read().decode(); return r.status, json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:800]}",flush=True); raise
_, repo = call("GET", f"/repos/{OWNER}/{REPO}")
print(f"REPO private={repo['private']} fork={repo['fork']} default={repo['default_branch']} size_kb={repo['size']}")
_, branches = call("GET", f"/repos/{OWNER}/{REPO}/branches?per_page=100")
print(f"BRANCHES_PAGE1 {len(branches)}")
for b in branches:
    print(f"  BR {b['name']} sha={b['commit']['sha'][:12]}")
_, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
sha = main["commit"]["sha"]; print("MAIN_SHA", sha)
_, tree = call("GET", f"/repos/{OWNER}/{REPO}/git/trees/{sha}?recursive=1")
paths = [(e["path"], e["size"]) for e in tree.get("tree",[]) if e["type"]=="blob"]
print(f"MAIN_TREE_FILES {len(paths)} truncated={tree.get('truncated')}")
for needle in ["garden", "Garden", "mochiichao-systems", "sa-tools", "kaggle", "chao"]:
    hits = [(p,s) for p,s in paths if needle in p]
    print(f"HIT {needle} {len(hits)}")
    for p,s in hits[:30]:
        print(f"    {p} {s}")
_, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print(f"OPEN_PRS {len(prs)}")
for p in prs:
    print(f"  #{p['number']} {p['title'][:140]} head={p['head']['ref']}")
