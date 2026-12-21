#!/usr/bin/env python3
"""PR: fix browser tab title (was template 'My Google AI Studio App').
1 file changed, 0 file deletions. Branch from live main verified via API."""
import base64, hashlib, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH="muse/tab-title-fix-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0015")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
            b=r.read();return r.status,(json.loads(b.decode()) if b else {})
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode(errors="replace")[:600]
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
print("main",main["sha"])
st,_=call("GET",f"/repos/{R}/git/ref/heads/{BRANCH}")
assert st==404, f"branch exists or error {st}"
st,f=call("GET",f"/repos/{R}/contents/index.html?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
assert "<title>My Google AI Studio App</title>" in txt
new=txt.replace("<title>My Google AI Studio App</title>","<title>Mochiichao: Diamond Version</title>")
new=new.replace("         Webfonts download lazily when a family is used. Title tag is\n         the pre-existing repo template title, unchanged by this PR. -->",
                "         Webfonts download lazily when a family is used. -->")
assert "My Google AI Studio App" not in new and "Mochiichao: Diamond Version" in new
data=new.encode()
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
print("old sha",f["sha"],"size",f["size"],"new sha",blob_sha(data),"size",len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data), (st,blob)
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],
  "tree":[{"path":"index.html","mode":"100644","type":"blob","sha":blob["sha"]}]})
assert st==201,(st,tree)
msg=("Fix browser tab title: Mochiichao: Diamond Version\n\n"
 "Playtest 2026-12-12 of the restored Pages build found the tab still\n"
 "said the template title 'My Google AI Studio App'. One file changed\n"
 "(index.html title + stale comment), 0 file deletions.\n")
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[main["sha"]]})
assert st==201,(st,commit)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":commit["sha"]})
assert st==201,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Fix browser tab title: Mochiichao: Diamond Version",
  "head":BRANCH,"base":"main","body":msg+"\nGate: build/lint/validate + mergeable CLEAN before merge. No gitleaks claim (not installed/run); manual check: no secrets in diff."})
assert st==201,(st,pr)
print(json.dumps({"pr":pr["number"],"url":pr["html_url"],"head":commit["sha"],"index_sha":blob["sha"],"index_size":len(data)}))
