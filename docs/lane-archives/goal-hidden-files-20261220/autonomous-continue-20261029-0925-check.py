#!/usr/bin/env python3
"""Check-only read of canonical repo state for autonomous-continue run 2026-10-29 09:25 CDT."""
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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}

R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(R)
main = get(R + "/commits/main?per_page=1")
if isinstance(main, list):
    main = main[0] if main else {}
prs = get(R + "/pulls?state=open&per_page=100")
out = {
    "repo_private": repo.get("private"),
    "repo_default_branch": repo.get("default_branch"),
    "main_sha": main.get("sha"),
    "main_parents": [p.get("sha") for p in main.get("parents", [])],
    "main_message": (main.get("commit", {}) or {}).get("message", "")[:200],
    "main_date": (main.get("commit", {}) or {}).get("committer", {}).get("date"),
    "open_prs": [],
}
if isinstance(prs, list):
    for pr in prs:
        out["open_prs"].append({"number": pr["number"], "title": pr["title"][:120],
                                "head": pr["head"]["ref"], "base": pr["base"]["ref"],
                                "mergeable_state": pr.get("mergeable_state")})
for n in (99, 100, 10, 11, 12):
    d = get(f"{R}/pulls/{n}")
    out[f"pr_{n}"] = {"state": d.get("state"), "merged": d.get("merged"),
                      "mergeable_state": d.get("mergeable_state"), "mergeable": d.get("mergeable"),
                      "head_sha": (d.get("head") or {}).get("sha"),
                      "title": (d.get("title") or "")[:120]} if "error" not in d else d
# sprite presence on main: contents dir listing (404 = absent)
sprites = get(R + "/contents/src/assets/sprites-2d?ref=main")
if isinstance(sprites, list):
    out["sprites_on_main_count"] = len(sprites)
else:
    out["sprites_on_main"] = sprites
print(json.dumps(out, indent=2))
