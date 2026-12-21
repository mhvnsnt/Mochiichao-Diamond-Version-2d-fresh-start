#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error, base64
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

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
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")}

out = {}
out["repo"] = get(f"/repos/{REPO}")
out["main"] = get(f"/repos/{REPO}/branches/main")
out["gh_pages"] = get(f"/repos/{REPO}/branches/gh-pages")
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["open_prs"] = [{"number": p["number"], "title": p["title"], "head": p["head"]["sha"][:8], "updated_at": p["updated_at"], "draft": p["draft"]} for p in prs] if isinstance(prs, list) else prs
sp = get(f"/repos/{REPO}/contents/src/data/core/species.json?ref=main")
out["species_sha"] = sp.get("sha") if isinstance(sp, dict) else None
if isinstance(sp, dict) and sp.get("content"):
    data = json.loads(base64.b64decode(sp["content"]).decode("utf-8"))
    items = data if isinstance(data, list) else data.get("species", data)
    def find(n):
        for s in items:
            if isinstance(s, dict) and any((lambda v: v is not None and int(v)==n if str(v).strip().isdigit() else False)(s.get(k)) for k in ("id","dex","number")):
                return s
        return None
    out["species_count"] = len(items) if isinstance(items, list) else None
    for n in (147, 148, 149, 150):
        s = find(n)
        out[f"species_{n}"] = ({"name": s.get("name"), "baseStats": s.get("baseStats"), "dexText": s.get("dexText"), "hpStatus": s.get("hpStatus")} if s else None)
print(json.dumps(out, indent=1))
