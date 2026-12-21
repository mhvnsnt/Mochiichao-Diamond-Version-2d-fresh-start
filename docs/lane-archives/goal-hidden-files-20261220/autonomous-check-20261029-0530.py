import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:500]
        return e.code, {"error": body}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, d = get(f"/repos/{R}")
out["repo"] = {"status": s, "private": d.get("private"), "fork": d.get("fork"), "default_branch": d.get("default_branch")}
s, d = get(f"/repos/{R}/branches/main")
out["main_branch"] = {"status": s, "sha": (d.get("commit") or {}).get("sha"), "protected": d.get("protected")}
s, d = get(f"/repos/{R}/commits?sha=main&per_page=3")
out["recent_commits"] = {"status": s, "commits": [(c.get("sha"), (c.get("commit") or {}).get("message","")[:120]) for c in d] if isinstance(d, list) else d}
s, d = get(f"/repos/{R}/pulls?state=open&per_page=50")
out["open_prs"] = {"status": s, "prs": [(p["number"], p["title"][:110], p["head"].get("ref"), p["base"].get("ref")) for p in d] if isinstance(d, list) else d}
for n in (99, 100, 101, 10, 11, 12):
    s, d = get(f"/repos/{R}/pulls/{n}")
    out[f"pr_{n}"] = {"status": s, "state": d.get("state"), "merged": d.get("merged"), "mergeable_state": d.get("mergeable_state"), "title": (d.get("title") or "")[:110], "head_sha": (d.get("head") or {}).get("sha"), "base": (d.get("base") or {}).get("ref")}
s, d = get(f"/repos/{R}/contents/src/assets/sprites-2d?ref=main")
out["sprites_on_main"] = {"status": s, "count": len(d) if isinstance(d, list) else d}
s, d = get(f"/repos/{R}/contents/docs/FREE-STACK-PRODUCTION-NOTES.md?ref=main")
out["free_stack_note"] = {"status": s, "size": d.get("size") if isinstance(d, dict) else d}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261029-0530.json","w"), indent=1)
