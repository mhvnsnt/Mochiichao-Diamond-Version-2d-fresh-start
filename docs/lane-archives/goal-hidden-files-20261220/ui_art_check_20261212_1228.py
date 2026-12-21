#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-UIArt-20261212-1228")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
        return r.status,json.loads(r.read().decode())
def http(url):
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"Muse-UIArt-check"})
        with urllib.request.urlopen(req,timeout=30) as r: return r.status,len(r.read())
    except urllib.error.HTTPError as e: return e.code,0
    except Exception as e: return str(e),0
out={}
st,main=call(f"/repos/{R}/commits/main"); out["main_head"]=main["sha"]; out["main_message"]=main["commit"]["message"][:160]; out["main_date"]=main["commit"]["committer"]["date"]
st,pulls=call(f"/repos/{R}/pulls?state=open&per_page=100"); out["open_pulls"]=[p["number"] for p in pulls]; out["open_pulls_count"]=len(pulls)
for n in (428,429,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490):
    try:
        st,pr=call(f"/repos/{R}/pulls/{n}"); out[f"pr{n}"]={"state":pr["state"],"merged":pr["merged"],"merged_at":pr.get("merged_at"),"merge_commit_sha":pr.get("merge_commit_sha"),"title":pr["title"][:100],"changed_files":pr.get("changed_files"),"additions":pr.get("additions"),"deletions":pr.get("deletions")}
    except Exception as e: out[f"pr{n}"]={"error":str(e)}
st,tree=call(f"/repos/{R}/git/trees/main?recursive=1"); out["tree_count"]=len(tree["tree"]); out["tree_truncated"]=tree["truncated"]
paths=[t["path"] for t in tree["tree"]]
out["ui_paths_count"]=sum(1 for p in paths if any(k in p.lower() for k in ("menu","title","font","skin","preset")))
keynames=["lockedV32Menu.ts","fonts.ts","dayNight.ts","dayNightMenuVariants.ts","titleScreenPresets.ts","menuSkins.ts","menuEditorExport.ts","RosterView.tsx"]
out["keyfiles"]={}
for t in tree["tree"]:
    base=t["path"].rsplit("/",1)[-1]
    if base in keynames: out["keyfiles"][base]={"path":t["path"],"sha":t["sha"],"size":t.get("size")}
out["live_pages"]=http("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["live_netlify"]=http("https://mochiichao-fresh-start.netlify.app/")
prev=json.load(open("/home/hatch/ui-art-check-20261212-1018.json"))
out["diff_vs_prev"]={"main_changed":prev["main_head"]!=out["main_head"],"prev_main":prev["main_head"],"open_before_snapshot":prev["open_pulls_count"],"open_now":out["open_pulls_count"],
 "keyfiles_identical_prev7":all(prev["keyfiles"][k]["sha"]==out["keyfiles"].get(k,{}).get("sha") for k in prev["keyfiles"])}
st,recent=call(f"/repos/{R}/pulls?state=all&sort=updated&direction=desc&per_page=12"); out["recent_pulls"]=[{"number":p["number"],"state":p["state"],"merged_at":p.get("merged_at"),"updated_at":p["updated_at"],"title":p["title"][:100]} for p in recent]
print(json.dumps(out,indent=1))
json.dump(out,open("/home/hatch/ui-art-check-20261212-1228.json","w"),indent=1)
