"""Batch 2082 upstream check (authored for the next run).

Fetches the 6 watched GitHub Contents dirs via the custom.github-api
connector's surrogate credential helper and diffs vs the 2079 record
(the last record on home disk; 2080/2081 records never landed on home
disk — /tmp-only copies lost to /tmp non-persistence — but the 2081
run verified 2081 == 2080 == 2079, so diffing vs 2079 is equivalent
when all 6 dirs are identical).
Home-disk paths are primary; /tmp is the fallback (QUOTA #48 may block
home writes, and /tmp does not survive across exec calls, so land the
record to home disk in the same call that creates it).
"""
import hashlib
import json
import os
import sys
import urllib.request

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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())


DIRS = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]

HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
OUT = os.path.join(HOME, "wh_batch2082_fresh_upstream.json")
PREV = os.path.join(HOME, "wh_batch2079_fresh_upstream.json")

out = {}
for repo, path in DIRS:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"],
    )
    print(f"{repo}/{path}: {len(data)} entries")

try:
    json.dump(out, open(OUT, "w"), indent=1, sort_keys=True)
    print("written", OUT)
except OSError as e:
    OUT = "/tmp/wh_batch2082_fresh_upstream.json"
    json.dump(out, open(OUT, "w"), indent=1, sort_keys=True)
    print("home write failed (%s); wrote fallback %s" % (e, OUT))

print("md5", hashlib.md5(open(OUT, "rb").read()).hexdigest())

prev = json.load(open(PREV))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        sa = {e["name"]: e for e in (out.get(key) or [])}
        sb = {e["name"]: e for e in (prev.get(key) or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: 2079={sb.get(n)} 2082={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs 2079 (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
