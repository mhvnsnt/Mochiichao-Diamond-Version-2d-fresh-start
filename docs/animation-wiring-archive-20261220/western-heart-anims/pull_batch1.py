#!/usr/bin/env python3
"""Stage 2 Batch 1 selective pull from mhvnsnt/western-heart (public).
Metadata via authenticated Contents API; bytes via public download_url
(no credential sent to raw host). No clone. Skips >30MB. Restricted files
are never listed here."""
import sys, json, os, time, urllib.request, urllib.error, urllib.parse
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/staging")
LIMIT = 30 * 1024 * 1024

FILES = [
    # 1. clip index / skeleton / bone-map JSONs (CANDIDATE only)
    "anims/show/INDEX.json",
    "anims/show/CLIP-INDEX.json",
    "anims/show/cape-jones/SOURCES.md",
    "moveset-library/animations/UAL-CC0.json",
    "game/assets/anim/oss/community/wired-clips.json",
    "lab/skeleton/canonical_skeleton.json",
    "lab/skeleton/retarget_maps.json",
    "tools/anim-retarget/bone_maps/cmu_to_wh.json",
    "tools/anim-retarget/bone_maps/mixamo_to_wh.json",
    "tools/anim-retarget/bone_maps/cmu_to_scarlett_def.json",
    # 2a. Quaternius CC0
    "assets/free-pull-1/quaternius/animations/UAL1_Standard.fbx",
    "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf",
    "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.bin",
    "assets/free-pull-1/quaternius/animations/LICENSE",
    "assets/free-pull-1/quaternius/gltf-animations/LICENSE",
    # 2b. named CMU fighting BVHs
    "assets/free-pull-1/cmu-mocap/fighting/86_06.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/14_01.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/13_17.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_09.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_05.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_20.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_13.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/135_11.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_07.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/144_26.bvh",
    # 2c. community CMU FBX conversions
    "game/assets/anim/oss/community/144_05.fbx",
    "game/assets/anim/oss/community/144_09.fbx",
    "game/assets/anim/oss/community/144_13.fbx",
    "game/assets/anim/oss/community/144_20.fbx",
    "game/assets/anim/oss/community/144_28.fbx",
    "game/assets/anim/oss/community/86_01.fbx",
    "game/assets/anim/oss/community/86_06.fbx",
    "game/assets/anim/oss/community/88_06.fbx",
    "game/assets/anim/oss/community/90_05.fbx",
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def meta(path):
    url = "https://api.github.com/repos/mhvnsnt/western-heart/contents/" + urllib.parse.quote(path)
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
        return json.loads(r.read().decode())

def fetch_public(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-GitHub-Api"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "wb") as f:
        f.write(data)
    return len(data)

log = []
total = 0
for p in FILES:
    dest = os.path.join(BASE, p)
    try:
        m = meta(p)
    except Exception as e:
        log.append({"path": p, "status": "FAILED", "error": str(e)[:300]})
        print(f"FAILED meta {p}: {e}", flush=True); continue
    size = m.get("size", 0)
    if size > LIMIT:
        log.append({"path": p, "status": "SKIPPED_OVERSIZE", "size": size})
        print(f"SKIPPED >30MB {p} {size}", flush=True); continue
    if os.path.exists(dest) and os.path.getsize(dest) == size:
        log.append({"path": p, "status": "already-present", "size": size})
        total += size; print(f"OK present {p} {size}", flush=True); continue
    dl = m.get("download_url")
    if not dl:
        log.append({"path": p, "status": "FAILED", "error": "no download_url"})
        print(f"FAILED no download_url {p}", flush=True); continue
    try:
        n = fetch_public(dl, dest)
    except Exception as e:
        log.append({"path": p, "status": "FAILED", "error": str(e)[:300]})
        print(f"FAILED fetch {p}: {e}", flush=True); continue
    if n != size:
        log.append({"path": p, "status": "SIZE_MISMATCH", "expected": size, "got": n})
        print(f"WARN size mismatch {p} expected {size} got {n}", flush=True)
    else:
        log.append({"path": p, "status": "downloaded", "size": size})
    total += n
    print(f"OK {p} {n}", flush=True)
    time.sleep(0.2)

with open(os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/pull_batch1_log.json"), "w") as f:
    json.dump({"files": log, "total_bytes_counted": total}, f, indent=1)
print(f"DONE pulled/present={sum(1 for x in log if x['status'] in ('downloaded','already-present'))} failed={sum(1 for x in log if x['status']=='FAILED')} skipped={sum(1 for x in log if x['status']=='SKIPPED_OVERSIZE')} total_bytes={total}")
