#!/usr/bin/env python3
"""Batch 1969 upstream re-list + local re-verification (read-only).
Derived from the wh_batch1822_check_run.py lineage (batches 1965/1968).
Uses custom.github-api helper `read` subcommand for Contents API.
Compares vs wh_batch1968_fresh_upstream.json on name/sha/size/type.
"""
import json, subprocess, sys, os, hashlib

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
WA = "/home/hatch/workspace/mochiichao-work/western-heart-anims"

DIRS = [
    "mhvnsnt/western-heart/anims/show/cape-jones",
    "mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting",
    "mhvnsnt/western-heart/game/assets/anim/oss/community",
    "mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu",
    "mhvnsnt/cape-jones/3d-assets/animation/mocap-sit",
    "mhvnsnt/AshLane-prototype/public/motion/ual",
]

def api_contents(repo_path):
    # repo_path like "mhvnsnt/western-heart/anims/show/cape-jones"
    owner, repo, *rest = repo_path.split("/")
    path = "/".join(rest)
    out = subprocess.run([sys.executable, HELPER, "read", "--path",
        f"/repos/{owner}/{repo}/contents/{path}"],
        capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        return {"_error": out.stdout.strip() or out.stderr.strip()}
    try:
        data = json.loads(out.stdout)
    except Exception as e:
        return {"_error": f"bad json: {e}: {out.stdout[:300]}"}
    if isinstance(data, dict) and "error" in data:
        return {"_error": json.dumps(data)[:300]}
    return data

def slim(entries):
    if isinstance(entries, dict):
        return entries
    return [{"name": e.get("name"), "sha": e.get("sha"), "size": e.get("size"),
             "type": e.get("type")} for e in entries]

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    fresh = {}
    errors = {}
    for d in DIRS:
        res = api_contents(d)
        if isinstance(res, dict) and "_error" in res:
            errors[d] = res["_error"]
            fresh[d] = []
        else:
            fresh[d] = slim(res)
    prev = json.load(open(os.path.join(HF, "wh_batch1968_fresh_upstream.json")))
    diffs = {}
    for d in DIRS:
        if d in errors:
            diffs[d] = "ERROR: " + errors[d]
            continue
        if fresh[d] == prev.get(d):
            diffs[d] = "SAME"
        else:
            # detail the delta
            pn = {e["name"]: e for e in prev.get(d, [])}
            fn = {e["name"]: e for e in fresh[d]}
            added = sorted(set(fn) - set(pn))
            removed = sorted(set(pn) - set(fn))
            changed = sorted(n for n in set(fn) & set(pn) if fn[n] != pn[n])
            diffs[d] = {"added": added, "removed": removed, "changed": changed}
    with open(os.path.join(HF, "wh_batch1969_fresh_upstream.json"), "w") as f:
        json.dump(fresh, f, indent=1, sort_keys=True)
    print("UPSTREAM DIFFS vs 1968:")
    for d, v in diffs.items():
        print(f"  {d}: {v}")
    print("errors:", errors if errors else "none")

    # Local re-verification
    man = json.load(open(os.path.join(WA, "wiring-manifest.json")))
    clips = man.get("clips", [])
    print("\nLOCAL:")
    print("  manifest md5:", md5(os.path.join(WA, "wiring-manifest.json")))
    loader = os.path.join(WA, "wiring-loader.ts")
    print("  loader md5:", md5(loader) if os.path.exists(loader) else "MISSING")
    print("  clips:", len(clips))
    counts = man.get("counts", {})
    print("  manifest counts:", counts)
    # staged paths resolve
    missing = []
    for c in clips:
        p = c.get("staged_path") or c.get("path") or ""
        full = os.path.join(WA, p) if not os.path.isabs(p) else p
        if p and not os.path.exists(full):
            missing.append(p)
    print("  clips with missing staged_path:", len(missing), missing[:5])
    # staging totals
    total_files = 0
    total_bytes = 0
    for sub in ["staging", "staging-cape-jones", "staging-ual2"]:
        sd = os.path.join(WA, sub)
        if os.path.isdir(sd):
            for root, _, files in os.walk(sd):
                for fn in files:
                    fp = os.path.join(root, fn)
                    total_files += 1
                    total_bytes += os.path.getsize(fp)
    print(f"  staging totals: {total_files} files, {total_bytes} bytes")
    # previews
    pv = os.path.join(WA, "previews")
    npng = len([f for f in os.listdir(pv) if f.endswith(".png")]) if os.path.isdir(pv) else -1
    print("  previews PNG count:", npng)
    # pending
    print("  pending_not_wired:", man.get("pending_not_wired"))
    print("  batch4_not_wired:", man.get("batch4_not_wired"))
    # retarget status
    from collections import Counter
    print("  retarget_status:", Counter(c.get("retarget_status") for c in clips))
    print("  verification counts:",
          Counter(c.get("verification") or c.get("preview_status") or "?" for c in clips))

if __name__ == "__main__":
    main()
