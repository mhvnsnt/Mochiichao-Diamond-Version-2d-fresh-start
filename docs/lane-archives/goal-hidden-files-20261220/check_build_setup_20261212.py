#!/usr/bin/env python3
import base64, json, sys, urllib.request, urllib.error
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
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:200]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
for p in ["package.json","vite.config.ts","vite.config.js",".github/workflows/ci-playwright.yml",".github/workflows/ci-budgets.yml"]:
    st,d=get(f"/repos/{R}/contents/{p}")
    if st==200:
        txt=base64.b64decode(d["content"]).decode(errors="replace")
        print(f"===== {p} size={d['size']} sha={d['sha'][:12]}")
        print(txt[:3000])
    else:
        print(f"===== {p} HTTP {st} {d}")
st,d=get(f"/repos/{R}/contents/public")
print("public listing:", st, [i["name"] for i in d] if st==200 else d)
st,d=get(f"/repos/{R}/git/trees/277164566d8266129ead9bf7825da28df746d805")
print("root tree:", st, [(i["path"],i["type"]) for i in d.get("tree",[])] if st==200 else d)
