import json, importlib.util
spec = importlib.util.spec_from_file_location("gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec); spec.loader.exec_module(gh)
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def read(p):
    try: return gh.get(p)
    except SystemExit: return None
main = read(R + "/commits/main")
prs = read(R + "/pulls?state=open&per_page=100")
def pr(n): return read(f"{R}/pulls/{n}")
out = {
 "main_sha": (main or {}).get("sha"), "main_date": (main or {}).get("commit",{}).get("committer",{}).get("date"),
 "main_msg": (main or {}).get("commit",{}).get("message","")[:120],
 "open_pr_count": len(prs or []), "open_prs": sorted([p["number"] for p in (prs or [])]),
 "open_pr_heads": {str(p["number"]): p["head"]["sha"][:7] for p in (prs or [])},
}
for n in (407,408,409):
    d = pr(n) or {}
    out[f"pr{n}"] = {"head": (d.get("head") or {}).get("sha","")[:7], "state": d.get("state"),
                     "merged": d.get("merged"), "mergeable": d.get("mergeable"),
                     "mergeable_state": d.get("mergeable_state")}
print(json.dumps(out, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261112-0616.json","w") as f:
    json.dump(out, f, indent=2)
