import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(p):
    req=urllib.request.Request("https://api.github.com"+p, method="GET")
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NR()).open(req,timeout=180) as r: return json.loads(r.read().decode())
for n in [299,300,301,302]:
    files=call(f"/repos/{OWNER}/{REPO}/pulls/{n}/files?per_page=100")
    names=[f["filename"] for f in files]
    print(f"#{n} files={len(names)} representation-canon={'docs/representation-canon.md' in names}")
    for nm in names[:20]: print("   ",nm)
