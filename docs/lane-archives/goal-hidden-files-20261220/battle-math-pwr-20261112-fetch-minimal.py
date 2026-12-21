#!/usr/bin/env python3
"""Fetch the minimal file set for a targeted vitest run of
src/lib/worldBattleCore.test.ts from main at a pinned SHA, via the
Contents API (same credential pattern as the other scripts here).
Writes into ~/workspace/mochiichao-work/battle-math-pwr-clone.
Prints each file's blob sha + bytes so the run can verify vs main.
"""
import base64, json, os, subprocess, sys

HELPER = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read", "--path"]
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
SHA = "cdce0625b77e4e0c1c472f0a26b1a19ccc174f60"
DEST = "/home/hatch/workspace/mochiichao-work/battle-math-pwr-clone"

FILES = [
    "package.json",
    "package-lock.json",
    "tsconfig.json",
    "vite.config.ts",
    "src/lib/worldBattleCore.ts",
    "src/lib/worldBattleCore.test.ts",
    "src/lib/battle-math.ts",
    "src/lib/moves.ts",
    "src/lib/species.ts",
    "src/lib/engine.ts",
    "src/lib/learnsets-loader.ts",
    "src/lib/evolution-hook.ts",
    "src/lib/battlePayoff.ts",
    "src/lib/individual.ts",
    "src/lib/types.ts",
    "src/lib/generated/mochiichao_moves_catalogue.ts",
    "src/lib/generated/fullpool_moves_catalogue.ts",
    "src/lib/generated/mochiichao_learnsets.json",
    "src/world/WorldEngine.tsx",
    "src/store/gameStore.ts",
]

def gh(path):
    r = subprocess.run(HELPER + [path], capture_output=True, text=True, timeout=180)
    return json.loads(r.stdout)

manifest = {}
for path in FILES:
    o = gh(f"/repos/{REPO}/contents/{path}?ref={SHA}")
    if "content" not in o:
        print("FAILED", path, str(o)[:300])
        continue
    data = base64.b64decode(o["content"])
    full = os.path.join(DEST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as f:
        f.write(data)
    manifest[path] = {"sha": o.get("sha"), "bytes": len(data)}
    print("ok", path, o.get("sha"), len(data))

with open(os.path.join(DEST, "FETCH-MANIFEST.json"), "w") as f:
    json.dump({"head": SHA, "files": manifest}, f, indent=2)
print("files fetched:", len(manifest), "of", len(FILES))
