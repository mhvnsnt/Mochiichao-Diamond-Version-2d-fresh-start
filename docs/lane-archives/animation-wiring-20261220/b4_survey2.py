import sys, json, urllib.request, urllib.parse
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def meta(repo, path):
    url = f"https://api.github.com/repos/{repo}/contents/" + urllib.parse.quote(path)
    req = urllib.request.Request(url); req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r: return json.loads(r.read().decode())
for path in ["assets/free-pull-1/ambientcg","assets/free-pull-1/kenney","assets/free-pull-1/cmu-mocap","assets/free-pull-1/tk-fighting-game"]:
    try:
        m=meta("mhvnsnt/western-heart",path); print(f"-- {path}")
        for e in m if isinstance(m,list) else [m]: print(f"   {e.get('type')} {e.get('name')} size={e.get('size')}")
    except Exception as e: print(f"-- {path} FAILED {e}")
