#!/usr/bin/env python3
"""Fresh upstream fetch for batch 2694 DANCE land run.
Fetches the same 6 candidate dirs as the 2599 baseline via the
custom.github-api connector helper (read subcommand), plus the
western-heart and fresh-start main heads. Writes
wh_batch2694_land_fresh_upstream.json to goal hidden_files and
prints an entry-level diff vs the 2692 land baseline (md5 624099ff).
Adapted from fetch_upstream_2691_land.py (2692 script not present on disk).
"""
import json, subprocess, sys, hashlib

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
BASELINE = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2692_land_fresh_upstream.json"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2694_land_fresh_upstream.json"

DIRS = [
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
]

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"GET {path} failed rc={r.returncode}: {r.stdout} {r.stderr}")
    return json.loads(r.stdout)

def main():
    result = {}
    for repo, dpath in DIRS:
        key = f"{repo}/{dpath}"
        data = gh(f"/repos/{repo}/contents/{dpath}")
        if isinstance(data, dict) and "error" in data:
            raise RuntimeError(f"{key}: API error {data}")
        entries = sorted(
            ({"name": e["name"], "sha": e["sha"], "size": e["size"], "type": e["type"]}
             for e in data),
            key=lambda e: e["name"])
        result[key] = entries
        print(f"{key}: {len(entries)} entries OK")
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2, sort_keys=True)
    md5 = hashlib.md5(open(OUT, "rb").read()).hexdigest()
    print(f"wrote {OUT} md5={md5}")

    baseline = json.load(open(BASELINE))
    print(f"baseline dirs: {len(baseline)}, fresh dirs: {len(result)}")
    total_base = sum(len(v) for v in baseline.values())
    total_fresh = sum(len(v) for v in result.values())
    print(f"baseline entries: {total_base}, fresh entries: {total_fresh}")
    changed = 0
    for key in sorted(set(baseline) | set(result)):
        b = {e["name"]: e for e in baseline.get(key, [])}
        f = {e["name"]: e for e in result.get(key, [])}
        for name in sorted(set(b) | set(f)):
            if b.get(name) != f.get(name):
                changed += 1
                print(f"CHANGED {key}/{name}: baseline={b.get(name)} fresh={f.get(name)}")
    print(f"changed entries: {changed}")
    print(f"identical to 2692 baseline: {changed == 0 and total_base == total_fresh}")

    for repo in ("mhvnsnt/western-heart",
                 "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
        c = gh(f"/repos/{repo}/commits/main")
        print(f"{repo} main head: {c['sha']} date={c['commit']['committer']['date']} msg={c['commit']['message'][:80]!r}")

if __name__ == "__main__":
    main()
