#!/usr/bin/env python3
"""Verify the prepared worldBattleCore.test.ts vs live main at cdce0625.
Fetches main's copy via Contents API, diffs vs the clone copy, prints
added/removed line counts and the main blob sha."""
import base64, difflib, json, subprocess, sys

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
SHA = "cdce0625b77e4e0c1c472f0a26b1a19ccc174f60"
PATH = "src/lib/worldBattleCore.test.ts"
CLONE = "/home/hatch/workspace/mochiichao-work/battle-math-pwr-clone/src/lib/worldBattleCore.test.ts"

r = subprocess.run(
    ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py",
     "read", "--path", f"/repos/{REPO}/contents/{PATH}?ref={SHA}"],
    capture_output=True, text=True, timeout=180)
o = json.loads(r.stdout)
if "content" not in o:
    print("FETCH FAILED", str(o)[:400]); sys.exit(1)
main_text = base64.b64decode(o["content"]).decode()
with open(CLONE) as f:
    new_text = f.read()
main_lines = main_text.splitlines()
new_lines = new_text.splitlines()
diff = list(difflib.unified_diff(main_lines, new_lines, lineterm=""))
added = sum(1 for l in diff if l.startswith("+") and not l.startswith("+++"))
removed = sum(1 for l in diff if l.startswith("-") and not l.startswith("---"))
print("main blob sha:", o.get("sha"), "main bytes:", len(main_text), "main lines:", len(main_lines))
print("clone lines:", len(new_lines))
print("added:", added, "removed:", removed)
print("new describe present:", "live wild encounter" in new_text)
# sanity: every removed line must be none; show first 5 diff hunks headers only
print("diff lines:", len(diff))
json.dump({"main_blob_sha": o.get("sha"), "main_lines": len(main_lines),
           "new_lines": len(new_lines), "added": added, "removed": removed},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/battle-math-pwr-20261112-diff.json", "w"), indent=2)
