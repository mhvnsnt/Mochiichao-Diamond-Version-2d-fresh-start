#!/usr/bin/env python3
"""Sprite Art lane snapshot check — 2026-11-15 16:56 CST run."""
import json, subprocess, sys, os

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"/repos/{REPO}"

def gh(path, timeout=90):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(f"GET {path} failed: {r.stdout} {r.stderr}")
    return json.loads(r.stdout)

out = {"run": "2026-11-15 16:56 CST"}
main = gh(f"{BASE}/commits/main")
out["main_head"] = main["sha"]
out["main_message"] = main["commit"]["message"].split("\n")[0]
out["main_date"] = main["commit"]["committer"]["date"]
commits = gh(f"{BASE}/commits?per_page=5&sha=main")
out["recent_commits"] = [{"sha": c["sha"][:12], "date": c["commit"]["committer"]["date"],
                          "msg": c["commit"]["message"].split("\n")[0]} for c in commits]
pulls = gh(f"{BASE}/pulls?state=open&per_page=100")
out["open_pulls"] = sorted([p["number"] for p in pulls])
out["open_pulls_count"] = len(pulls)
tree = gh(f"{BASE}/git/trees/main?recursive=1", timeout=280)
items = tree.get("tree", [])
out["tree_count"] = len(items)
out["tree_truncated"] = tree.get("truncated", False)
sprite_paths = [i for i in items if "sprite" in i["path"].lower()]
out["sprite_paths_count"] = len(sprite_paths)
out["sprite_paths_count_cs"] = len([i for i in items if "sprite" in i["path"]])
out["sprite_paths_filter"] = "case-insensitive 'sprite' substring over full recursive tree"
out["api_sync_33_lock"] = os.path.exists(os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/api-sync-33.lock"))

base = os.path.expanduser("~/workspace/mochiichao-work")
def findcount(pat):
    r = subprocess.run(["bash", "-c", f"find {pat} -type f | wc -l"],
                       capture_output=True, text=True)
    return int(r.stdout.strip())
out["local"] = {
    "webp": findcount(base + "/sprite-art -name '*.webp'"),
    "bake_png": findcount(base + "/sprites-bake -name '*.png'"),
    "rigged_png": findcount(base + "/sprites-bake/rigged -name '*.png'"),
    "v2_proof": findcount(base + "/sprites-bake/rigged/v2-proof -type f"),
    "sheets_v2_dorowani": len(os.listdir(base + "/sprites-bake/sheets-v2/dorowani")),
    "sheets_v2_gabu": len(os.listdir(base + "/sprites-bake/sheets-v2/gabu")),
    "renders_v2_dorowani": findcount(base + "/sprites-bake/renders-v2/dorowani -name '*.png'"),
    "renders_v2_gabu": findcount(base + "/sprites-bake/renders-v2/gabu -name '*.png'"),
    "dorowani_renders": findcount(base + "/sprites-bake/sheets-rigged/dorowani/renders -name '*.png'"),
    "gabu_renders": findcount(base + "/sprites-bake/sheets-rigged/gabu/renders -name '*.png'"),
}
r = subprocess.run(["bash", "-c",
    f"find {base}/sprites-bake {base}/sprite-art -type f -newermt '2026-11-15 22:46:00 UTC' | head -20"],
    capture_output=True, text=True)
out["files_modified_since_1606"] = r.stdout.strip().split("\n") if r.stdout.strip() else []
for label, p in {
    "lane_log": base + "/sprite-art-lane-log.md",
    "ckpt_v2": base + "/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md",
    "ckpt_coord": base + "/sprite-art/CHECKPOINT-COORDINATOR.md",
}.items():
    out[label + "_mtime"] = subprocess.check_output(
        ["stat", "-c", "%y", p], text=True).strip()
ps = subprocess.run(["bash", "-c", "ps aux | grep -i blender | grep -v grep | wc -l"],
                    capture_output=True, text=True)
out["blender_running"] = int(ps.stdout.strip()) > 0
d = subprocess.run(["df", "-h", "/home/hatch"], capture_output=True, text=True)
out["disk"] = d.stdout.strip().split("\n")[-1]
print(json.dumps(out, indent=2))
