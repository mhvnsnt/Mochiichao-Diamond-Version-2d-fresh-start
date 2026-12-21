#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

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
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}

R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(R + "/commits?sha=main&per_page=5")
gh = get(R + "/branches/gh-pages")
opens = get(R + "/pulls?state=open&per_page=100")
closed = get(R + "/pulls?state=closed&sort=updated&direction=desc&per_page=10")
out = {"main_commits": [], "gh_pages": {}, "open_count": None, "open_prs": [], "recent_closed": []}
import base64, re
idx = get(R + "/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and idx.get("content"):
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    out["gh_pages_index"] = {"scripts": re.findall(r'src="([^"]+)"', txt), "css": re.findall(r'href="([^"]+\.css)"', txt), "absolute_assets": len(re.findall(r'["\']\/assets\/', txt))}
boots = get(R + "/contents/boot-sounds?ref=gh-pages")
if isinstance(boots, list):
    out["boot_sounds"] = [b["name"] for b in boots]
if isinstance(main, list):
    for c in main:
        out["main_commits"].append({"sha": c["sha"], "msg": c["commit"]["message"].split("\n")[0], "date": c["commit"]["committer"]["date"]})
if isinstance(gh, dict):
    out["gh_pages"] = {"sha": gh.get("commit", {}).get("sha"), "msg": gh.get("commit", {}).get("commit", {}).get("message", "").split("\n")[0] if gh.get("commit") else None, "protected": gh.get("protected")}
if isinstance(opens, list):
    out["open_count"] = len(opens)
    out["open_prs"] = [{"n": p["number"], "title": p["title"], "head": p["head"]["sha"][:8], "updated": p["updated_at"]} for p in opens]
if isinstance(closed, list):
    for p in closed:
        out["recent_closed"].append({"n": p["number"], "title": p["title"], "merged": p.get("merged_at"), "state": p["state"]})
print(json.dumps(out, indent=2))
