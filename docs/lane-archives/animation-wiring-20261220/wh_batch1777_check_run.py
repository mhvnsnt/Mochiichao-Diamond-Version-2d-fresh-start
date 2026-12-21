#!/usr/bin/env python3
"""Batch 1777 upstream re-list: 6 dirs via GitHub Contents API (custom.github-api route).
Read-only. Saves wh_batch1777_fresh_upstream.json and diffs entry-by-entry
against the batch 1776 record.
Batch 1776 change carried forward: mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu
(15 entries) and mocap-sit (2 entries) are RESTORED upstream (were 404/gone since
batch 1768, PR #396 tree wipe). All 15 restored clips byte-match the local staged
copies (git blob SHA), so no re-pull is needed. A 404 for any dir now exits 1 again
(GONE_KNOWN is empty). Diff source: hidden_files wh_batch1776_fresh_upstream.json
if present, else the /tmp fallback copy left by batch 1776 (quota-blocked run),
else wh_batch1775 (dirs will show DIFF from gone->restored).
If the hidden_files write fails (disk-quota flap), save to /tmp as fallback and
print the path; promote to hidden_files when quota clears. Do NOT stash ONLY in
/tmp without saying so."""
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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

out = {}
for repo, d in DIRS:
    key = f"{repo}/{d}"
    enc = "/".join(urllib.parse.quote(seg) for seg in d.split("/"))
    try:
        data = get(f"/repos/{repo}/contents/{enc}")
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": e.code, "path": f"/repos/{repo}/contents/{enc}",
                          "body": e.read().decode("utf-8", errors="replace")[:500]}))
        sys.exit(1)
    entries = [{"name": e["name"], "type": e["type"], "size": e.get("size"), "sha": e.get("sha")}
               for e in data] if isinstance(data, list) else data
    out[key] = entries
    print(f"{key}: {len(entries)} entries")

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1777_fresh_upstream.json"
try:
    with open(dest, "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("saved", dest)
except OSError as e:
    fb = "/tmp/wh_batch1777_fresh_upstream.json"
    print("WRITE FAILED (quota flap?):", e, "— saving fallback to", fb)
    try:
        with open(fb, "w") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        print("saved fallback", fb, "— PROMOTE to hidden_files when quota clears")
    except OSError as e2:
        print("FALLBACK WRITE FAILED:", e2)
        sys.exit(2)
prev = None
prev_path = None
for cand in ["/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1776_fresh_upstream.json",
             "/tmp/wh_batch1776_fresh_upstream.json",
             "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1775_fresh_upstream.json"]:
    if os.path.exists(cand):
        prev = json.load(open(cand)); prev_path = cand; break
if prev is None:
    print("NO PREVIOUS RECORD FOUND (1776 or 1775) — cannot diff; record saved above")
    sys.exit(0)
print("diffing vs", prev_path)
for k, v in out.items():
    same = (prev.get(k) == v)
    print(f"{k}: {'SAME' if same else 'DIFF'} vs {prev_path}")
    if not same:
        print("  prev:", json.dumps(prev.get(k))[:1000])
        print("  new :", json.dumps(v)[:1000])
print("ALL SAME" if all(prev.get(k) == v for k, v in out.items()) else "DIFFERENCES FOUND")
