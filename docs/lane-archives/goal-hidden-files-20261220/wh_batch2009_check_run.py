import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
dirs = [
 ("mhvnsnt/western-heart","anims/show/cape-jones"),
 ("mhvnsnt/western-heart","assets/free-pull-1/cmu-mocap/fighting"),
 ("mhvnsnt/western-heart","game/assets/anim/oss/community"),
 ("mhvnsnt/cape-jones","3d-assets/animation/mocap-cmu"),
 ("mhvnsnt/cape-jones","3d-assets/animation/mocap-sit"),
 ("mhvnsnt/AshLane-prototype","public/motion/ual"),
]
out={}
for repo, path in dirs:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted([{"name":e["name"],"type":e["type"],"size":e["size"],"sha":e["sha"]} for e in data], key=lambda x:x["name"])
    print(f"{repo}/{path}: {len(data)} entries")
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2009_fresh_upstream.json"
PREV = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2008_fresh_upstream.json"
json.dump(out, open(OUT,"w"), indent=1, sort_keys=True)
print("written", OUT)
prev = json.load(open(PREV))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        sa = {e["name"]: e for e in (out.get(key) or [])}
        sb = {e["name"]: e for e in (prev.get(key) or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: 2008={sb.get(n)}  2009={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs 2008 (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
