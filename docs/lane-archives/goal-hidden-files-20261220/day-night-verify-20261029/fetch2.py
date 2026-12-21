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
def fetch(rel):
    try: st,data=call(f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}?ref=main")
    except urllib.error.HTTPError as e: print(rel,"HTTP",e.code); return
    raw=base64.b64decode(data["content"]); fn=OUT+"/"+rel.split("/")[-1]
    open(fn,"wb").write(raw); print(rel,"->",len(raw),"bytes sha",data.get("sha"))
for rel in ["src/lib/dayNightMenuVariants.ts","src/lib/tilesets/timeOfDay.ts","docs/ui-art/day-night-activation-overlay-spec-20261027.md"]:
    fetch(rel)
# code search
try:
    st,data=call(f"/search/code?q=dayNightMenuVariants+repo:{OWNER}/{REPO}")
    print("code search total:",data.get("total_count"))
    for it in data.get("items",[])[:50]: print("  HIT",it["path"])
except urllib.error.HTTPError as e: print("code search HTTP",e.code, e.read().decode()[:500])
except Exception as e: print("code search err",e)
