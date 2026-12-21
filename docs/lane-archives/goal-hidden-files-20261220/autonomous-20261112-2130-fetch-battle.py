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
for name in ["src/lib/battle-math.ts", "src/lib/battle-math.test.ts"]:
    s, f = req("GET", f"/repos/{REPO}/contents/{name}?ref=main")
    if isinstance(f, dict) and f.get("content"):
        text = base64.b64decode(f["content"]).decode()
        out = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/battle-math-main-" + name.split("/")[-1]
        open(out, "w").write(text)
        print(name, s, len(text), "bytes ->", out)
    else:
        print(name, "FAIL", s, f)
s, gen = req("GET", f"/repos/{REPO}/contents/src/lib/generated?ref=main")
if isinstance(gen, list):
    for f in gen:
        print("  gen:", f["name"], f.get("size"))
else:
    print("GEN LIST FAIL:", s, gen)
