import json, subprocess, hashlib
GH = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"]
def gh(path):
    out = subprocess.run(GH + ["read", "--path", path], capture_output=True, text=True)
    return json.loads(out.stdout)
main = gh("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
prs = gh("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
def runs(pr):
    try:
        d = gh(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/{pr['head']['sha']}/check-runs")
        return [{"name": r["name"], "conclusion": r["conclusion"]} for r in d.get("check_runs", [])]
    except Exception as e:
        return [{"name": "error", "conclusion": str(e)}]
out = {"main_head": main["commit"]["sha"], "open_pr_count": len(prs),
       "open_prs": [{"number": p["number"], "head": p["head"]["sha"][:8]} for p in prs]}
for n in (407, 408, 409):
    p = next((x for x in prs if x["number"] == n), None)
    if p: out[f"pr{n}"] = {"runs": runs(p)}
pages = subprocess.run(["curl", "-s", "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"], capture_output=True)
out["pages_md5"] = hashlib.md5(pages.stdout).hexdigest()
out["pages_bytes"] = len(pages.stdout)
open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pages-0955.html", "wb").write(pages.stdout)
net = subprocess.run(["curl", "-s", "-i", "https://mochiichao-diamond-version-2d-fresh-start.netlify.app/"], capture_output=True, text=True)
open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/netlify-0955.html", "w").write(net.stdout)
for line in net.stdout.splitlines():
    if "x-nf-request-id" in line.lower():
        out["netlify_request_id"] = line.split(":", 1)[1].strip()
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261112-0955-check.json", "w"), indent=2)
print(json.dumps(out, indent=2))
