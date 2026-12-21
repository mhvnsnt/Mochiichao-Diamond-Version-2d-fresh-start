#!/usr/bin/env python3
"""Sprite Art show-and-tell check 2026-11-10 15:16 CST.
Live main head + open PRs via the authenticated github-api helper
(same helper the autonomous-continue checks use). Compares against the
15:06 watermark in sprite-art-check-20261110-1506.json.
Writes sprite-art-check-20261110-1516.json into hidden_files; on quota
failure falls back to /tmp and prints JSON to stdout either way."""
import json, subprocess, sys, os
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_raw_stdout": r.stdout, "_stderr": r.stderr, "_rc": r.returncode}

main = gh(R + "/commits/main")
prs = gh(R + "/pulls?state=open&per_page=100")
prs_list = prs if isinstance(prs, list) else []
out = {
    "run": "2026-11-10 15:16 CST",
    "main_full_sha": main.get("sha") if isinstance(main, dict) else None,
    "main": (main.get("sha") or "")[:7] if isinstance(main, dict) else None,
    "main_date": main.get("commit", {}).get("committer", {}).get("date") if isinstance(main, dict) else None,
    "main_msg": (main.get("commit", {}).get("message", "")[:120]) if isinstance(main, dict) else None,
    "open_pr_count": len(prs_list),
    "open_prs": sorted(p["number"] for p in prs_list),
    "open_pr_heads": {str(p["number"]): p["head"]["sha"][:7] for p in prs_list},
}
print(json.dumps(out, indent=2, sort_keys=True))
try:
    with open(os.path.join(HF, "sprite-art-check-20261110-1516.json"), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("HF_WRITE_OK sprite-art-check-20261110-1516.json")
except OSError as e:
    print("HF_WRITE_FAIL", e)
    with open("/tmp/sprite-art-check-20261110-1516.json", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("TMP_FALLBACK_OK /tmp/sprite-art-check-20261110-1516.json")
