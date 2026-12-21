#!/usr/bin/env python3
"""Batch 1769 upstream re-list: 6 dirs via GitHub Contents API (custom.github-api route).
Read-only. Saves wh_batch1769_fresh_upstream.json and diffs entry-by-entry
against wh_batch1768_fresh_upstream.json.
Batch 1768 change carried forward: mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu
and mocap-sit are GONE from main (404 since 2026-11-10T04:07Z, PR #396 wiped the
tree to docs-only). A 404 for those dirs is recorded as a gone-dict, NOT a fatal
error; a 404 for any other dir still exits 1. If a gone dir comes back, it is
reported as DIFF with its entries so the next batch can decide whether to pull.
If the hidden_files write fails (disk-quota flap), prints the JSON path fallback."""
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
GONE_KNOWN = {
    "mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu",
    "mhvnsnt/cape-jones/3d-assets/animation/mocap-sit",
}

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

out = {}
for repo, d in DIRS:
    key = f"{repo}/{d}"
    enc = "/".join(urllib.parse.quote(seg) for seg in d.split("/"))
    try:
        data = get(f"/repos/{repo}/contents/{enc}")
    except urllib.error.HTTPError as e:
        if e.code == 404 and key in GONE_KNOWN:
            out[key] = {"status": "gone", "http": 404,
                        "verified": "batch 1769 run",
                        "evidence": "Contents API 404; gone since batch 1768 (PR #396 tree wipe)"}
            print(f"{key}: GONE (404, known since batch 1768)")
            continue
        print(json.dumps({"error": e.code, "path": f"/repos/{repo}/contents/{enc}",
                          "body": e.read().decode("utf-8", errors="replace")[:500]}))
        sys.exit(1)
    entries = [{"name": e["name"], "type": e["type"], "size": e.get("size"), "sha": e.get("sha")}
               for e in data] if isinstance(data, list) else data
    out[key] = entries
    print(f"{key}: {len(entries)} entries")

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1769_fresh_upstream.json"
try:
    with open(dest, "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("saved", dest)
except OSError as e:
    print("WRITE FAILED (quota flap?):", e, "— re-run when quota clears; do NOT stash in /tmp, it gets wiped")
    sys.exit(2)
prev = json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1768_fresh_upstream.json"))
for k, v in out.items():
    same = (prev.get(k) == v)
    print(f"{k}: {'SAME' if same else 'DIFF'} vs batch 1768")
    if not same:
        print("  prev:", json.dumps(prev.get(k))[:1000])
        print("  new :", json.dumps(v)[:1000])
print("ALL SAME" if all(prev.get(k) == v for k, v in out.items()) else "DIFFERENCES FOUND")
