#!/usr/bin/env python3
"""Step 2 re-verification for Crystal Train #16 port (read-only).

Fetches live heads, open PR status, and recursive trees for Crystal targets
+ fresh-start main, then recomputes the 24-file gap per target.
"""
import json
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OUTDIR = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"

CRYSTAL = "https://api.github.com/repos/mhvnsnt/Mochiichao-Crystal-Version-2d"
FRESH = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

CREATURES = ["chromejaww", "cragarm", "dorowani", "duskfiend", "finblade", "gabu",
             "gearkid", "mechapion", "quakehound", "razorgater", "reaperdile",
             "shellguard", "sproutle", "stormtalon", "wispkin"]
PATHS = []
for c in CREATURES:
    PATHS.append(f"src/assets/sprite-atlases/{c}/{c}.manifest.locked.json")
PATHS += [
    "src/assets/sprites/gearkid/gearkid-back-cut.png",
    "src/assets/sprites/gearkid/gearkid.manifest.json",
    "src/assets/sprites/mechapion/mechapion-back-cut.png",
    "src/assets/sprites/mechapion/mechapion.manifest.json",
    "src/assets/sprites/dorowani/dorowani.manifest.json",
    "src/assets/sprites/gabu/gabu.manifest.json",
    "src/lib/spriteSheets.ts",
    "src/lib/spriteSheets.test.ts",
    "src/lib/backSpriteGate.test.ts",
]
assert len(PATHS) == 24, len(PATHS)


def req(base, method, path):
    r = urllib.request.Request(base + path, method=method)
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(r) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:500]
        return e.code, {"error": body}


def main():
    out = {"paths": PATHS, "refs": {}, "prs": {}, "trees": {}, "gap": {}}
    # refs
    for repo_base, repo_name, branches in [
        (CRYSTAL, "crystal", ["main", "feat/m1-playable-start", "feat/m1-dojo1-playthrough", "feat/m1-cover"]),
        (FRESH, "fresh", ["main"]),
    ]:
        for b in branches:
            status, data = req(repo_base, "GET", f"/git/ref/heads/{b}")
            key = f"{repo_name}:{b}"
            if status == 200:
                out["refs"][key] = data["object"]["sha"]
                print(key, "->", data["object"]["sha"])
            else:
                out["refs"][key] = {"status": status, "data": data}
                print(key, "ERROR", status, data)
    # PRs 126, 129, 141 on Crystal
    for n in [126, 129, 141]:
        status, data = req(CRYSTAL, "GET", f"/pulls/{n}")
        if status == 200:
            out["prs"][str(n)] = {
                "state": data["state"], "title": data["title"],
                "head": data["head"]["ref"], "head_sha": data["head"]["sha"],
                "base": data["base"]["ref"], "mergeable": data.get("mergeable"),
                "mergeable_state": data.get("mergeable_state"),
                "merged": data.get("merged"), "merged_at": data.get("merged_at"),
                "html_url": data["html_url"],
            }
            print(f"PR #{n}:", data["state"], "|", data["title"], "| head",
                  data["head"]["ref"], data["head"]["sha"][:8], "| base",
                  data["base"]["ref"], "| mergeable", data.get("mergeable"),
                  "| merged", data.get("merged"))
        else:
            out["prs"][str(n)] = {"status": status, "data": data}
            print(f"PR #{n} ERROR", status, data)
    # open PR list on Crystal (duplicate check)
    status, data = req(CRYSTAL, "GET", "/pulls?state=open&per_page=100")
    if status == 200:
        out["open_prs"] = [{"number": p["number"], "title": p["title"],
                            "head": p["head"]["ref"], "base": p["base"]["ref"],
                            "state": p["state"]} for p in data]
        print(f"open PRs on Crystal: {len(data)}")
        for p in data:
            print("  #", p["number"], p["head"]["ref"], "->", p["base"]["ref"], "|", p["title"][:100])
    else:
        out["open_prs"] = {"status": status, "data": data}
        print("open PR list ERROR", status, data)
    # trees
    targets = [
        ("crystal:main", CRYSTAL, out["refs"].get("crystal:main")),
        ("crystal:feat/m1-playable-start", CRYSTAL, out["refs"].get("crystal:feat/m1-playable-start")),
        ("crystal:feat/m1-dojo1-playthrough", CRYSTAL, out["refs"].get("crystal:feat/m1-dojo1-playthrough")),
        ("crystal:feat/m1-cover", CRYSTAL, out["refs"].get("crystal:feat/m1-cover")),
        ("fresh:main", FRESH, out["refs"].get("fresh:main")),
    ]
    maps = {}
    for name, base, sha in targets:
        if not isinstance(sha, str):
            print(name, "SKIP tree (no sha)")
            continue
        status, data = req(base, "GET", f"/git/trees/{sha}?recursive=1")
        if status != 200:
            print(name, "TREE ERROR", status, data)
            out["trees"][name] = {"status": status, "data": data}
            continue
        m = {}
        for e in data.get("tree", []):
            if e["type"] == "blob":
                m[e["path"]] = {"sha": e["sha"], "size": e["size"]}
        maps[name] = m
        out["trees"][name] = {"head": sha, "entries": len(data.get("tree", [])),
                              "blobs": len(m), "truncated": data.get("truncated")}
        print(name, "tree entries", len(data.get("tree", [])), "blobs", len(m),
              "truncated", data.get("truncated"))
    fresh = maps.get("fresh:main", {})
    for name in ["crystal:main", "crystal:feat/m1-playable-start",
                 "crystal:feat/m1-dojo1-playthrough", "crystal:feat/m1-cover"]:
        m = maps.get(name)
        if m is None:
            out["gap"][name] = {"error": "no tree"}
            continue
        gap = {"missing": [], "mismatch": [], "match": []}
        for p in PATHS:
            f = fresh.get(p)
            t = m.get(p)
            if f is None:
                gap.setdefault("fresh_missing", []).append(p)
            elif t is None:
                gap["missing"].append({"path": p, "fresh_sha": f["sha"], "fresh_size": f["size"]})
            elif t["sha"] != f["sha"]:
                gap["mismatch"].append({"path": p, "fresh_sha": f["sha"], "fresh_size": f["size"],
                                        "target_sha": t["sha"], "target_size": t["size"]})
            else:
                gap["match"].append(p)
        out["gap"][name] = gap
        print(name, "missing", len(gap["missing"]), "mismatch", len(gap["mismatch"]),
              "match", len(gap["match"]), "fresh_missing", len(gap.get("fresh_missing", [])))
        for g in gap["missing"]:
            print("   MISSING:", g["path"])
        for g in gap["mismatch"]:
            print("   DIFF:", g["path"], "fresh", g["fresh_sha"][:7], g["fresh_size"],
                  "target", g["target_sha"][:7], g["target_size"])
    with open(f"{OUTDIR}/sprite-crystal-port-recheck-20261031.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote sprite-crystal-port-recheck-20261031.json")


if __name__ == "__main__":
    main()
