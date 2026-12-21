import json, hashlib, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

HF = os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files")
prev = json.load(open(os.path.join(HF, "sprite-art-check-20261205-1536.json")))

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())

me = get("/user")
main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
open_prs = sorted(p["number"] for p in prs)

def fstat(p):
    p = os.path.expanduser(p)
    b = open(p, "rb").read()
    return {"md5": hashlib.md5(b).hexdigest(), "size": len(b), "mtime": os.path.getmtime(p)}

def count_files(root, ext=None):
    n = 0; png = 0
    for dp, _, fs in os.walk(os.path.expanduser(root)):
        for f in fs:
            n += 1
            if f.lower().endswith(".png"): png += 1
    return n, png

bake = {}
for k, root in [("dorowani", "~/workspace/mochiichao-work/sprites-bake/sheets-rigged/dorowani"),
                ("gabu", "~/workspace/mochiichao-work/sprites-bake/sheets-rigged/gabu")]:
    n, _ = count_files(root)
    r = len([f for f in os.listdir(os.path.expanduser(root + "/renders")) if f.endswith(".png")])
    bake[k] = {"files": n, "renders": r}
for k, root in [("renders_v2", "~/workspace/mochiichao-work/sprites-bake/renders-v2"),
                ("sheets_v2", "~/workspace/mochiichao-work/sprites-bake/sheets-v2"),
                ("v2_proof", "~/workspace/mochiichao-work/sprites-bake/rigged/v2-proof")]:
    n, png = count_files(root)
    bake[k] = {"files": n, "pngs": png}

cutoff = prev["cutoff_epoch"] + 600  # prev run + 10m
new_files = []
for root in ["~/workspace/mochiichao-work/sprite-art", "~/workspace/mochiichao-work/sprites-bake"]:
    for dp, _, fs in os.walk(os.path.expanduser(root)):
        for f in fs:
            p = os.path.join(dp, f)
            if os.path.getmtime(p) > cutoff: new_files.append(p)

btime = int(open("/proc/stat").read().split("btime ")[1].split()[0])
blender_rc = subprocess.run(["pgrep", "-x", "blender"], capture_output=True).returncode

try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
    urllib.request.urlopen(req, timeout=20)
    pages = 200
except urllib.error.HTTPError as e:
    pages = e.code
except Exception as e:
    pages = str(e)

out = {
 "run_local": "2026-12-05 15:46:32 CST", "last_run_local": prev["run_local"],
 "api_login": me.get("login"), "api_id": me.get("id"),
 "main": main.get("sha"), "main_previous": prev["main"], "main_changed": main.get("sha") != prev["main"],
 "main_commit_date": main.get("commit", {}).get("committer", {}).get("date"),
 "main_commit_message": main.get("commit", {}).get("message", "")[:200],
 "open_prs": open_prs, "open_prs_previous": prev["open_prs"], "open_prs_changed": open_prs != prev["open_prs"],
 "open_prs_count": len(open_prs), "pages_http": pages,
 "lane_log": fstat("~/workspace/mochiichao-work/sprite-art-lane-log.md"),
 "v2verif": fstat("~/workspace/mochiichao-work/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md"),
 "coord": fstat("~/workspace/mochiichao-work/sprite-art/CHECKPOINT-COORDINATOR.md"),
 "memory": fstat("~/MEMORY.md"),
 "bake": bake, "bake_previous": prev["bake"], "bake_changed": bake != prev["bake"],
 "new_sprite_files_since_last": len(new_files), "new_sprite_files_list": new_files,
 "blender_running": blender_rc == 0, "blender_pgrep_rc": blender_rc,
 "btime": btime, "btime_previous": prev["btime"], "vm_reboot_since_last_run": btime != prev["btime"],
 "cutoff_epoch": cutoff,
}
out["files_unchanged"] = all(out[k]["md5"] == prev[k]["md5"] for k in ["lane_log", "v2verif", "coord", "memory"])
out["material_sprite_art_change"] = bool(out["main_changed"] or out["bake_changed"] or new_files or not out["files_unchanged"])
json.dump(out, open(os.path.join(HF, "sprite-art-check-20261205-1546.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(out, indent=1, sort_keys=True))
