import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
pr=get(f"/repos/{R}/pulls/386")
files=[]
page=1
while True:
    batch=get(f"/repos/{R}/pulls/386/files?per_page=100&page={page}")
    if not batch: break
    files+=batch
    if len(batch)<100: break
    page+=1
print("PR386:", pr.get("title"))
print("files:", len(files), "additions:", pr.get("additions"), "deletions:", pr.get("deletions"))
for f in files: print("  ", f["filename"])
sa=[f["filename"] for f in files if any(k in f["filename"] for k in ("sprite","sprites","bake","rigged","title","game-ready"))]
print("SPRITE-ART-RELATED:", len(sa), sa)
json.dump({"pr":pr,"files":[f["filename"] for f in files]}, open("sprite-art-pr386-files.json","w"), indent=1, default=str)
