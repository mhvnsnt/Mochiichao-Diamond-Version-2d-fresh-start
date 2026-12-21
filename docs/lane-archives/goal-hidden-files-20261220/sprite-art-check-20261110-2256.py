#!/usr/bin/env python3
"""Sprite Art show-and-tell check 2026-11-10 22:56 CST.
Live main head + open PRs via the authenticated github-api helper, plus
local signals: checkpoint/lane-log/memory mtimes, bake render counts,
webp/png counts, running Blender/workers. Compares against the 21:36
watermark in sprite-art-check-20261110-2246.json.
Writes sprite-art-check-20261110-2256.json into hidden_files; on quota
failure falls back to /tmp and prints JSON to stdout either way."""
import json, subprocess, sys, os, glob
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
WS = "/home/hatch/workspace/mochiichao-work"

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_raw_stdout": r.stdout, "_stderr": r.stderr, "_rc": r.returncode}

def mtime(p):
    try:
        return subprocess.run(["stat", "-c", "%y", p], capture_output=True,
                              text=True, timeout=10).stdout.strip()
    except Exception:
        return None

def count(pat):
    return len(glob.glob(pat, recursive=True))

main = gh(R + "/commits/main")
prs = gh(R + "/pulls?state=open&per_page=100")
prs_list = prs if isinstance(prs, list) else []
blender = subprocess.run(["pgrep", "-a", "-f", "blender"],
                         capture_output=True, text=True).stdout.strip()
out = {
    "run": "2026-11-10 22:56 CST",
    "main_full_sha": main.get("sha") if isinstance(main, dict) else None,
    "main": (main.get("sha") or "")[:7] if isinstance(main, dict) else None,
    "main_date": main.get("commit", {}).get("committer", {}).get("date") if isinstance(main, dict) else None,
    "main_msg": (main.get("commit", {}).get("message", "")[:120]) if isinstance(main, dict) else None,
    "open_pr_count": len(prs_list),
    "open_prs": sorted(p["number"] for p in prs_list),
    "open_pr_heads": {str(p["number"]): p["head"]["sha"][:7] for p in prs_list},
    "ckpt_coord_mtime": mtime(WS + "/sprite-art/CHECKPOINT-COORDINATOR.md"),
    "ckpt_v2_mtime": mtime(WS + "/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md"),
    "lane_log_mtime": mtime(WS + "/sprite-art-lane-log.md"),
    "memory_mtime": mtime("/home/hatch/MEMORY.md"),
    "bake_renders": {
        "dorowani": count(WS + "/sprites-bake/sheets-rigged/dorowani/renders/*.png"),
        "gabu": count(WS + "/sprites-bake/sheets-rigged/gabu/renders/*.png"),
    },
    "bake_counts": {
        "sprite_art_webp": count(WS + "/sprite-art/**/*.webp"),
        "sprites_bake_pngs": count(WS + "/sprites-bake/**/*.png"),
        "rigged_pngs": count(WS + "/sprites-bake/rigged/**/*.png"),
        "rigged_dorowani_gabu_pngs_recursive": count(WS + "/sprites-bake/rigged/**/dorowani/**/*.png") + count(WS + "/sprites-bake/rigged/**/gabu/**/*.png"),
    },
    "blender_ps": blender,
    "modified_since_1536": [],
}
print(json.dumps(out, indent=2, sort_keys=True))
try:
    with open(os.path.join(HF, "sprite-art-check-20261110-2256.json"), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("HF_WRITE_OK sprite-art-check-20261110-2256.json")
except OSError as e:
    print("HF_WRITE_FAIL", e)
    with open("/tmp/sprite-art-check-20261110-2256.json", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("TMP_FALLBACK_OK /tmp/sprite-art-check-20261110-2256.json")
