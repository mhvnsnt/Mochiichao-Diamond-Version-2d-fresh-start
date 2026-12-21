#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error, base64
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
for p in ["src/components/game/TitleStartScreen.tsx","src/components/IntroSequence.tsx","src/components/game/TitleScene.tsx"]:
    st,d=get(f"/repos/{R}/contents/{p}")
    print("==",p,st, d.get("sha") if st==200 else d, d.get("size") if st==200 else "")
    if st==200:
        txt=base64.b64decode(d["content"]).decode(errors="replace")
        out="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/"+p.split("/")[-1]+".20261212.txt"
        open(out,"w").write(txt)
        for i,line in enumerate(txt.splitlines(),1):
            if any(k in line.upper() for k in ["PRESS","START","BOTTOM","100VH","100DVH","HEIGHT"]):
                print(i,line[:220])
