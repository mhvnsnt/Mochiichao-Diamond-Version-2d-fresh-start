"""Batch 2529 IDLE re-run + land (adapted from the 2528 WALK land script).

Gate: parent probes 0750a/b + 0751a/b FULL-OK ~07:50-07:51 CST + 5,500 B bulk write rc=0,
md5 aea4136523edd9484b1cd6bf5f95a022; boot Nov 20 13:40:44 UTC (btime
1795182044, reboot #41) cleared collapse event 46. /tmp wiped by reboot #41,
so this is a FRESH re-verification from sources, not a copy-back of the
destroyed event-46 check-only summary (whose numbers are leads only).
Expected upstream counts 13/16/11/15/2/5, per-entry identical to BOTH baselines:
1498 (md5 624099ff) and 2533 (md5 81dbbd3c). If upstream entries changed, do NOT land.
Eye-check: previews/idle.png judged visually firsthand; must unambiguously show IDLE.
Retry a failed dir once (transient GitHub API 404 flakes seen on mocap-sit in event 46).
"""
import hashlib
import json
import os
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())


DIRS = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]

HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
OUT_TMP = "/tmp/wh_batch2529_idle_fresh_upstream.json"
OUT_HOME = os.path.join(HOME, "wh_batch2529_idle_fresh_upstream.json")
BASE1498 = "/home/hatch/workspace/mochiichao-work/western-heart-anims/wh_batch1498_fresh_upstream.json"
BASE2533 = os.path.join(HOME, "wh_batch2533_guard_fresh_upstream.json")

out = {}
for repo, path in DIRS:
    data = None
    last_err = None
    for attempt in (1, 2):
        try:
            data = get(f"/repos/{repo}/contents/{path}")
            break
        except Exception as e:  # noqa: BLE001 - retry once, then fail loudly
            last_err = e
            print(f"RETRY {repo}/{path} attempt {attempt} failed: {e}")
            time.sleep(2)
    if data is None:
        raise RuntimeError(f"FAILED {repo}/{path} after 2 attempts: {last_err}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"],
    )
    print(f"{repo}/{path}: {len(data)} entries")

json.dump(out, open(OUT_TMP, "w"), indent=1, sort_keys=True)
json.dump(out, open(OUT_HOME, "w"), indent=1, sort_keys=True)
print("written", OUT_TMP, "and", OUT_HOME)
print("md5", hashlib.md5(open(OUT_TMP, "rb").read()).hexdigest())

for label, base_path in (("1498", BASE1498), ("2533", BASE2533)):
    prev = json.load(open(base_path))
    diffs = []
    for key in sorted(set(out) | set(prev)):
        if out.get(key) != prev.get(key):
            diffs.append(key)
            sa = {e["name"]: e for e in (out.get(key) or [])}
            sb = {e["name"]: e for e in (prev.get(key) or [])}
            for n in sorted(set(sa) | set(sb)):
                if sa.get(n) != sb.get(n):
                    print(f"DIFF vs {label} {key}/{n}: prev={sb.get(n)}  2529-idle={sa.get(n)}")
    if not diffs:
        print(f"ALL 6 DIRS IDENTICAL vs baseline {label} (name/sha/size/type)")
    else:
        print(f"CHANGED DIRS vs {label}:", diffs)

# --- read-only local re-verification ---
BASE = "/home/hatch/workspace/mochiichao-work/western-heart-anims"
m = json.load(open(os.path.join(BASE, "wiring-manifest.json")))
print("manifest md5", hashlib.md5(open(os.path.join(BASE, "wiring-manifest.json"), "rb").read()).hexdigest())
print("manifest clips_wired", m["counts"]["clips_wired"])
print("manifest counts", m["counts"])
total_files = 0
total_bytes = 0
for d in ("staging", "staging-ual2", "staging-cape-jones"):
    for root, _dirs, files in os.walk(os.path.join(BASE, d)):
        for f in files:
            total_files += 1
            total_bytes += os.path.getsize(os.path.join(root, f))
print("staging totals", total_files, total_bytes)
clips = m.get("clips", [])
missing_path = 0
missing_preview = 0
for c in clips:
    sp = c.get("staged_path")
    if sp and not os.path.exists(os.path.join(BASE, sp)):
        missing_path += 1
    pv = c.get("preview") or c.get("preview_path")
    if pv and not os.path.exists(os.path.join(BASE, pv)):
        missing_preview += 1
print("clips checked", len(clips), "missing staged_path", missing_path, "missing preview", missing_preview)
prev_dir = os.path.join(BASE, "previews")
nprev = sum(len(fs) for _r, _d, fs in os.walk(prev_dir))
print("previews files", nprev)
print("pending_not_wired", len(m.get("pending_not_wired", [])))
print("batch4_not_wired", len(m.get("batch4_not_wired", [])))
# staged quat-idle GLB
glb = os.path.join(BASE, "staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf")
print("quat-idle GLB size", os.path.getsize(glb), "md5", hashlib.md5(open(glb, "rb").read()).hexdigest())
# eye-check target
wp = os.path.join(BASE, "previews/idle.png")
print("idle.png size", os.path.getsize(wp), "md5", hashlib.md5(open(wp, "rb").read()).hexdigest())
