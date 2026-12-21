#!/usr/bin/env python3
"""Batch animw0427 GUARD check run: 6 dirs via custom.github-api Contents API + main head + open PRs.
Fresh re-run, animw-0427 scheduled run. Single attempt per dir; saves fresh
record and diffs vs batch2762_run0425 baseline on name/sha/size/type (entry level, not md5)."""
import json, subprocess

DIRS = [
    ("mhvnsnt", "western-heart", "anims/show/cape-jones"),
    ("mhvnsnt", "western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt", "western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt", "cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt", "cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt", "AshLane-prototype", "public/motion/ual"),
]
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
OUT = HF + "/wh_batchanimw0427_land_fresh_upstream.json"
PREV = HF + "/wh_batch2762_run0425_fresh_upstream.json"
HEAD_OUT = HF + "/wh_batchanimw0427_head_prs.json"

def gh(path):
    r = subprocess.run(["python3", HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return {"error": (r.stdout.strip() or r.stderr.strip())[:300]}
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "non-JSON response: " + r.stdout[:200]}

def contents(owner, repo, path):
    data = gh(f"/repos/{owner}/{repo}/contents/{path}")
    if isinstance(data, dict) and "error" in data:
        return {"error": str(data)}
    return [{"name": e.get("name"), "sha": e.get("sha"),
             "size": e.get("size"), "type": e.get("type")} for e in data]

result = {}
errors = []
for owner, repo, path in DIRS:
    key = f"{owner}/{repo}/{path}"
    entries = contents(owner, repo, path)
    if isinstance(entries, dict) and "error" in entries:
        errors.append((key, entries["error"]))
        result[key] = []
    else:
        result[key] = sorted(entries, key=lambda e: e["name"])
    print(f"{key}: {len(result[key])} entries" + ("  ERROR: " + entries["error"] if isinstance(entries, dict) else ""))

with open(OUT, "w") as f:
    json.dump(result, f, indent=2, sort_keys=True)
print("saved:", OUT)

prev = json.load(open(PREV))
diffs = []
for key in sorted(set(result) | set(prev)):
    a, b = result.get(key), prev.get(key)
    if a != b:
        diffs.append(key)
        sa = {e["name"]: e for e in (a or [])}
        sb = {e["name"]: e for e in (b or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: batch2762_run0425={sb.get(n)} animw0427={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs batch2762_run0425")
else:
    print("DIRS WITH DIFFS:", diffs)
print("ERRORS:", errors if errors else "none")

# Main head + open PRs (western-heart only, same repo the batch2762_run0425 baseline used)
branch = gh("/repos/mhvnsnt/western-heart/branches/main")
pulls = gh("/repos/mhvnsnt/western-heart/pulls?state=open&per_page=100")
head_info = {}
if isinstance(branch, dict) and "commit" in branch:
    c = branch["commit"]
    head_info["head_sha"] = c.get("sha")
    head_info["head_message"] = c.get("commit", {}).get("message")
    head_info["head_date"] = c.get("commit", {}).get("committer", {}).get("date")
else:
    head_info["head_error"] = str(branch)[:300]
if isinstance(pulls, list):
    head_info["open_prs"] = sorted(p["number"] for p in pulls)
    head_info["open_pr_count"] = len(pulls)
else:
    head_info["prs_error"] = str(pulls)[:300]
with open(HEAD_OUT, "w") as f:
    json.dump(head_info, f, indent=2, sort_keys=True)
print("HEAD:", json.dumps(head_info, indent=2))
print("saved:", HEAD_OUT)
