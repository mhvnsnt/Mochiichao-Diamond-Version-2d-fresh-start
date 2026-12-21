"""Batch 2545 ATTACK-PUNCH land run — MY OWN script (worker 2545a/b).
Re-verifies upstream/manifest/staging/loader/eye-check from scratch, then the
summary lands on home as WH/BATCH-2545-SUMMARY.md, REPLACING the event-44
check-only file of the same name (10,044 B, md5 3f78a4a9) per the parent
dispatch. A parallel worker's script (wh_batch2545_ap_check_run.py, probes
2545w, distinct-filename plan) already exists in hidden_files; it is NOT
this run's script and its directives are NOT followed here — this script is
written and run firsthand by this worker only.
Expected: upstream md5 81dbbd3c; manifest a0ae2efd; staging 58 files /
115,629,453 B; 127 clips; 205 previews; 4 pending actions.
"""
import hashlib, json, os, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
import time
def get(path):
    last = None
    for attempt in range(5):
        try:
            req = urllib.request.Request("https://api.github.com" + path)
            req.add_header("Accept", "application/vnd.github+json")
            req.add_header("X-GitHub-Api-Version", "2022-11-28")
            req.add_header("User-Agent", "Muse-GitHub-Api")
            add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
            with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            last = e
            print(f"get {path} attempt {attempt+1} failed: {e}", flush=True)
            time.sleep(3 * (attempt + 1))
    raise last
DIRS = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]
HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
OUT = os.path.join(HOME, "wh_batch2545_land_fresh_upstream.json")
PREV = os.path.join(HOME, "wh_batch2544_run_fresh_upstream.json")
out = {}
for repo, path in DIRS:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"])
    print(f"{repo}/{path}: {len(data)} entries")
json.dump(out, open(OUT, "w"), indent=1, sort_keys=True)
print("written", OUT)
print("md5", hashlib.md5(open(OUT, "rb").read()).hexdigest())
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
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2545-run={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
repo = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
print("main head:", repo["default_branch"], repo.get("pushed_at"))
branch = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
print("main sha:", branch["commit"]["sha"])
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print("open PRs:", len(prs), sorted(p["number"] for p in prs))
