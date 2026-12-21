import json, os, sys, hashlib, glob, subprocess, time
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
import urllib.request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HF = os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files")

def api(path):
    from dynamic_credentials import get_credential
    cred = get_credential("github-api")
    req = urllib.request.Request(f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {cred}", "Accept": "application/vnd.github+json", "User-Agent": "muse"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(65536), b""): h.update(c)
    return h.hexdigest()

def count(pattern):
    return len(glob.glob(pattern, recursive=True))

out = {"run_local": "2026-12-05 12:06:32 CST", "last_run_local": "2026-12-05 11:56:32 CST"}

try:
    ref = api(f"/repos/{REPO}/git/ref/heads/main")
    out["main"] = ref["object"]["sha"]
    commit = api(f"/repos/{REPO}/git/commits/{out['main']}")
    out["main_commit_date"] = commit["committer"]["date"]
    prs = api(f"/repos/{REPO}/pulls?state=open&per_page=100")
    out["open_prs"] = sorted([p["number"] for p in prs])
    out["open_prs_count"] = len(prs)
except Exception as e:
    out["api_error"] = f"{type(e).__name__}: {e}"

# previous watermark
try:
    prev = json.load(open(os.path.join(HF, "sprite-art-check-20261205-1156.json")))
    out["main_previous"] = prev.get("main")
    out["btime_previous"] = prev.get("btime")
except Exception as e:
    out["prev_error"] = str(e)

base = os.path.expanduser("~/workspace/mochiichao-work")
out["bake"] = {
    "dorowani": {"files": count(f"{base}/sprites-bake/sheets-rigged/dorowani/**/*"), "renders": count(f"{base}/sprites-bake/sheets-rigged/dorowani/renders/*")},
    "gabu": {"files": count(f"{base}/sprites-bake/sheets-rigged/gabu/**/*"), "renders": count(f"{base}/sprites-bake/sheets-rigged/gabu/renders/*")},
    "renders_v2": {"files": count(f"{base}/sprites-bake/renders-v2/**/*"), "pngs": count(f"{base}/sprites-bake/renders-v2/**/*.png")},
    "sheets_v2": {"files": count(f"{base}/sprites-bake/sheets-v2/**/*"), "pngs": count(f"{base}/sprites-bake/sheets-v2/**/*.png")},
    "v2_proof": {"files": count(f"{base}/sprites-bake/rigged/v2-proof/*"), "pngs": count(f"{base}/sprites-bake/rigged/v2-proof/*.png")},
}
for name, p in [("lane_log", f"{base}/sprite-art-lane-log.md"),
                ("coord", f"{base}/sprite-art/CHECKPOINT-COORDINATOR.md"),
                ("v2verif", f"{base}/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md")]:
    out[name] = {"size": os.path.getsize(p), "md5": md5(p), "mtime": os.path.getmtime(p)} if os.path.exists(p) else None

# new sprite files since 11:56 CST (17:56 UTC) - use mmin via find on mtime epoch
cutoff = 1796493400  # approx 2026-12-05 17:56 UTC; refine below with file mtime compare
new = []
for d in [f"{base}/sprite-art", f"{base}/sprites-bake"]:
    for f in glob.glob(f"{d}/**/*", recursive=True):
        if os.path.isfile(f) and os.path.getmtime(f) > 1796493400:
            new.append(f)
out["new_sprite_files_since_last_run"] = len(new)
out["new_sprite_files_list"] = new[:20]

r = subprocess.run(["pgrep", "-x", "blender"], capture_output=True)
out["blender_running"] = (r.returncode == 0)
with open("/proc/stat") as f:
    for line in f:
        if line.startswith("btime"):
            out["btime"] = int(line.split()[1])
out["vm_reboot_since_last_run"] = out.get("btime") != out.get("btime_previous")

# Pages check (no auth)
try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", headers={"User-Agent": "muse"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            out["pages_http"] = resp.status
    except urllib.error.HTTPError as e:
        out["pages_http"] = e.code
except Exception as e:
    out["pages_http"] = f"error: {e}"

# other-lane landings since last run (western-heart-anims BATCH-298*)
wh = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims")
landings = []
for f in sorted(glob.glob(f"{wh}/BATCH-298*-LAND-SUMMARY.md")):
    landings.append(f"{os.path.basename(f)} ({os.path.getsize(f)} B, md5 {md5(f)}, mtime {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(os.path.getmtime(f)))})")
out["other_lane_298x_landings"] = landings

print(json.dumps(out, indent=1, sort_keys=True))
with open(os.path.join(HF, "sprite-art-check-20261205-1206.json"), "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
