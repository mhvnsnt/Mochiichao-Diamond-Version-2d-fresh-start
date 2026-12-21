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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))

repo = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
branch = get(repo + "/branches/main")
main = branch["commit"]["sha"]
tree = get(repo + f"/git/trees/{main}?recursive=1")
paths = [t["path"] for t in tree.get("tree", [])]
sprites = [p for p in paths if p.startswith("src/assets/sprites-2d/")]
opens = get(repo + "/pulls?state=open&per_page=100")
closed = get(repo + "/pulls?state=closed&sort=updated&direction=desc&per_page=10")
out = {
    "main": main,
    "tree_entries": len(paths),
    "sprites_2d_paths": len(sprites),
    "open": [{"n": p["number"], "title": p["title"], "head": p["head"]["sha"], "merged": p.get("merged_at")} for p in opens],
    "closed_recent": [{"n": p["number"], "title": p["title"], "merged_at": p.get("merged_at"), "updated_at": p["updated_at"]} for p in closed],
}
print(json.dumps(out, indent=1))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-20261030-0746-check.json", "w") as f:
    json.dump(out, f, indent=1)
