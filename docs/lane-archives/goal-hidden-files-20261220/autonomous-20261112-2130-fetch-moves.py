import json, sys, urllib.request, urllib.error, base64
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:500]}
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/"
# find move-related files under src/lib via tree (truncated tree is fine: filter names)
s, tree = req("GET", f"/repos/{REPO}/git/trees/main?recursive=1")
paths = [t["path"] for t in tree.get("tree", [])] if isinstance(tree, dict) else []
print("tree:", s, len(paths), "paths")
for p in paths:
    if "move" in p.lower() and p.endswith((".ts", ".tsx", ".json")) and "generated" not in p:
        print("  move-file:", p)
for name in ["src/lib/moves.ts"]:
    s, f = req("GET", f"/repos/{REPO}/contents/{name}?ref=main")
    if isinstance(f, dict) and f.get("content"):
        text = base64.b64decode(f["content"]).decode()
        out = OUT + "battle-main-moves.ts"
        open(out, "w").write(text)
        print(name, s, len(text), "bytes ->", out)
    else:
        print(name, "FAIL", s, str(f)[:200])
