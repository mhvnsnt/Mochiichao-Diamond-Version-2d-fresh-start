#!/usr/bin/env python3
"""Targeted sweep of remaining animation-relevant western-heart subtrees (quoted URLs).
Records only animation-significant files: glb/gltf/fbx/bvh/blend/json-index/skeleton/bonemap,
plus full listings (names+sizes) for small tool dirs. Merges with wh-walk.json data."""
import sys, json, time, urllib.request, urllib.error, os
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

BASE = "https://api.github.com/repos/mhvnsnt/western-heart/contents/"
OUT = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/wh-targeted.json")

def get(path):
    url = BASE + "/".join(quote(p) for p in path.split("/")) if path else BASE.rstrip("/")
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} for {path}: {e.read().decode('utf-8', errors='replace')[:300]}")

SIG_EXTS = (".glb", ".gltf", ".fbx", ".bvh", ".blend", ".npy", ".npz", ".motbin")
SIG_JSON = ("index", "clip-index", "manifest", "skeleton", "bonemap", "bone_map", "retarget", "bank", "classification", "reactions")

def significant(name):
    nl = name.lower()
    if nl.endswith(SIG_EXTS):
        return True
    if nl.endswith(".json") and any(k in nl for k in SIG_JSON):
        return True
    if nl.endswith((".py", ".js", ".mjs", ".yml", ".yaml")):
        return True
    return False

# (root, mode) mode: 'sig' = recurse fully, record significant only; 'full' = record everything
ROOTS = [
    ("tools/anim", "full"), ("tools/anim-retarget", "full"), ("tools/auto_rig", "full"),
    ("tools/unirig", "full"), ("tools/retarget", "full"), ("tools/gltfpack", "full"),
    ("tools/asset-pipeline", "full"), ("tools/dxmmii-poser", "sig"),
    ("teardown/tekken3/animations", "full"), ("teardown/wwf-no-mercy/animations", "full"),
    ("teardown/wmxix/animations", "full"), ("teardown/urban-reign/animations", "full"),
    ("teardown/tekken6/models", "sig"), ("teardown/wwf-no-mercy/re-docs/assets/3d Assets", "sig"),
    ("moveset-library", "sig"), ("lab", "full"),
    ("game/assets/models", "sig"), ("game/assets/movesets", "sig"),
    ("docs/anim", "full"), ("assets/poses", "full"),
    ("customization/templates", "sig"),
]

def main():
    entries, dirs_seen, errors = [], [], []
    for root, mode in ROOTS:
        queue, visited = [root], set()
        while queue:
            path = queue.pop(0)
            if path in visited:
                continue
            visited.add(path)
            try:
                data = get(path)
            except Exception as e:
                errors.append({"path": path, "error": str(e)})
                print(f"ERROR {path}: {e}", flush=True)
                continue
            if isinstance(data, dict):
                if mode == "full" or significant(data.get("name", "")):
                    entries.append({"path": data.get("path"), "size": data.get("size"), "name": data.get("name")})
                continue
            dirs_seen.append({"path": path, "count": len(data)})
            for item in data:
                if item["type"] == "dir":
                    queue.append(item["path"])
                elif mode == "full" or significant(item["name"]):
                    entries.append({"path": item["path"], "size": item.get("size"), "name": item["name"]})
            print(f"listed {path}: {len(data)} entries", flush=True)
            time.sleep(0.1)
        print(f"ROOT DONE {root}: total entries so far {len(entries)}", flush=True)
    # Roster: list roster/ + each char dir (1 level), recurse only into intake/rig/anim/motion subdirs, sig files only
    try:
        chars = get("roster")
        for ch in chars:
            if ch["type"] != "dir":
                continue
            try:
                sub = get(ch["path"])
            except Exception as e:
                errors.append({"path": ch["path"], "error": str(e)})
                continue
            for item in sub:
                if item["type"] == "file" and significant(item["name"]):
                    entries.append({"path": item["path"], "size": item.get("size"), "name": item["name"]})
                elif item["type"] == "dir" and any(k in item["name"].lower() for k in ("intake", "rig", "anim", "motion")):
                    q, vis = [item["path"]], set()
                    while q:
                        p = q.pop(0)
                        if p in vis:
                            continue
                        vis.add(p)
                        try:
                            dd = get(p)
                        except Exception as e:
                            errors.append({"path": p, "error": str(e)})
                            continue
                        if isinstance(dd, dict):
                            continue
                        dirs_seen.append({"path": p, "count": len(dd)})
                        for it in dd:
                            if it["type"] == "dir":
                                q.append(it["path"])
                            elif significant(it["name"]):
                                entries.append({"path": it["path"], "size": it.get("size"), "name": it["name"]})
                        time.sleep(0.1)
            print(f"roster char {ch['name']} done", flush=True)
            time.sleep(0.1)
    except Exception as e:
        errors.append({"path": "roster", "error": str(e)})
    with open(OUT, "w") as f:
        json.dump({"dirs_seen": dirs_seen, "entries": entries, "errors": errors}, f, indent=1)
    print(f"DONE dirs={len(dirs_seen)} entries={len(entries)} errors={errors}")

if __name__ == "__main__":
    main()
