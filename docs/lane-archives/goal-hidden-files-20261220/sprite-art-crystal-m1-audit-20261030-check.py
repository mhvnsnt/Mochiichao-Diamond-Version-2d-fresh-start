#!/usr/bin/env python3
"""Sprite-lane Crystal m1 audit, READ-ONLY. Fetches full recursive trees via
GitHub API (surrogate credentials, same pattern as disc_to_repo_batch1.py).
Stops immediately on a 403 rate limit. Saves raw trees + comparison JSON."""
import json, os, sys, urllib.request, urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OUT = os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files")
os.makedirs(OUT, exist_ok=True)

def req(path):
    r = urllib.request.Request("https://api.github.com" + path, method="GET")
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:500]
        print(f"HTTP {e.code} on {path}: {body}")
        if e.code == 403:
            print("RATE LIMIT HARD STOP — no further API calls.")
            sys.exit(2)
        sys.exit(1)

TARGETS = [
    ("fresh-main", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "main"),
    ("crystal-main", "mhvnsnt/Mochiichao-Crystal-Version-2d", "main"),
    ("crystal-playable", "mhvnsnt/Mochiichao-Crystal-Version-2d", "feat/m1-playable-start"),
    ("crystal-dojo1", "mhvnsnt/Mochiichao-Crystal-Version-2d", "feat/m1-dojo1-playthrough"),
    ("crystal-cover", "mhvnsnt/Mochiichao-Crystal-Version-2d", "feat/m1-cover"),
    ("fresh-playable", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "feat/m1-playable-start"),
    ("fresh-dojo1", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "feat/m1-dojo1-playthrough"),
]

trees = {}
for name, repo, ref in TARGETS:
    refinfo = req(f"/repos/{repo}/git/ref/heads/{ref}")
    head = refinfo["object"]["sha"]
    tree = req(f"/repos/{repo}/git/trees/{head}?recursive=1")
    print(f"{name}: head={head} entries={len(tree['tree'])} truncated={tree.get('truncated')}")
    trees[name] = {"head": head, "tree": tree["tree"]}
    with open(os.path.join(OUT, f"sprite-crystal-audit-tree-{name}.json"), "w") as fh:
        json.dump(trees[name], fh)

def blobs(t):
    return {e["path"]: e for e in t["tree"] if e["type"] == "blob"}

base = blobs(trees["fresh-main"])

def sprite_paths(p):
    lp = p.lower()
    return (p.startswith("src/assets/sprites-2d/")
            or p.startswith("sprite-art/")
            or p.startswith("src/assets/sprite-atlases/")
            or "sprite" in lp or "atlas" in lp)

base_sprite = {p: e for p, e in base.items() if sprite_paths(p)}
print(f"\nfresh-main sprite-lane paths: {len(base_sprite)}")
for prefix in ["src/assets/sprites-2d/", "sprite-art/", "src/assets/sprite-atlases/"]:
    n = sum(1 for p in base_sprite if p.startswith(prefix))
    print(f"  {prefix}: {n}")
other = [p for p in base_sprite if not (p.startswith("src/assets/sprites-2d/")
        or p.startswith("sprite-art/") or p.startswith("src/assets/sprite-atlases/"))]
print(f"  other sprite/atlas-containing paths: {len(other)}")
for p in sorted(other):
    print("    ", p)

result = {"heads": {n: t["head"] for n, t in trees.items()},
          "base_sprite_count": len(base_sprite),
          "base_sprite": {p: {"sha": e["sha"], "size": e["size"]} for p, e in base_sprite.items()},
          "targets": {}}
for name in ["crystal-main", "crystal-playable", "crystal-dojo1", "crystal-cover",
             "fresh-playable", "fresh-dojo1"]:
    tb = blobs(trees[name])
    present = mismatch = missing = 0
    miss_list, mm_list = [], []
    for p, e in base_sprite.items():
        t = tb.get(p)
        if t is None:
            missing += 1; miss_list.append(p)
        elif t["sha"] == e["sha"]:
            present += 1
        else:
            mismatch += 1; mm_list.append((p, e["sha"], t["sha"], e["size"], t["size"]))
    total = len(base_sprite)
    result["targets"][name] = {
        "present_sha_match": present, "sha_mismatch": mismatch, "missing": missing,
        "pct_match": round(100 * present / total, 2) if total else 0,
        "missing_paths": miss_list, "mismatches": mm_list}
    print(f"\n{name}: match {present}/{total} = {100*present/total:.2f}%  "
          f"mismatch {mismatch}  missing {missing}")

# Flagged items
print("\n--- flagged: pixiSheet.ts ---")
for name in ["fresh-main", "crystal-main", "crystal-playable", "crystal-dojo1", "crystal-cover"]:
    tb = blobs(trees[name])
    e = tb.get("src/components/game/pixiSheet.ts")
    print(f"  {name}: {'ABSENT' if e is None else e['sha'] + ' size=' + str(e['size'])}")

print("\n--- flagged: dorowani walk/hurt paths on fresh-main ---")
for p in sorted(base_sprite):
    if "dorowani" in p.lower() and ("walk" in p.lower() or "hurt" in p.lower()):
        print("  ", p, base_sprite[p]["sha"][:12], base_sprite[p]["size"])
        for name in ["crystal-main", "crystal-playable", "crystal-dojo1", "crystal-cover"]:
            tb = blobs(trees[name]); t = tb.get(p)
            print(f"      {name}: {'ABSENT' if t is None else ('SHA-MATCH' if t['sha']==base_sprite[p]['sha'] else 'SHA-DIFF '+t['sha'][:12])}")

print("\n--- flagged: gearkid/mechapion back-cut + atlas manifests ---")
for p in sorted(base_sprite):
    lp = p.lower()
    if ("gearkid" in lp or "mechapion" in lp) and ("back" in lp or "atlas" in lp or "manifest" in lp):
        print("  ", p, base_sprite[p]["sha"][:12], base_sprite[p]["size"])
        for name in ["crystal-main", "crystal-playable", "crystal-dojo1", "crystal-cover"]:
            tb = blobs(trees[name]); t = tb.get(p)
            print(f"      {name}: {'ABSENT' if t is None else ('SHA-MATCH' if t['sha']==base_sprite[p]['sha'] else 'SHA-DIFF')}")

with open(os.path.join(OUT, "sprite-crystal-audit-result-20261030.json"), "w") as fh:
    json.dump(result, fh, indent=1)
print("\nsaved result JSON")
