#!/usr/bin/env python3
"""Stage 1 inventory walk of mhvnsnt/western-heart via Contents API. No clones, no GLB downloads."""
import sys, json, time, urllib.request, urllib.error, os
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

OUT = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/wh-walk.json")

def get_json(url):
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8")), resp.headers
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} for {url}: {body[:500]}")

ANIM_DIR_HINTS = ["anim", "char", "fighter", "move", "attack", "rig", "skeleton", "bone",
                  "motion", "clip", "pose", "blend", "skeletal", "mesh", "model", "show"]
ANIM_EXTS = (".glb", ".gltf", ".fbx", ".blend", ".bvh", ".anim")
INDEX_NAMES = ("index", "clip-index", "manifest", "catalog", "registry")

def is_anim_relevant(path, typ, name):
    pl = path.lower()
    if any(h in pl for h in ANIM_DIR_HINTS):
        return True
    if name.lower().endswith(ANIM_EXTS):
        return True
    if name.lower().endswith(".json") and any(k in name.lower() for k in INDEX_NAMES):
        return True
    if name.lower().endswith((".yml", ".yaml")) and ".github" in pl:
        return True
    return False

def main():
    entries = []   # every animation-relevant file entry
    dirs_seen = []
    errors = []
    queue = [""]
    visited = set()
    top_level = None
    # BFS; Contents API caps at 1000 entries per dir listing
    while queue:
        path = queue.pop(0)
        if path in visited:
            continue
        visited.add(path)
        url = f"https://api.github.com/repos/mhvnsnt/western-heart/contents/{path}" if path else "https://api.github.com/repos/mhvnsnt/western-heart/contents"
        try:
            data, headers = get_json(url)
        except Exception as e:
            errors.append({"path": path, "error": str(e)})
            print(f"ERROR {path}: {e}", flush=True)
            continue
        if isinstance(data, dict):  # single file
            entries.append({"path": data.get("path"), "type": data.get("type"), "size": data.get("size"), "name": data.get("name")})
            continue
        if path == "":
            top_level = [(d["name"], d["type"]) for d in data]
            print(f"ROOT: {len(data)} entries", flush=True)
        dirs_seen.append({"path": path or "(root)", "count": len(data)})
        for item in data:
            if item["type"] == "dir":
                queue.append(item["path"])
            elif item["type"] == "file":
                if is_anim_relevant(item["path"], item["type"], item["name"]):
                    entries.append({"path": item["path"], "type": item["type"], "size": item.get("size"), "name": item["name"]})
        print(f"listed {path or '(root)'}: {len(data)} entries, queue={len(queue)}, anim_so_far={len(entries)}", flush=True)
        # checkpoint
        with open(OUT, "w") as f:
            json.dump({"top_level": top_level, "dirs_seen": dirs_seen, "entries": entries, "errors": errors}, f, indent=1)
        time.sleep(0.15)
    print(f"DONE dirs={len(dirs_seen)} anim_entries={len(entries)} errors={len(errors)}")

if __name__ == "__main__":
    main()
