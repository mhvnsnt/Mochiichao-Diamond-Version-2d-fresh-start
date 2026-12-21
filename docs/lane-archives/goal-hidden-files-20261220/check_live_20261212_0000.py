#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
for label,path in [
 ("repo",f"/repos/{R}"),("main",f"/repos/{R}/commits/main"),
 ("prs",f"/repos/{R}/pulls?per_page=100"),("gh-pages",f"/repos/{R}/branches/gh-pages"),
 ("pages",f"/repos/{R}/pages"),("workflows",f"/repos/{R}/actions/workflows"),
 ("titleCardEffects",f"/repos/{R}/contents/src/lib/titleCardEffects.ts"),
 ("title-layer-map",f"/repos/{R}/contents/docs/title-backgrounds-layer-map.md"),
]:
    st,data=get(path)
    if label=="repo" and st==200:
        print(json.dumps({label:st,"private":data["private"],"default_branch":data["default_branch"],"pushed_at":data["pushed_at"],"size_kb":data["size"]}))
    elif label=="main" and st==200:
        print(json.dumps({label:st,"sha":data["sha"],"date":data["commit"]["committer"]["date"],"msg":data["commit"]["message"][:140]}))
    elif label=="prs" and st==200:
        print(json.dumps({label:st,"open":len(data),"items":[{"n":p["number"],"title":p["title"][:90],"updated":p["updated_at"],"draft":p["draft"]} for p in data]}))
    elif label=="workflows" and st==200:
        print(json.dumps({label:st,"total":data["total_count"],"items":[{"name":w["name"],"path":w["path"],"state":w["state"]} for w in data["workflows"]]}))
    elif st==200 and isinstance(data,dict):
        print(json.dumps({label:st,"sha":data.get("sha") or (data.get("commit") or {}).get("sha"),"size":data.get("size"),"status":data.get("status"),"source":data.get("source"),"html_url":data.get("html_url")}))
    else:
        print(json.dumps({label:st,"detail":str(data)[:200]}))
