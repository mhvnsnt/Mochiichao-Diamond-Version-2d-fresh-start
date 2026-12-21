import json, subprocess, hashlib, sys
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
DIRS = [
 ("mhvnsnt/western-heart", "anims/show/cape-jones"),
 ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
 ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
 ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
 ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
 ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]
out = {}
for repo, path in DIRS:
    r = subprocess.run(["python3", HELPER, "read", "--path",
        f"/repos/{repo}/contents/{path}"], capture_output=True, text=True, timeout=60)
    try:
        data = json.loads(r.stdout)
    except Exception:
        print(f"FAIL {repo}/{path}: {r.stdout[:300]} {r.stderr[:300]}"); sys.exit(1)
    if isinstance(data, dict) and "error" in data:
        print(f"API ERROR {repo}/{path}: {data}"); sys.exit(1)
    entries = sorted(
        ({"name": e["name"], "sha": e.get("sha"), "size": e.get("size"), "type": e.get("type")} for e in data),
        key=lambda x: x["name"])
    out[f"{repo}/{path}"] = entries
    print(f"{repo}/{path}: {len(entries)} entries")
blob = json.dumps(out, sort_keys=True).encode()
print("MD5:", hashlib.md5(blob).hexdigest())
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
