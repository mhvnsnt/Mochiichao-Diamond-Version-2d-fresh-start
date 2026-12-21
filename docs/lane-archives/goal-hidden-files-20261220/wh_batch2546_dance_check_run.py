"""Batch 2546 DANCE land run — MY OWN script (worker 2546w).
Fresh upstream pull via custom.github-api Contents API (NO clone), diff vs
2545 land-run upstream JSON; main head + open PRs for fresh-start repo;
Pages 404 check; manifest re-verification.
Expected: upstream md5 81dbbd3c (all 6 dirs identical vs 2544/2545);
manifest a0ae2efd, 127 clips, 83 actions, staging 58 files / 115,629,453 B,
205 previews, 0 missing staged_path/preview.
"""
import hashlib, json, os, sys, urllib.request, urllib.error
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
OUT = os.path.join(HOME, "wh_batch2546_dance_fresh_upstream.json")
PREV = os.path.join(HOME, "wh_batch2545_land_fresh_upstream.json")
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
print("upstream md5", hashlib.md5(open(OUT, "rb").read()).hexdigest())
print("prev md5", hashlib.md5(open(PREV, "rb").read()).hexdigest())
prev = json.load(open(PREV))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        sa = {e["name"]: e for e in (out.get(key) or [])}
        sb = {e["name"]: e for e in (prev.get(key) or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2546-run={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs 2545 land run (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
repo = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
print("main default branch:", repo["default_branch"], "pushed_at:", repo.get("pushed_at"))
branch = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
print("main sha:", branch["commit"]["sha"])
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print("open PRs:", len(prs), sorted(p["number"] for p in prs))
# Pages check
try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
    with urllib.request.urlopen(req, timeout=20) as r:
        print("Pages status:", r.status)
except urllib.error.HTTPError as e:
    print("Pages status:", e.code)
except Exception as e:
    print("Pages check failed:", e)
# Manifest verification
M = "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json"
raw = open(M, "rb").read()
m = json.loads(raw)
print("manifest md5", hashlib.md5(raw).hexdigest())
print("clips:", len(m["clips"]), "actions:", len(m["action_vocabulary"]))
staged = [c for c in m["clips"] if c.get("staged_path")]
print("staging files:", len(staged), "bytes:", sum(c.get("bytes", 0) for c in staged))
previews = [c for c in m["clips"] if c.get("preview")]
print("previews:", len(previews))
print("missing staged_path:", sum(1 for c in m["clips"] if not c.get("staged_path")),
      "missing preview:", sum(1 for c in m["clips"] if not c.get("preview")))
pend = m.get("pending_actions") or m.get("pending") or []
print("pending actions:", len(pend) if isinstance(pend, list) else pend)
dance = [c for c in m["clips"] if (c.get("action") or "").startswith("dance")]
print("dance family:", len(dance), [c["id"] for c in dance])
for c in dance:
    print(" ", c["id"], "clip_name:", c.get("clip_name"), "frames:", json.dumps(c.get("frames")),
          "preview:", c.get("preview"), "verification:", c.get("verification"))
