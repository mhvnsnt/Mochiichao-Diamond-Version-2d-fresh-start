#!/usr/bin/env python3
"""Sprite Art show-and-tell check — 2026-11-12 10:16 CST. Compares vs 10:06 baseline."""
import json, subprocess, sys, os
from datetime import datetime, timezone

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "/home/hatch/workspace/mochiichao-work"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"gh {path} failed rc={r.returncode}: {r.stderr[:500]}")
    return json.loads(r.stdout)

def count_files(root, ext):
    n = 0
    for dp, _, fs in os.walk(root):
        n += sum(1 for f in fs if f.lower().endswith(ext))
    return n

def count_dir(d):
    try:
        return len([f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f))])
    except FileNotFoundError:
        return -1

def modified_since(root, since_epoch):
    n = 0
    for dp, _, fs in os.walk(root):
        for f in fs:
            try:
                if os.path.getmtime(os.path.join(dp, f)) >= since_epoch:
                    n += 1
            except OSError:
                pass
    return n

out = {"run": "2026-11-12 10:16 CST"}

main = gh(f"/repos/{REPO}/commits/main")
out["main_sha"] = main["sha"]
out["main_date"] = main["commit"]["committer"]["date"]
out["main_msg"] = main["commit"]["message"].split("\n")[0]

prs = gh(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["open_pr_count"] = len(prs)
out["open_prs"] = sorted(p["number"] for p in prs)
out["open_pr_heads"] = {str(p["number"]): p["head"]["sha"][:7] for p in prs}

for num in (407, 408, 409):
    p = gh(f"/repos/{REPO}/pulls/{num}")
    out[f"pr{num}"] = {"head": p["head"]["sha"][:7], "mergeable": p.get("mergeable"),
                       "mergeable_state": p.get("mergeable_state"),
                       "merged": p.get("merged"), "state": p.get("state")}

out["local_counts"] = {
    "sprite_art_webp": count_files(f"{BASE}/sprite-art", ".webp"),
    "sprites_bake_png": count_files(f"{BASE}/sprites-bake", ".png"),
    "rigged_png": count_files(f"{BASE}/sprites-bake/rigged", ".png"),
    "v2_proof": count_dir(f"{BASE}/sprites-bake/rigged/v2-proof"),
    "dorowani_renders": count_dir(f"{BASE}/sprites-bake/sheets-rigged/dorowani/renders"),
    "gabu_renders": count_dir(f"{BASE}/sprites-bake/sheets-rigged/gabu/renders"),
}
# 08:46 CST = 14:46 UTC
since = datetime(2026, 11, 12, 14, 46, tzinfo=timezone.utc).timestamp()
out["files_modified_since_0846"] = (
    modified_since(f"{BASE}/sprite-art", since) +
    modified_since(f"{BASE}/sprites-bake", since))

r = subprocess.run(["pgrep", "-x", "blender"], capture_output=True, text=True)
out["blender_running"] = bool(r.stdout.strip())

base = json.load(open(f"{HF}/sprite-art-check-20261112-1006.json"))
diff = {}
for k in ("main_sha", "open_pr_count", "open_prs", "open_pr_heads"):
    if out.get(k) != base.get(k):
        diff[k] = {"prev": base.get(k), "now": out.get(k)}
for k in ("pr407", "pr408", "pr409"):
    if out.get(k) != base.get(k):
        diff[k] = {"prev": base.get(k), "now": out.get(k)}
if out["local_counts"] != base["local_counts"]:
    diff["local_counts"] = {"prev": base["local_counts"], "now": out["local_counts"]}
if out["files_modified_since_0846"] != base["files_modified_since_0846"]:
    diff["files_modified_since_0846"] = {"prev": base["files_modified_since_0846"],
                                         "now": out["files_modified_since_0846"]}
if out["blender_running"] != base["blender_running"]:
    diff["blender_running"] = {"prev": base["blender_running"], "now": out["blender_running"]}
out["diff_vs_1006"] = diff
out["verdict"] = ("CHANGED vs 10:06 — see diff" if diff
                  else "nothing changed vs 10:06 baseline; stayed silent per rule")
out["workers_running"] = 0  # subagent.list active=[] verified separately this run

print(json.dumps(out, indent=1, sort_keys=True))
with open("/tmp/sprite-art-check-20261112-1016.json", "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
