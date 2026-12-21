import calendar, json, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO
WORK = "/home/hatch/workspace/mochiichao-work"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
out = {}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request(BASE + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = commit.get("sha")
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:120]
s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = sorted([p["number"] for p in prs]) if isinstance(prs, list) else {"error": prs}
def count_ext(root, ext):
    n = 0
    for dp, _, files in os.walk(root):
        n += sum(1 for f in files if f.lower().endswith(ext))
    return n
out["webp_sprite_art"] = count_ext(os.path.join(WORK, "sprite-art"), ".webp")
out["bake_png"] = count_ext(os.path.join(WORK, "sprites-bake"), ".png")
out["rigged_png"] = count_ext(os.path.join(WORK, "sprites-bake", "rigged"), ".png")
# v2-proof files: count files under any dir named *proof* in sprites-bake
proof = 0
for dp, dns, files in os.walk(os.path.join(WORK, "sprites-bake")):
    if "proof" in os.path.basename(dp).lower():
        proof += len(files)
out["v2_proof_files"] = proof
out["dorowani_renders"] = len(os.listdir(os.path.join(WORK, "sprites-bake", "sheets-rigged", "dorowani", "renders"))) if os.path.isdir(os.path.join(WORK, "sprites-bake", "sheets-rigged", "dorowani", "renders")) else "MISSING"
out["gabu_renders"] = len(os.listdir(os.path.join(WORK, "sprites-bake", "sheets-rigged", "gabu", "renders"))) if os.path.isdir(os.path.join(WORK, "sprites-bake", "sheets-rigged", "gabu", "renders")) else "MISSING"
def modified_since(root, since_epoch):
    changed = []
    for dp, _, files in os.walk(root):
        for f in files:
            p = os.path.join(dp, f)
            try:
                if os.path.getmtime(p) >= since_epoch:
                    changed.append(p)
            except OSError:
                pass
    return changed
since_2336 = calendar.timegm((2026, 11, 17, 5, 36, 0, 0, 0, 0))
out["files_modified_since_2336"] = (modified_since(os.path.join(WORK, "sprite-art"), since_2336) + modified_since(os.path.join(WORK, "sprites-bake"), since_2336))
for _c in ["dorowani","gabu"]:
    _d=os.path.join(WORK,"sprites-bake","renders-v2",_c)
    out["renders_v2_"+_c]=len(os.listdir(_d)) if os.path.isdir(_d) else "MISSING"
# checkpoint mtimes
for p in ["sprite-art-lane-log.md",
          "sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md",
          "sprite-art/CHECKPOINT-COORDINATOR.md"]:
    fp = os.path.join(WORK, p)
    out["mtime_" + p.split("/")[-1]] = subprocess.run(["stat","-c","%y %s",fp], capture_output=True, text=True).stdout.strip()
# home quota probe: create + append + tail-verify in hidden_files
probe = os.path.join(HF, "sprite-art-probe-2346a.txt")
try:
    with open(probe, "w") as f:
        f.write("sprite-art show-and-tell probe 2346a 2026-11-16 23:46 CST\n")
    with open(probe, "a") as f:
        f.write("append line ok\n")
    tail = open(probe).read()
    out["quota_probe"] = "FULL-OK" if ("probe 2346a" in tail and "append line ok" in tail) else "SPLIT"
except Exception as e:
    out["quota_probe"] = "FULL-FAIL: %s" % e
out["tmp_files"] = len(os.listdir("/tmp"))
r = subprocess.run(["df", "-h", "/home/hatch"], capture_output=True, text=True)
out["disk"] = r.stdout.strip().splitlines()[-1] if r.stdout else "?"
r = subprocess.run(["ps", "aux"], capture_output=True, text=True)
out["blender_running"] = any("blender" in l and "python3" not in l and "ps aux" not in l for l in r.stdout.splitlines())
out["blender_note"] = [l.strip()[:160] for l in r.stdout.splitlines() if "blender" in l.lower() and "python3" not in l][:3]
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HF, "sprite-art-check-20261116-2346.json"), "w"), indent=1)
print("written sprite-art-check-20261116-2346.json")
