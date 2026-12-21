"""Batch 2538 ATTACK-PUNCH land run (adapted by hand from wh_batch2537_run_check_run.py).
LAND RUN: VM reboot #48 (Nov 21 03:41 UTC, btime 1795232455) ended collapse event 53
(~21:41 CST; event-53 onset ~20:17 CST, first fails ~20:26 CST per parallel lane;
this run's first fails ~21:37 CST). /tmp cleared by the reboot — all event-53
/tmp check-only records (2538-2550) destroyed; re-land = fresh re-run, not copy-back.
Gate verified firsthand by this run: probes 2538d/b FULL-OK
(/tmp + home-root + hidden_files creates+appends rc=0, tails verified;
7,221 B bulk write rc=0, md5 bb04a12914c5e2944916ceb3aee63647).
This run re-verifies upstream/manifest/staging/loader/eye-check from scratch,
then the summary lands on home as WH/BATCH-2538-SUMMARY.md.
Dispatch: 2538 ATTACK-PUNCH (7-cycle: ...2533 GUARD -> 2534 SIT -> 2535 WALK -> 2536 IDLE -> 2537 RUN -> 2538 ATTACK-PUNCH).
Expected: upstream md5 81dbbd3c; manifest a0ae2efd; staging 58 files /
115,629,453 B; 127 clips; 205 previews; 4 pending actions.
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
OUT = os.path.join(HOME, "wh_batch2538_ap_fresh_upstream.json")
PREV = os.path.join(HOME, "wh_batch2537_run_fresh_upstream.json")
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
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2538-run={sa.get(n)}")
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
