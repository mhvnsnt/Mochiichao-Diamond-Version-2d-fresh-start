#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"__error__": e.code, "__body__": e.read().decode("utf-8", errors="replace")[:500]}

DIRS = [
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
]

out = {}
for repo, path in DIRS:
    key = f"{repo}/{path}"
    data = get(f"/repos/{repo}/contents/{path}")
    if isinstance(data, list):
        entries = [{"name": e.get("name"), "sha": e.get("sha"), "size": e.get("size"), "type": e.get("type")} for e in data]
        entries.sort(key=lambda x: x["name"])
        out[key] = entries
    else:
        out[key] = data

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2913_walk_run0730w_upstream.json", "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
    f.write("\n")
print("upstream written")

# extra checks
extra = {}
extra["user"] = get("/user")
extra["fresh_main"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
extra["wh_main"] = get("/repos/mhvnsnt/western-heart/commits/main")
extra["open_prs"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
extra["gh_pages_branch"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
extra["pages"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pages")
extra["title_ts"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/src/lib/titleCardEffects.ts?ref=main")
extra["title_md"] = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/docs/title-backgrounds-layer-map.md?ref=main")
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2913_walk_run0730w_extra.json", "w") as f:
    json.dump(extra, f, indent=2, sort_keys=True)
    f.write("\n")
print("extra written")
# print summaries
print("user:", extra["user"].get("login"), extra["user"].get("id"))
print("fresh_main:", extra["fresh_main"].get("sha"))
print("wh_main:", extra["wh_main"].get("sha"))
prs = extra["open_prs"]
if isinstance(prs, list):
    print("open PRs:", len(prs), sorted([p["number"] for p in prs]))
else:
    print("open PRs error:", prs)
print("gh_pages:", extra["gh_pages_branch"])
print("pages:", extra["pages"])
for k in ["title_ts","title_md"]:
    v = extra[k]
    if isinstance(v, dict) and "size" in v:
        print(k, v.get("size"), v.get("sha"))
    else:
        print(k, v)
