import json, os, subprocess, urllib.request, time
GH = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def gh(path):
    req = urllib.request.Request(GH+path, headers={"Accept":"application/vnd.github+json","User-Agent":"sprite-art-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
out = {}
try:
    main = gh("/commits/main")
    out["main_head"] = main["sha"]; out["main_short"] = main["sha"][:7]
    out["main_date"] = main["commit"]["committer"]["date"]
except Exception as e:
    out["main_error"] = str(e)
try:
    prs = gh("/pulls?state=open&per_page=100")
    out["open_prs"] = sorted(p["number"] for p in prs)
except Exception as e:
    out["prs_error"] = str(e)
try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", headers={"User-Agent":"sprite-art-check"})
    with urllib.request.urlopen(req, timeout=20) as r:
        out["pages"] = str(r.status)
except Exception as e:
    out["pages"] = "ERR " + str(getattr(e, 'code', e))
def count(pat, root):
    n=0
    for dp,dn,fn in os.walk(root):
        for f in fn:
            if f.endswith(pat): n+=1
    return n
base = os.path.expanduser("~/workspace/mochiichao-work")
out["webp"] = count(".webp", base+"/sprite-art")
out["bake_png"] = count(".png", base+"/sprites-bake")
out["rigged_png"] = count(".png", base+"/sprites-bake/rigged")
out["v2_proof"] = len(os.listdir(base+"/sprites-bake/rigged/v2-proof")) if os.path.exists(base+"/sprites-bake/rigged/v2-proof") else -1
for c in ("dorowani","gabu"):
    sv = base+f"/sprites-bake/sheets-v2/{c}"
    rv = base+f"/sprites-bake/renders-v2/{c}"
    out.setdefault("sheets_v2",{})[c]=len(os.listdir(sv)) if os.path.exists(sv) else -1
    out.setdefault("renders_v2",{})[c]=len(os.listdir(rv)) if os.path.exists(rv) else -1
    sr = base+f"/sprites-bake/sheets-rigged/{c}/renders"
    out.setdefault("sheets_rigged_renders",{})[c]=len(os.listdir(sr)) if os.path.exists(sr) else -1
# files modified since 03:16 in sprite-art + sprites-bake
r = subprocess.run(["find", base+"/sprite-art", base+"/sprites-bake","-newermt","2026-11-16 2026-11-16 03:46:00","-type","f"], capture_output=True, text=True)
out["files_modified_since_0346"] = len([l for l in r.stdout.splitlines() if l.strip()])
out["modified_list"] = r.stdout.splitlines()[:10]
# checkpoint mtimes
for f in ("sprite-art/CHECKPOINT-COORDINATOR.md","sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md"):
    p = os.path.join(base,f)
    out["mtime_"+os.path.basename(f)] = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(p))) if os.path.exists(p) else "MISSING"
lp = base+"/sprite-art-lane-log.md"
out["mtime_sprite-art-lane-log.md"] = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(lp))) if os.path.exists(lp) else "MISSING"
# workers
r = subprocess.run(["ps","aux"], capture_output=True, text=True)
out["workers_running"] = sum(1 for l in r.stdout.splitlines() if ("blender" in l.lower() or "bake" in l.lower()) and "grep" not in l and "sprite_art_check" not in l)
out["tmp_runlogs"] = len([f for f in os.listdir("/tmp") if f.startswith("run-log-20261116")])
out["tmp_total"] = len(os.listdir("/tmp"))
out["tmp_pages"] = sorted([f for f in os.listdir("/tmp") if f.startswith("pages-")])[-3:]
out["disk"] = subprocess.run(["df","-h","/home/hatch"], capture_output=True, text=True).stdout.splitlines()[-1]
print(json.dumps(out, indent=1))
with open("sprite-art-check-20261116-0356.json","w") as fh:
    json.dump(out, fh, indent=1)
