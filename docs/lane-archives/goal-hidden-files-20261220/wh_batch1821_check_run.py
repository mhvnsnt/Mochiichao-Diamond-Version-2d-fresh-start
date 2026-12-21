import json, sys, urllib.request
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

dirs = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]
out = {}
for repo, path in dirs:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"],
    )
    print(f"{repo}/{path}: {len(data)} entries")

prev = json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1820_fresh_upstream.json"))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        print(f"DIFF: {key}")
        print(f"  prev: {len(prev.get(key, []))} entries")
        print(f"  now:  {len(out.get(key, []))} entries")
        prev_names = {e["name"]: e for e in prev.get(key, [])}
        now_names = {e["name"]: e for e in out.get(key, [])}
        for n in sorted(set(prev_names) | set(now_names)):
            if prev_names.get(n) != now_names.get(n):
                print(f"    {n}: prev={prev_names.get(n)} now={now_names.get(n)}")
if not diffs:
    print("ALL SAME vs batch 1820 record")

json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1821_fresh_upstream.json", "w"), indent=1, sort_keys=True)
print("written /home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1821_fresh_upstream.json")
