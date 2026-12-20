#!/usr/bin/env python3
"""Push title-lane work/ leftovers to docs/title-lane-archive/work-creatures-9/.
Additions only. 0 files deleted. Never merges. PR handed to parent."""
import base64, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH="feature/title-lane-work-archive-20261027"
def req(method, url, body=None):
    r=urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
        headers={"Accept":"application/vnd.github+json","User-Agent":"muse","Content-Type":"application/json"})
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(r) as resp: return json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {url} -> {e.code} {e.read().decode()[:300]}")
def get(url):
    r=urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"muse"})
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(r) as resp: return json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code==404: return None
        raise RuntimeError(f"GET {url} -> {e.code} {e.read().decode()[:300]}")
base=f"https://api.github.com/repos/{OWNER}/{REPO}"
main=get(base+"/branches/main")
head=main["commit"]["sha"]; print("live main:", head)
# create branch (idempotent: if exists, use it)
ref=get(base+f"/git/refs/heads/{BRANCH}")
if ref is None:
    req("POST", base+"/git/refs", {"ref":f"refs/heads/{BRANCH}","sha":head}); print("branch created")
else:
    print("branch already exists at", ref["object"]["sha"])
man=json.load(open("/home/hatch/workspace/disc-lane-audit/push-manifest.json"))
for m in man:
    url=base+"/contents/"+quote(m["target"], safe="/")+f"?ref={BRANCH}"
    ex=get(url)
    if ex is not None:
        print("SKIP exists:", m["target"]); continue
    data=open(m["src"],"rb").read()
    assert len(data)==m["size"], m["target"]
    req("PUT", base+"/contents/"+quote(m["target"], safe="/"),
        {"message":f"Archive title-lane work leftovers: {m['target']} (additions only)","content":base64.b64encode(data).decode(),"branch":BRANCH})
    print("ok", m["target"], m["size"])
pr=req("POST", base+"/pulls", {"title":"Archive title-lane work leftovers (seg-test/show-100/dark/kittember-bubbles + lane logs, additions only)",
    "head":BRANCH,"base":"main","body":"Push-first review of the 1,096-file residual keep list (title-backgrounds lane worktrees).\n\nThis PR archives the 98 lane-addition files that are in NO repo: title-creatures-9 work intermediates (seg-test, dark, show-100, kittember-bubbles PNGs/GIFs) + gate-docs logs + disc-to-repo lane scripts/logs, under docs/title-lane-archive/work-creatures-9/.\n\n- Additions only, 0 files deleted, no force-push, no merge by this PR author — handed to parent for merge verification.\n- NOT included: 1 file held out (disc-to-repo-pr-body-20261027.md) because it names Pokemon/Sonic species in its held-list discussion — private-routed/held for Mars's word, never in this public PR.\n- NOT included: 295 stale checkout versions (main has newer), 10 files whose blobs are already on main under other paths, 144 other-lane files (sprite-art/human, referred to their lanes), 476 regenerable browser-profile/cache files, 72 protected logo/crop/mythar-check files — all listed, none deleted, none touched.\n- title-bg-work live worktree diffs (layer-map +1 line, TitleScene +87/-?) are SUPERSEDED: main's TitleScene (955 lines, incl. v2 wiring + bg zoom + destroy fix) is newer, and the layer-map line is a stale 'staged PR, NOT merged' note about wiring that is merged (PR #152). Neither is in this PR."})
print("PR:", pr["number"], pr["html_url"])
