#!/usr/bin/env python3
"""Stage 2 Batch 5 long-tail pull (local staging only).
Cape-jones motion BVHs ONLY from mhvnsnt/cape-jones
3d-assets/animation/mocap-cmu/ — NEVER baked GLBs, NEVER any other
cape-jones file type. Lists the mocap-cmu dir first (exact filenames,
no guessing), then pulls ONLY .bvh matches for the still-missing
INDEX slots: idle 140_06/140_07, walk 02_01/07_01, run 02_03,
sit_idle 13_05, sit_stand 13_01/13_29, talk_gesture 18_08,
drink 13_09, sit_couch 113_15 (INDEX names it as mocap-sit/113_15.fbx;
a BVH-only rule means an FBX match is NOT pulled — recorded instead).
Also lists mocap-sit/ (metadata only) as evidence for 113_15.
Skips >30MB. No clone, no push."""
import sys, json, os, time, urllib.request, urllib.parse
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

CJ_BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/staging-cape-jones")
LIMIT = 30 * 1024 * 1024
REPO = "mhvnsnt/cape-jones"
WANTS = ["02_01", "07_01", "02_03", "140_06", "140_07", "13_05", "13_01", "13_29", "18_08", "13_09", "113_15"]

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

def pull(path, base):
    dest = os.path.join(base, path)
    try:
        m = meta(REPO, path)
    except Exception as e:
        print(f"FAILED meta {path}: {e}", flush=True)
        return {"repo": REPO, "path": path, "status": "FAILED", "error": str(e)[:300]}
    if isinstance(m, list):
        names = [x["name"] for x in m]
        print(f"DIR {path}: {names}", flush=True)
        return {"repo": REPO, "path": path, "status": "DIR", "entries": names,
                "entries_full": [{"name": x["name"], "size": x.get("size"), "type": x.get("type")} for x in m]}
    size = m.get("size", 0)
    if size > LIMIT:
        print(f"SKIPPED >30MB {path} {size}", flush=True)
        return {"repo": REPO, "path": path, "status": "SKIPPED_OVERSIZE", "size": size}
    if os.path.exists(dest) and os.path.getsize(dest) == size:
        print(f"OK present {path} {size}", flush=True)
        return {"repo": REPO, "path": path, "status": "already-present", "size": size}
    dl = m.get("download_url")
    if not dl:
        print(f"FAILED no download_url {path}", flush=True)
        return {"repo": REPO, "path": path, "status": "FAILED", "error": "no download_url"}
    try:
        n = fetch_public(dl, dest)
    except Exception as e:
        print(f"FAILED fetch {path}: {e}", flush=True)
        return {"repo": REPO, "path": path, "status": "FAILED", "error": str(e)[:300]}
    print(f"OK {path} {n} (expected {size})", flush=True)
    return {"repo": REPO, "path": path, "status": "downloaded" if n == size else "SIZE_MISMATCH",
            "size": size, "got": n}

log = []
d = pull("3d-assets/animation/mocap-cmu", CJ_BASE)
log.append(d)
entries = d.get("entries", []) if d.get("status") == "DIR" else []
# mocap-sit evidence listing (metadata only, no download from it unless a BVH appears)
try:
    d2 = pull("3d-assets/animation/mocap-sit", CJ_BASE)
    log.append(d2)
except Exception as e:
    print(f"mocap-sit listing failed: {e}", flush=True)
    log.append({"repo": REPO, "path": "3d-assets/animation/mocap-sit", "status": "LIST_FAILED", "error": str(e)[:300]})
for want in WANTS:
    bvh_hits = [e for e in entries if want in e and e.lower().endswith(".bvh")]
    other_hits = [e for e in entries if want in e and not e.lower().endswith(".bvh")]
    if not bvh_hits:
        print(f"CAPE-JONES {want}: NO .bvh match in mocap-cmu listing; non-BVH matches: {other_hits}", flush=True)
        log.append({"repo": REPO, "path": want, "status": "NOT_FOUND_BVH_IN_DIR", "non_bvh_matches": other_hits})
    for h in bvh_hits:
        log.append(pull("3d-assets/animation/mocap-cmu/" + h, CJ_BASE))
        time.sleep(0.2)
with open(os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/pull_batch5_log.json"), "w") as f:
    json.dump({"files": log}, f, indent=1)
print("DONE", flush=True)
