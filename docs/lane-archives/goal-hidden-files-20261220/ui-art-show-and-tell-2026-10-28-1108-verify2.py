import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
for n in (15, 16):
    p = get(f"/repos/{R}/pulls/{n}")
    print(f"PR {n}: {p.get('title')} | state={p.get('state')} merged={p.get('merged')} merged_at={p.get('merged_at')} head={(p.get('head') or {}).get('sha','')[:8]} files={p.get('changed_files')} +{p.get('additions')}/-{p.get('deletions')}")
    fs = get(f"/repos/{R}/pulls/{n}/files?per_page=100")
    ui = [f["filename"] for f in fs if any(k in f["filename"] for k in ("components","menu","title","font","creator","day","night","IntroSequence","dialogue"))]
    print("   total files listed:", len(fs), "| UI-looking files:", ui if ui else "NONE")
    for f in fs[:12]: print("    ", f["filename"])
# UI PR renumber check
for n, old in ((14,501),(6,336),(5,322)):
    p = get(f"/repos/{R}/pulls/{n}")
    print(f"RENUMBER old #{old} -> new #{n}: {p.get('title','')[:60]} | head={(p.get('head') or {}).get('sha','')[:8]} | state={p.get('state')}")
