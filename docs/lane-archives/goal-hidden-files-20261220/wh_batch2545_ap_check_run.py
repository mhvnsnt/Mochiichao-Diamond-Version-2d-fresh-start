"""Batch 2545 ATTACK-PUNCH land run (adapted by hand from wh_batch2540_guard_check_run.py).
LAND RUN: VM reboot #48 (Nov 21 03:41 UTC, btime 1795232455) ended collapse event 53
(~21:41 CST). /tmp cleared by the reboot — all event-53 /tmp check-only records
(2538-2550) destroyed; re-land = fresh re-run, not copy-back. 2538 ATTACK-PUNCH
landed ~21:45 CST (10,640 B, md5 b7aa2491); 2539 DANCE landed ~21:49 CST
(9,421 B); 2540 GUARD landed ~21:52-21:55 CST (9,942 B, md5 0f06e7c7);
2541 SIT landed ~22:00 CST (13,879 B, md5 5724c9df); 2542 WALK landed ~22:05-22:09 CST (13,159 B, md5 4a6a49be); 2543 IDLE landed ~22:12 CST (13,701 B, md5 4d618c5a); 2544 RUN landed
~22:17-22:19 CST (9,826 B, md5 31666830cf809f6493486f900316fa47).
Gate verified firsthand by this run: probes 2545w FULL-OK
(/tmp + home-root + hidden_files create+append rc=0, tails verified;
5,500 B bulk write md5 4d7369bf rc=0).
This run re-verifies upstream/manifest/staging/loader/eye-check from scratch,
then the summary lands on home as WH/BATCH-2545-LAND-SUMMARY.md
(BATCH-2545-SUMMARY.md already exists as the event-44 check-only record —
DO NOT overwrite it).
Dispatch: 2545 ATTACK-PUNCH (7-cycle: ...2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH).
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
OUT = os.path.join(HOME, "wh_batch2545_ap_fresh_upstream.json")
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
