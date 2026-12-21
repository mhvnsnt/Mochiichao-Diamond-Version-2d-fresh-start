#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api-worker2861-mine")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"_http_error": e.code, "_body": body}

DIRS = [
    ("mhvnsnt/AshLane-prototype/public/motion/ual", "/repos/mhvnsnt/AshLane-prototype/contents/public/motion/ual"),
    ("mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu", "/repos/mhvnsnt/cape-jones/contents/3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones/3d-assets/animation/mocap-sit", "/repos/mhvnsnt/cape-jones/contents/3d-assets/animation/mocap-sit"),
    ("mhvnsnt/western-heart/anims/show/cape-jones", "/repos/mhvnsnt/western-heart/contents/anims/show/cape-jones"),
    ("mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting", "/repos/mhvnsnt/western-heart/contents/assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart/game/assets/anim/oss/community", "/repos/mhvnsnt/western-heart/contents/game/assets/anim/oss/community"),
]

out = {}
for key, path in DIRS:
    data = get(path)
    if isinstance(data, list):
        out[key] = [{"name": e.get("name"), "sha": e.get("sha"), "size": e.get("size"), "type": e.get("type")} for e in data]
    else:
        out[key] = data
    print(key, len(out[key]) if isinstance(out[key], list) else out[key])

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2861_run0347_worker_upstream.json", "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)

wh_main = get("/repos/mhvnsnt/western-heart/commits/main")
fs_main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
fs_prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
gh_pages = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
state = {
    "western-heart-main": {"sha": wh_main.get("sha"), "date": (wh_main.get("commit") or {}).get("committer", {}).get("date"), "message": ((wh_main.get("commit") or {}).get("message") or "")[:120]},
    "fresh-start-main": {"sha": fs_main.get("sha"), "date": (fs_main.get("commit") or {}).get("committer", {}).get("date"), "message": ((fs_main.get("commit") or {}).get("message") or "")[:120]},
    "fresh-start-open-prs": sorted([p.get("number") for p in fs_prs]) if isinstance(fs_prs, list) else fs_prs,
    "gh-pages": gh_pages if "_http_error" in gh_pages else {"name": gh_pages.get("name"), "sha": (gh_pages.get("commit") or {}).get("sha")},
}
print(json.dumps(state, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2861_run0347_mine_repostate.json", "w") as f:
    json.dump(state, f, indent=2)
print("DONE")
