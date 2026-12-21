import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"HTTP_ERROR": e.code}
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
root = get(f"/repos/{repo}/contents/?ref=main")
print("ROOT:", [e["name"] for e in root if isinstance(root, list)])
for d in ("public", "boot-sounds"):
    c = get(f"/repos/{repo}/contents/{d}?ref=main")
    if isinstance(c, list):
        print(d.upper(), ":", [(e["name"], e["type"], e.get("size")) for e in c][:20])
    else:
        print(d.upper(), ":", c)
pkg = get(f"/repos/{repo}/contents/package.json?ref=main")
import base64
print("PKG SCRIPTS:", json.loads(base64.b64decode(pkg["content"]).decode()) .get("scripts"))
