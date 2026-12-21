import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
OUT="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/y2k-skins-wire-20261029"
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
print("main sha:",main["commit"]["sha"])
open(OUT+"/main.json","w").write(json.dumps(main,indent=1))
for rel in ["docs/ui-art/menu-skins","docs/ui-art/menu-skins/pc.y2k-skins.json","docs/ui-art/menu-skins/party.y2k-skins.json","docs/ui-art/menu-skins/save-slots.y2k-skins.json","docs/ui-art/menu-skins/battle.y2k-skins.json","docs/ui-art/menu-skins/dialogue.y2k-skins.json","docs/ui-art/menu-skins/menu-skins.css"]:
    try: st,data=call(f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}?ref=main")
    except urllib.error.HTTPError as e: print(rel,"HTTP",e.code); continue
    if isinstance(data,list):
        print(rel,"DIR",[d["name"] for d in data]); open(OUT+"/dir.json","w").write(json.dumps(data,indent=1)); continue
    if "content" not in data: print(rel,"no content",data.get("message")); continue
    raw=base64.b64decode(data["content"]); fn=OUT+"/"+rel.split("/")[-1]
    open(fn,"wb").write(raw); print(rel,"->",len(raw),"bytes sha",data.get("sha"))
