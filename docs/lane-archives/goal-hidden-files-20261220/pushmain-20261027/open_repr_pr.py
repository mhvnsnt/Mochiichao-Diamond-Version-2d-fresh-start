import json, sys, urllib.request, urllib.error, base64
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
MAIN="0bc7bd0d9fc31bf988092fa17bfca14effa98f55"
BRANCH="feature/representation-canon-20261027"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path, data=data, method=method)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NR()).open(req,timeout=180) as r:
            body=r.read().decode(); return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")
# 1. branch must not exist
s,b=call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
print("branch precheck http:", s)
assert s==404, f"branch already exists: {b}"
s,b=call("POST", f"/repos/{OWNER}/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": MAIN})
print("create branch http:", s, b.get("ref"), str(b.get("object",{}).get("sha",""))[:8])
assert s in (200,201)
# 2. upload file from local fresh-start copy, byte-identical
content=open("/home/hatch/workspace/mochiichao-work/fresh-start/docs/representation-canon.md","rb").read()
print("local bytes:", len(content))
s,b=call("PUT", f"/repos/{OWNER}/{REPO}/contents/docs/representation-canon.md",
         {"message": "Docs: Representation Canon — Mochiichao (Mars-locked 2026-10-26, verbatim words + distilled rules)",
          "content": base64.b64encode(content).decode(), "branch": BRANCH})
print("upload http:", s, "sha:", b.get("content",{}).get("sha"))
assert s in (200,201), b
# 3. open PR
s,b=call("POST", f"/repos/{OWNER}/{REPO}/pulls",
         {"title": "Docs: Representation Canon — Mochiichao (Mars-locked 2026-10-26)",
          "head": BRANCH, "base": "main",
          "body": "Mars-locked canon doc, 2026-10-26, ported byte-identical from the fresh-start work clone (docs/representation-canon.md, 9,230 bytes), which was the ONE untracked doc in that clone not already blob-identical on main (25/26 other untracked docs verified identical on main 0bc7bd0).\n\n* 1 file added, 0 file deletions, 0 code changes — docs only, no src import change.\n* Content: Mars's verbatim words on representation direction (kept exactly as dictated) + distilled canon rules (cool not lame generic, two tracks only, never diagnosed in dialogue, representation lives in visual identity/team/dialogue style/relationships, vitiligo as test case).\n* No proprietary Pokemon/Sonic dialogue, names, art, or cries in this file — Mochiichao canon only, safe for the public repo.\n* Gate: docs-only change; tsc + vite gate attempted in a fresh clone (see merge worker log) before any merge. Do NOT merge on PR number alone."})
print("PR http:", s, "number:", b.get("number"), "url:", b.get("html_url"))
assert s in (200,201)
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/representation_canon_pr.json","w") as f: json.dump(b,f,indent=2)
