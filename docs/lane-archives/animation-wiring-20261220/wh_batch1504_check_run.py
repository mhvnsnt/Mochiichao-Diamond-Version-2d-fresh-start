#!/usr/bin/env python3
"""Batch 1504 upstream re-list: 6 dirs via GitHub Contents API (custom.github-api route).
Read-only. Saves wh_batch1504_fresh_upstream.json and diffs entry-by-entry
against wh_batch1503_fresh_upstream.json."""
import json, sys, urllib.request, urllib.error, urllib.parse, os
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

DIRS = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": e.code, "path": path, "body": e.read().decode("utf-8", errors="replace")[:500]}))
        sys.exit(1)

out = {}
for repo, d in DIRS:
    enc = "/".join(urllib.parse.quote(seg) for seg in d.split("/"))
    data = get(f"/repos/{repo}/contents/{enc}")
    entries = [{"name": e["name"], "type": e["type"], "size": e.get("size"), "sha": e.get("sha")}
               for e in data] if isinstance(data, list) else data
    out[f"{repo}/{d}"] = entries
    print(f"{repo}/{d}: {len(entries)} entries")

here = os.path.dirname(os.path.abspath(__file__))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1504_fresh_upstream.json", "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
prev = json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1503_fresh_upstream.json"))
for k, v in out.items():
    same = (prev.get(k) == v)
    print(f"{k}: {'SAME' if same else 'DIFF'} vs batch 1503")
    if not same:
        print("  prev:", json.dumps(prev.get(k))[:1000])
        print("  new :", json.dumps(v)[:1000])
print("ALL SAME" if all(prev.get(k) == v for k, v in out.items()) else "DIFFERENCES FOUND")
