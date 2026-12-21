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
        return {"HTTP_ERROR": e.code, "body": e.read().decode(errors="replace")[:300]}
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
print("REPO:", json.dumps({k: get(f"/repos/{repo}").get(k) for k in ("private","fork","default_branch","has_pages")}, indent=1) if False else "")
r = get(f"/repos/{repo}")
print("repo private:", r.get("private"), "fork:", r.get("fork"), "default:", r.get("default_branch"), "has_pages:", r.get("has_pages"))
p = get(f"/repos/{repo}/pages")
print("PAGES:", json.dumps(p, indent=1)[:1200])
g = get(f"/repos/{repo}/git/ref/heads/gh-pages")
print("GH-PAGES REF:", json.dumps(g, indent=1)[:600])
if isinstance(g, dict) and "object" in g:
    t = get(f"/repos/{repo}/git/trees/{g['object']['sha']}?recursive=1")
    paths = [e["path"] for e in t.get("tree", []) if e["type"]=="blob"]
    print("GH-PAGES tree blobs:", len(paths))
    print("index.html present:", "index.html" in paths)
    print("top-level:", sorted(set(x.split('/')[0] for x in paths))[:20])
    js = [x for x in paths if x.startswith("assets/") and x.endswith(".js")]
    print("assets js:", js[:5])
