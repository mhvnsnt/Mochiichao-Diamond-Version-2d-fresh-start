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
s, pages = get("/pages")
out["pages_status"] = s
s, ghp = get("/branches/gh-pages")
out["gh_pages_branch_status"] = s
def count_ext(root, ext):
    n = 0
    for dp, _, files in os.walk(root):
        n += sum(1 for f in files if f.lower().endswith(ext))
    return n
out["webp_sprite_art"] = count_ext(os.path.join(WORK, "sprite-art"), ".webp")
out["bake_png"] = count_ext(os.path.join(WORK, "sprites-bake"), ".png")
out["rigged_png"] = count_ext(os.path.join(WORK, "sprites-bake", "rigged"), ".png")
proof = 0
for dp, dns, files in os.walk(os.path.join(WORK, "sprites-bake")):
    if "proof" in os.path.basename(dp).lower():
        proof += len(files)
out["v2_proof_files"] = proof
for _c in ["dorowani", "gabu"]:
    _d = os.path.join(WORK, "sprites-bake", "renders-v2", _c)
    out["renders_v2_" + _c] = len(os.listdir(_d)) if os.path.isdir(_d) else "MISSING"
    _s = os.path.join(WORK, "sprites-bake", "sheets-rigged", _c, "renders")
    out["sheets_rigged_renders_" + _c] = len(os.listdir(_s)) if os.path.isdir(_s) else "MISSING"
    _s2 = os.path.join(WORK, "sprites-bake", "sheets-rigged", _c)
    out["sheets_rigged_" + _c] = len(os.listdir(_s2)) if os.path.isdir(_s2) else "MISSING"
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
# last sprite-art check 06:26 CST = 12:26 UTC
since_0626 = calendar.timegm((2026, 11, 17, 12, 26, 0, 0, 0, 0))
out["files_modified_since_0626_sprite_art"] = modified_since(os.path.join(WORK, "sprite-art"), since_0626)
out["files_modified_since_0626_sprites_bake"] = modified_since(os.path.join(WORK, "sprites-bake"), since_0626)
for p in ["sprite-art-lane-log.md",
          "sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md",
          "sprite-art/CHECKPOINT-COORDINATOR.md"]:
    fp = os.path.join(WORK, p)
    out["mtime_" + p.split("/")[-1]] = subprocess.run(["stat", "-c", "%y %s", fp], capture_output=True, text=True).stdout.strip()
out["mtime_daily_log"] = subprocess.run(["stat", "-c", "%y %s", "/home/hatch/memory/2026-11-17.md"], capture_output=True, text=True).stdout.strip()
for tag in ["0736a", "0736b"]:
    probe = os.path.join(HF, "sprite-art-probe-%s.txt" % tag)
    try:
        with open(probe, "w") as f:
            f.write("sprite-art show-and-tell probe %s 2026-11-17 07:36 CST\n" % tag)
        with open(probe, "a") as f:
            f.write("append line ok\n")
        tail = open(probe).read()
        out["quota_probe_" + tag] = "FULL-OK" if ("probe %s" % tag in tail and "append line ok" in tail) else "SPLIT"
    except Exception as e:
        out["quota_probe_" + tag] = "FULL-FAIL: %s" % e
out["tmp_files"] = len(os.listdir("/tmp"))
r = subprocess.run(["df", "-h", "/home/hatch"], capture_output=True, text=True)
out["disk"] = r.stdout.strip().splitlines()[-1] if r.stdout else "?"
r = subprocess.run(["uptime"], capture_output=True, text=True)
out["uptime"] = r.stdout.strip()
r = subprocess.run(["ps", "aux"], capture_output=True, text=True)
out["blender_running"] = any("blender" in l.lower() for l in r.stdout.splitlines() if "ps aux" not in l)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HF, "sprite-art-check-20261117-0736.json"), "w"), indent=1)
print("written sprite-art-check-20261117-0736.json")
