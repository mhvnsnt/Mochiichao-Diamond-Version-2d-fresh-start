#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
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
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")}

repo = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
pulls = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
sprites = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/src/assets/sprites-2d?ref=main")
out = {
    "repo_private": repo.get("private"),
    "repo_default_branch": repo.get("default_branch"),
    "main_sha": (main.get("commit") or {}).get("sha"),
    "main_commit_date": ((main.get("commit") or {}).get("commit") or {}).get("committer", {}).get("date"),
    "open_prs": [{"number": p.get("number"), "title": p.get("title"), "head": (p.get("head") or {}).get("sha"), "base": (p.get("base") or {}).get("ref")} for p in pulls] if isinstance(pulls, list) else pulls,
    "sprites2d_on_main": sprites if isinstance(sprites, dict) and sprites.get("message") else (len(sprites) if isinstance(sprites, list) else sprites),
}
print(json.dumps(out, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-29-0406.json", "w") as f:
    json.dump(out, f, indent=2)
