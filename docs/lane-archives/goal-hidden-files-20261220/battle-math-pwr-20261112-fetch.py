#!/usr/bin/env python3
"""Fetch from live main the files this task will actually read/edit:
hudCustom.ts (ppTypeLine), battleWiring.ts (buildLegacyMoveTable),
species.ts (Sproutle learnset), battle-math.ts + battle-math.test.ts
(spot-check vs local copies)."""
import base64, json, subprocess, os
HELPER = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read", "--path"]
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
FILES = {
    "battle-main-hudCustom.ts": "src/lib/hudCustom.ts",
    "battle-main-battleWiring.ts": "src/lib/battleWiring.ts",
    "battle-main-species.ts": "src/lib/species.ts",
}
def gh(path):
    r = subprocess.run(HELPER + [path], capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout)
for out_name, path in FILES.items():
    o = gh(f"/repos/{REPO}/contents/{path}?ref=main")
    if "content" not in o:
        print(out_name, "FETCH FAILED", str(o)[:300]); continue
    data = base64.b64decode(o["content"]).decode()
    with open(f"{OUT}/{out_name}", "w") as f:
        f.write(data)
    print(out_name, "sha", o.get("sha"), "bytes", len(data))
