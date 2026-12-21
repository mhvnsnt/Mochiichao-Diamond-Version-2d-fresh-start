"""Batch 2533 GUARD check-only (adapted from wh_batch2523_sit_check_run.py).
Check-only, /tmp only: collapse event 43 active at dispatch; reboot ~07:39 UTC
(reboot #38, uptime 2 min at 07:42 UTC) wiped /tmp staged summaries 2523-2541.
Gate probes this run FIRSTHAND ~07:42 UTC: home-root create rc=0, home-root
append rc=0, hidden_files create rc=0 -- event 43 appears CLEARED by reboot #38,
but this run stays check-only per task (no landing attempt; parent owns clearance).
Settled record: slot 2533 = GUARD (event-41 record: summary 9,106 B, md5 abe4f544).
PREV head = wh_batch2522_fresh_upstream.json (home, survived). Upstream md5
81dbbd3c unchanged since 2501 per 2523 script header -- verify firsthand.
Would-be landing if queue lands in order: 478th home-landed / 507th consecutive.
"""
import hashlib, json, os, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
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
OUT_TMP = "/tmp/wh_batch2533_guard_fresh_upstream.json"
PREV = os.path.join(HOME, "wh_batch2522_fresh_upstream.json")
out = {}
for repo, path in DIRS:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"])
    print(f"{repo}/{path}: {len(data)} entries")
json.dump(out, open(OUT_TMP, "w"), indent=1, sort_keys=True)
print("written", OUT_TMP)
print("md5", hashlib.md5(open(OUT_TMP, "rb").read()).hexdigest())
print("diffing vs", PREV)
prev = json.load(open(PREV))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        sa = {e["name"]: e for e in (out.get(key) or [])}
        sb = {e["name"]: e for e in (prev.get(key) or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2533-guard={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
