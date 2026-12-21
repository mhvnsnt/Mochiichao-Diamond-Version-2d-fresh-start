import json, os, sys, hashlib, glob, subprocess, time
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
import urllib.request, urllib.error
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HF = os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files")

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api-sprite1306")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(65536), b""): h.update(c)
    return h.hexdigest()

def count(pattern):
    return len(glob.glob(pattern, recursive=True))

out = {"run_local": "2026-12-05 13:06:32 CST", "last_run_local": "2026-12-05 12:56:32 CST"}

try:
    me = api("/user")
    out["api_login"] = me.get("login")
    out["api_id"] = me.get("id")
    ref = api(f"/repos/{REPO}/git/ref/heads/main")
    out["main"] = ref["object"]["sha"]
    commit = api(f"/repos/{REPO}/git/commits/{out['main']}")
    out["main_commit_date"] = commit["committer"]["date"]
    out["main_commit_message"] = commit["message"][:200]
    prs = api(f"/repos/{REPO}/pulls?state=open&per_page=100")
    out["open_prs"] = sorted([p["number"] for p in prs])
    out["open_prs_count"] = len(prs)
    closed = api(f"/repos/{REPO}/pulls?state=closed&per_page=20&sort=updated&direction=desc")
    merged = [{"number": p["number"], "merged_at": p.get("merged_at"), "title": p["title"][:120]} for p in closed if p.get("merged_at")]
    out["recent_merged_prs"] = merged[:10]
    out["api_note"] = "Fresh reads via custom.github-api add_surrogate_to_request route (same as helper github_api.py read)."
except Exception as e:
    out["api_error"] = f"{type(e).__name__}: {e}"

prev_path = os.path.join(HF, "sprite-art-check-20261205-1256.json")
try:
    prev = json.load(open(prev_path))
    out["main_previous"] = prev.get("main")
    out["btime_previous"] = prev.get("btime")
    out["open_prs_previous"] = prev.get("open_prs")
    out["bake_previous"] = prev.get("bake")
    cutoff = os.path.getmtime(prev_path)
    out["cutoff_epoch"] = cutoff
    out["cutoff_utc"] = time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(cutoff))
except Exception as e:
    out["prev_error"] = str(e)
    cutoff = 1796495852

base = os.path.expanduser("~/workspace/mochiichao-work")
out["bake"] = {
    "dorowani": {"files": count(f"{base}/sprites-bake/sheets-rigged/dorowani/**/*"), "renders": count(f"{base}/sprites-bake/sheets-rigged/dorowani/renders/*")},
    "gabu": {"files": count(f"{base}/sprites-bake/sheets-rigged/gabu/**/*"), "renders": count(f"{base}/sprites-bake/sheets-rigged/gabu/renders/*")},
    "renders_v2": {"files": count(f"{base}/sprites-bake/renders-v2/**/*"), "pngs": count(f"{base}/sprites-bake/renders-v2/**/*.png")},
    "sheets_v2": {"files": count(f"{base}/sprites-bake/sheets-v2/**/*"), "pngs": count(f"{base}/sprites-bake/sheets-v2/**/*.png")},
    "v2_proof": {"files": count(f"{base}/sprites-bake/rigged/v2-proof/*"), "pngs": count(f"{base}/sprites-bake/rigged/v2-proof/*.png")},
}
out["bake_changed"] = out["bake"] != out.get("bake_previous")
for name, p in [("lane_log", f"{base}/sprite-art-lane-log.md"),
                ("coord", f"{base}/sprite-art/CHECKPOINT-COORDINATOR.md"),
                ("v2verif", f"{base}/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md"),
                ("memory", os.path.expanduser("~/MEMORY.md"))]:
    out[name] = {"size": os.path.getsize(p), "md5": md5(p), "mtime": os.path.getmtime(p)} if os.path.exists(p) else None

out["files_unchanged"] = all(
    out.get(k, {}).get("md5") == prev.get(k, {}).get("md5") and out.get(k, {}).get("size") == prev.get(k, {}).get("size")
    for k in ["lane_log", "coord", "v2verif", "memory"]
) if 'prev' in locals() else None

new = []
for d in [f"{base}/sprite-art", f"{base}/sprites-bake"]:
    for f in glob.glob(f"{d}/**/*", recursive=True):
        if os.path.isfile(f) and os.path.getmtime(f) > cutoff:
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
out["main_changed"] = out.get("main") != out.get("main_previous")
out["open_prs_changed"] = out.get("open_prs") != out.get("open_prs_previous")

try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", headers={"User-Agent": "muse"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            out["pages_http"] = resp.status
    except urllib.error.HTTPError as e:
        out["pages_http"] = e.code
except Exception as e:
    out["pages_http"] = f"error: {e}"

wh = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims")
landings = []
since = []
for pat in [f"{wh}/BATCH-298*-LAND-SUMMARY.md", f"{wh}/BATCH-299*-LAND-SUMMARY.md"]:
    for f in sorted(glob.glob(pat)):
        entry = f"{os.path.basename(f)} ({os.path.getsize(f)} B, md5 {md5(f)}, mtime {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(os.path.getmtime(f)))})"
        landings.append(entry)
        if os.path.getmtime(f) > cutoff:
            since.append(entry)
out["other_lane_298x_landings"] = landings
out["other_lane_landings_since_last_run"] = since
out["batch_2988_landed"] = os.path.exists(f"{wh}/BATCH-2988-GUARD-LAND-SUMMARY.md")
out["batch_2989_landed"] = os.path.exists(f"{wh}/BATCH-2989-WALK-LAND-SUMMARY.md")
out["batch_2990_landed"] = os.path.exists(f"{wh}/BATCH-2990-RUN-LAND-SUMMARY.md")
out["batch_2991_landed"] = len(glob.glob(f"{wh}/BATCH-2991*LAND*")) > 0
out["batch_2992_landed"] = len(glob.glob(f"{wh}/BATCH-2992*LAND*")) > 0
out["batch_2993_landed"] = len(glob.glob(f"{wh}/BATCH-2993*LAND*")) > 0
out["batch_2994_landed"] = len(glob.glob(f"{wh}/BATCH-2994*LAND*")) > 0
out["batch_2995_landed"] = len(glob.glob(f"{wh}/BATCH-2995*LAND*")) > 0
out["animw_0026_landed"] = len(glob.glob(f"{wh}/BATCH-ANIMW-0026*")) > 0
out["animw_landings_since_last_run"] = []
for f in sorted(glob.glob(f"{wh}/BATCH-ANIMW-*.md")):
    if os.path.getmtime(f) > cutoff:
        out["animw_landings_since_last_run"].append(f"{os.path.basename(f)} ({os.path.getsize(f)} B, md5 {md5(f)}, mtime {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(os.path.getmtime(f)))})")
out["next_other_lane_owed"] = "2995 DANCE" if out["batch_2994_landed"] and not out["batch_2995_landed"] else ("2994 RUN" if out["batch_2993_landed"] else "2993 WALK")

merged_since = []
for m in out.get("recent_merged_prs", []):
    if m.get("merged_at") and m["merged_at"] > "2026-12-05T18:56:32Z":
        merged_since.append(m)
out["pr_merged_since_last_run"] = merged_since if merged_since else None
out["material_sprite_art_change"] = bool(out["main_changed"] or out["bake_changed"] or out["new_sprite_files_since_last_run"] > 0 or not out["files_unchanged"] or merged_since)

print(json.dumps(out, indent=1, sort_keys=True))
with open(os.path.join(HF, "sprite-art-check-20261205-1306.json"), "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
