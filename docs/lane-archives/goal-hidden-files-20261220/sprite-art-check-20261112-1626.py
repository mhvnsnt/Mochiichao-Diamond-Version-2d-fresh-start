#!/usr/bin/env python3
"""Sprite Art show-and-tell check 2026-11-12 16:26 CST.
Compares live main head / open PRs / hosting / local counts vs the 16:16 baseline.
Writes sprite-art-check-20261112-1626.json in hidden_files."""
import json, subprocess, hashlib, re, os, datetime
import importlib.util
spec = importlib.util.spec_from_file_location(
    "gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gh)
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HF = "/tmp"
BASE_HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
W = "/home/hatch/workspace/mochiichao-work"
def read(path):
    try:
        return gh.get(path)
    except SystemExit:
        return None
main = read(R + "/commits/main")
prs = read(R + "/pulls?state=open&per_page=100") or []
def pr(n):
    return read(f"{R}/pulls/{n}")
def runs(sha):
    d = read(f"{R}/commits/{sha}/check-runs") or {}
    return [{"name": c["name"], "conclusion": c["conclusion"], "status": c["status"]}
            for c in d.get("check_runs", [])]
p407, p408, p409 = pr(407), pr(408), pr(409)
pages = subprocess.run(["curl", "-s", "-o", HF + "/pages-1626.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True).stdout.strip()
md5 = hashlib.md5(open(HF + "/pages-1626.html", "rb").read()).hexdigest()
net = subprocess.run(["curl", "-s", "-o", HF + "/netlify-1626.html", "-w", "%{http_code}",
                      "https://mochiichao-fresh-start.netlify.app/"],
                     capture_output=True, text=True).stdout.strip()
netbody = open(HF + "/netlify-1626.html", "rb").read().decode(errors="replace")
rid = re.search(r'"request_id":"([^"]+)"', netbody)
def count_files(root, ext):
    n = 0
    for dp, _, fs in os.walk(root):
        n += sum(1 for f in fs if f.lower().endswith(ext))
    return n
def count_dir(d):
    return len([f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f))]) if os.path.isdir(d) else -1
since = datetime.datetime(2026, 11, 12, 22, 16, tzinfo=datetime.timezone.utc).timestamp()
mod = 0
for sub in ("sprite-art", "sprites-bake"):
    for dp, _, fs in os.walk(os.path.join(W, sub)):
        for f in fs:
            try:
                if os.path.getmtime(os.path.join(dp, f)) >= since:
                    mod += 1
            except OSError:
                pass
blender = subprocess.run(["pgrep", "-x", "blender"], capture_output=True).returncode == 0
out = {
    "run": "2026-11-12 16:26 CST",
    "main_sha": main["sha"],
    "main_date": main["commit"]["committer"]["date"],
    "main_msg": main["commit"]["message"][:120],
    "open_pr_count": len(prs),
    "open_prs": sorted(p["number"] for p in prs),
    "open_pr_heads": {str(p["number"]): p["head"]["sha"][:7] for p in prs},
    "pr407": {"head": p407["head"]["sha"][:7], "mergeable": p407.get("mergeable"),
              "mergeable_state": p407.get("mergeable_state"), "merged": p407.get("merged"),
              "state": p407.get("state"), "runs": runs(p407["head"]["sha"])},
    "pr408": {"head": p408["head"]["sha"][:7], "mergeable": p408.get("mergeable"),
              "mergeable_state": p408.get("mergeable_state"), "merged": p408.get("merged"),
              "state": p408.get("state"), "runs": runs(p408["head"]["sha"])},
    "pr409": {"head": p409["head"]["sha"][:7], "mergeable": p409.get("mergeable"),
              "mergeable_state": p409.get("mergeable_state"), "merged": p409.get("merged"),
              "state": p409.get("state"), "runs": runs(p409["head"]["sha"])},
    "pages_http": pages, "pages_md5": md5,
    "netlify_http": net, "netlify_request_id": rid.group(1) if rid else None,
    "local_counts": {
        "dorowani_renders": count_dir(os.path.join(W, "sprites-bake/sheets-rigged/dorowani/renders")),
        "gabu_renders": count_dir(os.path.join(W, "sprites-bake/sheets-rigged/gabu/renders")),
        "rigged_png": count_files(os.path.join(W, "sprites-bake/rigged"), ".png"),
        "sprite_art_webp": count_files(os.path.join(W, "sprite-art"), ".webp"),
        "sprites_bake_png": count_files(os.path.join(W, "sprites-bake"), ".png"),
        "v2_proof_png": count_dir(os.path.join(W, "sprites-bake/rigged/v2-proof")),
    },
    "files_modified_since_1616": mod,
    "blender_running": blender,
    "workers_running": 0,
}
base = json.load(open(BASE_HF + "/sprite-art-check-20261112-1616.json"))
diff = {}
for k in ("main_sha", "open_pr_count", "open_prs", "open_pr_heads", "pages_http",
          "pages_md5", "netlify_http", "local_counts", "files_modified_since_1616",
          "blender_running", "workers_running"):
    if out.get(k) != base.get(k):
        diff[k] = {"was": base.get(k), "now": out.get(k)}
for pn in ("pr407", "pr408", "pr409"):
    if out[pn] != base[pn]:
        diff[pn] = {"was": base[pn], "now": out[pn]}
out["diff_vs_1616"] = diff
out["verdict"] = "nothing changed vs 16:16 baseline; stayed silent per rule" if not diff else "CHANGED — report"
with open(BASE_HF + "/sprite-art-check-20261112-1626.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
