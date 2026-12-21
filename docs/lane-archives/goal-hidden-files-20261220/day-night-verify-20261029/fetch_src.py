import base64, json, sys, os, urllib.request, urllib.error, time
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
OUT="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/day-night-verify-20261029/src-main"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path, method="GET")
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=120) as r:
        b=r.read().decode(); return json.loads(b) if b else {}
from urllib.parse import quote
def enc(p): return "/".join(quote(x) for x in p.split("/"))
t=json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/day-night-verify-20261029/tree.json"))
src=[x["path"] for x in t["tree"] if x["type"]=="blob" and x["path"].startswith("src/") and (x["path"].endswith(".ts") or x["path"].endswith(".tsx"))]
ok=fail=0
for rel in src:
    dest=os.path.join(OUT, rel[4:])
    if os.path.exists(dest): ok+=1; continue
    try: data=call(f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}?ref=main")
    except Exception as e: print(rel,"FAIL",e); fail+=1; continue
    if "content" not in data: print(rel,"NO CONTENT"); fail+=1; continue
    os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,"wb").write(base64.b64decode(data["content"])); ok+=1
print("ok",ok,"fail",fail,"total",len(src))
