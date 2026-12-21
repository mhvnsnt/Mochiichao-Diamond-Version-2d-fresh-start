#!/usr/bin/env python3
"""Stage 2 Batch 2 selective pull (local staging only).
WH remaining CANDIDATE BVHs + lambada; cape-jones motion BVHs ONLY
(13_26 wave, 18_10 anger, 13_14 laugh) — NEVER baked GLBs.
Metadata via authenticated Contents API; bytes via public download_url.
No clone. Skips >30MB. Cape-jones files land under
staging-cape-jones/ (separate source repo, not western-heart staging)."""
import sys, json, os, time, urllib.request, urllib.parse
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

WH_BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/staging")
CJ_BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/staging-cape-jones")
LIMIT = 30 * 1024 * 1024

WH_FILES = [
    "assets/free-pull-1/cmu-mocap/fighting/17_10.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/143_23.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/143_24.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/135_04.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/135_07.bvh",
    "assets/free-pull-1/cmu-mocap/fighting/135_09.bvh",
    "tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh",
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def meta(repo, path):
    url = "https://api.github.com/repos/" + repo + "/contents/" + urllib.parse.quote(path)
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

def pull(repo, path, base):
    dest = os.path.join(base, path)
    try:
        m = meta(repo, path)
    except Exception as e:
        print(f"FAILED meta {repo}/{path}: {e}", flush=True)
        return {"repo": repo, "path": path, "status": "FAILED", "error": str(e)[:300]}
    if isinstance(m, list):
        print(f"DIR {repo}/{path}: {[x['name'] for x in m]}", flush=True)
        return {"repo": repo, "path": path, "status": "DIR", "entries": [x["name"] for x in m]}
    size = m.get("size", 0)
    if size > LIMIT:
        print(f"SKIPPED >30MB {path} {size}", flush=True)
        return {"repo": repo, "path": path, "status": "SKIPPED_OVERSIZE", "size": size}
    if os.path.exists(dest) and os.path.getsize(dest) == size:
        print(f"OK present {path} {size}", flush=True)
        return {"repo": repo, "path": path, "status": "already-present", "size": size}
    dl = m.get("download_url")
    if not dl:
        print(f"FAILED no download_url {path}", flush=True)
        return {"repo": repo, "path": path, "status": "FAILED", "error": "no download_url"}
    try:
        n = fetch_public(dl, dest)
    except Exception as e:
        print(f"FAILED fetch {path}: {e}", flush=True)
        return {"repo": repo, "path": path, "status": "FAILED", "error": str(e)[:300]}
    print(f"OK {path} {n} (expected {size})", flush=True)
    return {"repo": repo, "path": path, "status": "downloaded" if n == size else "SIZE_MISMATCH",
            "size": size, "got": n}

log = []
# 1. list cape-jones mocap dir first (exact filenames, no guessing)
d = pull("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu", CJ_BASE)
log.append(d)
cj_names = {}
if d.get("status") == "DIR":
    cj_names = {x: x for x in d["entries"]}
    print("CAPE-JONES DIR ENTRIES:", d["entries"], flush=True)
for p in WH_FILES:
    log.append(pull("mhvnsnt/western-heart", p, WH_BASE))
    time.sleep(0.2)
# 2. cape-jones motions: match entries containing 13_26 / 18_10 / 13_14
for want in ("13_26", "18_10", "13_14"):
    hits = [e for e in cj_names if want in e and e.lower().endswith((".bvh", ".fbx", ".c3d"))]
    if not hits:
        print(f"CAPE-JONES {want}: NO MATCH in dir listing", flush=True)
        log.append({"repo": "mhvnsnt/cape-jones", "path": want, "status": "NOT_FOUND_IN_DIR"})
    for h in hits:
        log.append(pull("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu/" + h, CJ_BASE))
        time.sleep(0.2)
with open(os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/pull_batch2_log.json"), "w") as f:
    json.dump({"files": log}, f, indent=1)
print("DONE", flush=True)
