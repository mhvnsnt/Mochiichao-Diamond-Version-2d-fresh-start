#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
from urllib.parse import quote
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": e.code}
for repo, ref in [("mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start","main"),
                  ("mhvnsnt/Mochiichao-Crystal-Version-2d","main"),
                  ("mhvnsnt/Mochiichao-Crystal-Version-2d","feat/m1-playable-start"),
                  ("mhvnsnt/Mochiichao-Crystal-Version-2d","feat/m1-dojo1-playthrough"),
                  ("mhvnsnt/Mochiichao-Crystal-Version-2d","feat/m1-cover")]:
    out = {}
    for p in ["src/lib/lockedV32Menu.ts","src/lib/menuSkins.ts","docs/ui-art/day-night-menu-spec.md","src/lib/dayNight.ts"]:
        d = get(f"/repos/{repo}/contents/{quote(p, safe='/')}?ref={quote(ref)}")
        out[p] = (d.get("size"), d.get("sha")) if isinstance(d, dict) and d.get("sha") else d.get("error", str(d)[:80])
    print(repo.split("/")[-1], ref, "->", json.dumps(out))
