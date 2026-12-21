import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
OUT="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/day-night-verify-20261029"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path, method="GET")
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=120) as r:
        b=r.read().decode(); return r.status, json.loads(b) if b else {}
from urllib.parse import quote
def enc(p): return "/".join(quote(x) for x in p.split("/"))
st,main=call(f"/repos/{OWNER}/{REPO}/branches/main")
sha=main["commit"]["sha"]; print("main sha:",sha)
open(OUT+"/main.json","w").write(json.dumps(main,indent=1))
# recursive tree
st,tree=call(f"/repos/{OWNER}/{REPO}/git/trees/{sha}?recursive=1")
print("tree truncated:",tree.get("truncated"),"entries:",len(tree.get("tree",[])))
open(OUT+"/tree.json","w").write(json.dumps(tree,indent=1))
paths=[t["path"] for t in tree.get("tree",[]) if t["type"]=="blob"]
import re
for pat in ["day","night","DayNight","time-of-day","timeOfDay"]:
    hits=[p for p in paths if pat.lower() in p.lower()]
    print(f"PATHMATCH {pat}: {len(hits)}")
    for h in hits: print("  ",h)
# fetch spec + variants + ui-art dir listing
for rel in ["docs/ui-art/day-night-menu-spec.md","docs/ui-art/day-night-menu-variants.json","docs/ui-art"]:
    try: st,data=call(f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}?ref=main")
    except urllib.error.HTTPError as e: print(rel,"HTTP",e.code); continue
    if isinstance(data,list):
        print(rel,"DIR",len(data),[d["name"] for d in data]); open(OUT+"/ui-art-dir.json","w").write(json.dumps(data,indent=1)); continue
    raw=base64.b64decode(data["content"]); fn=OUT+"/"+rel.split("/")[-1]
    open(fn,"wb").write(raw); print(rel,"->",len(raw),"bytes sha",data.get("sha"))
