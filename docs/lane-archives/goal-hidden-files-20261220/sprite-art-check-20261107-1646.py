#!/usr/bin/env python3
"""Sprite Art show-and-tell check, 2026-11-07 16:46 CST.
Read-only: live main head + open PRs via GitHub API, local bake/render counts,
lane-log and checkpoint mtimes, new files since 15:36. Writes JSON summary.
"""
import json, subprocess, os

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
API = f"https://api.github.com/repos/{REPO}"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
W = "/home/hatch/workspace/mochiichao-work"

def api(path):
    out = subprocess.run(["curl", "-s", API + path], capture_output=True, text=True, timeout=60)
    return json.loads(out.stdout)

def count(d, ext=None):
    try:
        names = os.listdir(d)
    except FileNotFoundError:
        return -1
    if ext:
        names = [n for n in names if n.endswith(ext)]
    return len(names)

main = api("/commits/main")
prs = api("/pulls?state=open&per_page=100")
if not isinstance(prs, list):
    prs = api("/pulls?state=open&per_page=100")
# recent commits for any merge since 15:36
recent = api("/commits?per_page=5&sha=main")

def mtime(p):
    return subprocess.run(["stat", "-c", "%y", p], capture_output=True, text=True).stdout.strip()

new_files = subprocess.run(
    ["find", f"{W}/sprite-art", f"{W}/sprites-bake", "-newermt", "2026-11-07 16:36:00", "-type", "f"],
    capture_output=True, text=True).stdout.strip().splitlines()
new_files = [f for f in new_files if f]

result = {
    "run": "2026-11-07 16:46 CST",
    "main_head": main["sha"],
    "main_head_short": main["sha"][:12],
    "main_last_commit": main["commit"]["message"].splitlines()[0],
    "main_last_commit_date": main["commit"]["committer"]["date"],
    "recent_commits": [c["sha"][:12] + " " + c["commit"]["message"].splitlines()[0][:100] for c in recent] if isinstance(recent, list) else [],
    "open_prs_count": len(prs),
    "open_prs": sorted(p["number"] for p in prs),
    "bake_counts": {
        "v2_proof_files": count(f"{W}/sprites-bake/rigged/v2-proof"),
        "renders_v2_dorowani": count(f"{W}/sprites-bake/rigged/renders-v2/dorowani") if os.path.isdir(f"{W}/sprites-bake/rigged/renders-v2/dorowani") else count(f"{W}/sprites-bake/renders-v2/dorowani"),
        "renders_v2_gabu": count(f"{W}/sprites-bake/rigged/renders-v2/gabu") if os.path.isdir(f"{W}/sprites-bake/rigged/renders-v2/gabu") else count(f"{W}/sprites-bake/renders-v2/gabu"),
        "sheets_v2_dorowani": count(f"{W}/sprites-bake/rigged/sheets-v2/dorowani") if os.path.isdir(f"{W}/sprites-bake/rigged/sheets-v2/dorowani") else count(f"{W}/sprites-bake/sheets-v2/dorowani"),
        "sheets_v2_gabu": count(f"{W}/sprites-bake/rigged/sheets-v2/gabu") if os.path.isdir(f"{W}/sprites-bake/rigged/sheets-v2/gabu") else count(f"{W}/sprites-bake/sheets-v2/gabu"),
        "sheets_rigged_dorowani_renders": count(f"{W}/sprites-bake/sheets-rigged/dorowani/renders"),
        "sheets_rigged_gabu_renders": count(f"{W}/sprites-bake/sheets-rigged/gabu/renders"),
        "sprites_bake_pngs": int(subprocess.run(["bash", "-c", f"find {W}/sprites-bake -name '*.png' | wc -l"], capture_output=True, text=True).stdout.strip()),
    },
    "checkpoint_mtimes": {
        "sprite-art-lane-log.md": mtime(f"{W}/sprite-art-lane-log.md"),
        "CHECKPOINT-COORDINATOR.md": mtime(f"{W}/sprite-art/CHECKPOINT-COORDINATOR.md"),
        "CHECKPOINT-V2-VERIFICATION.md": mtime(f"{W}/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md"),
    },
    "new_files_since_1636": new_files,
}
print(json.dumps(result, indent=2))
with open(f"{HF}/sprite-art-check-20261107-1646.json", "w") as f:
    json.dump(result, f, indent=2)
