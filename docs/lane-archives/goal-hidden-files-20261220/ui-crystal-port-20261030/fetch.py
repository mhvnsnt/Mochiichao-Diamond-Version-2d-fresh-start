#!/usr/bin/env python3
import json, sys, base64, urllib.request, urllib.error, os
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OUT = os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ui-crystal-port-20261030")
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")[:300]}
FRESH = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
CRY = "/repos/mhvnsnt/Mochiichao-Crystal-Version-2d"
from urllib.parse import quote
def fetch(repo, path, ref):
    return get(f"{repo}/contents/{quote(path, safe='/')}?ref={quote(ref)}")
def save(name, data):
    if isinstance(data, dict) and data.get("content"):
        raw = base64.b64decode(data["content"])
        with open(os.path.join(OUT, name), "wb") as f: f.write(raw)
        return {"size": data.get("size"), "sha": data.get("sha"), "saved": name, "bytes": len(raw)}
    return {"error": data.get("error"), "body": (data.get("body") or data.get("message") or str(data))[:200]}
refs = {"fresh-main": (FRESH, "main"), "crystal-main": (CRY, "main"),
        "crystal-playable": (CRY, "feat/m1-playable-start"),
        "crystal-dojo": (CRY, "feat/m1-dojo1-playthrough"),
        "crystal-cover": (CRY, "feat/m1-cover")}
paths = ["src/lib/fonts.ts", "src/lib/titleScreenPresets.json", "src/lib/startScreenPreset.ts",
         "src/components/game/StartScreenCreator.tsx", "docs/ui-art/day-night-menu-variants.json"]
results = {}
for rname, (repo, ref) in refs.items():
    results[rname] = {}
    for p in paths:
        safe = rname + "__" + p.replace("/", "_")
        results[rname][p] = save(safe, fetch(repo, p, ref))
    # directory listings
    for d in ["docs/ui-art/menu-skins", "src/lib/creator"]:
        lst = fetch(repo, d, ref)
        if isinstance(lst, list):
            results[rname][d + "/"] = [{"name": x["name"], "size": x["size"], "sha": x["sha"]} for x in lst]
        else:
            results[rname][d + "/"] = {"error": lst.get("error"), "body": str(lst)[:200]}
    # branch heads
    b = get(f"{repo}/branches/{quote(ref, safe='')}")
    results[rname]["_head"] = b.get("commit", {}).get("sha") if isinstance(b, dict) else str(b)[:100]
print(json.dumps(results, indent=2))
with open(os.path.join(OUT, "fetch-results.json"), "w") as f: json.dump(results, f, indent=2)
