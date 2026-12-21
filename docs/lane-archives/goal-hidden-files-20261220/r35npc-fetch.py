#!/usr/bin/env python3
"""Fetch R3-5 NPC wiring source files from main via GitHub Contents API.
Writes decoded files under r35npc/ (hidden_files). No git objects involved
(local clone blob fetches hit the disk quota)."""
import base64, json, os, subprocess, sys

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HELPER = os.path.expanduser("~/workspace/custom-connectors/custom.github-api/bin/github_api.py")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r35npc")

FILES = [
    "src/world/FullWorldMaps.ts",
    "staging/regions3-5-maps/gen.py",
    "tests/regions3-5-maps.test.ts",
    "tests/regions2-maps.test.ts",
    "tests/storyFlagGate.test.ts",
    "tests/trainer-teams.test.ts",
    "src/lib/species.ts",
    "src/lib/trainerTeams.ts",
    "src/lib/trainers-region3.ts",
    "src/lib/trainers-region4.ts",
    "src/lib/trainers-region5.ts",
    "src/lib/trainers-region2.ts",
    "src/lib/trainer-teams-resolver.ts",
    "src/lib/wiring/dialogue/region3-story.ink",
    "src/lib/wiring/dialogue/region4-story.ink",
    "src/lib/wiring/dialogue/region5-story.ink",
    "src/lib/wiring/dialogue/region2-story.ink",
    "src/lib/doorGate.ts",
    "src/world/WorldEngine.tsx",
    "src/lib/inkStory.ts",
    "src/lib/encounters.ts",
    "src/lib/fieldTechniques.ts",
    "src/lib/wiring/dialogue/region3-dialogue.json",
    "src/lib/wiring/dialogue/region4-dialogue.json",
    "src/lib/wiring/dialogue/region5-dialogue.json",
    "src/lib/wiring/dialogue/region2-dialogue.json",
    "docs/regions3-5-maps-audit-20261113.md",
    "docs/regions2-5-ink-dialogue-20261113.md",
    "docs/trainer-teams-wiring-audit-20261113.md",
    "docs/world-builder/trainer-teams-all-regions.md",
    "staging/regions3-5-maps/regions3-5-maps-checkpoint-20261113.md",
]

def api(path):
    r = subprocess.run(["python3", HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"API failed {path}: {r.stdout} {r.stderr}")
    return json.loads(r.stdout)

def main():
    only = sys.argv[1:]
    todo = [f for f in FILES if not only or f in only]
    for p in todo:
        d = api(f"/repos/{REPO}/contents/{p}?ref=main")
        if "content" not in d:
            print(f"SKIP {p}: {d.get('message')}")
            continue
        data = base64.b64decode(d["content"])
        dest = os.path.join(OUT, p)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(data)
        print(f"OK {p} {len(data)} bytes sha={d.get('sha','')[:12]}")

if __name__ == "__main__":
    main()
