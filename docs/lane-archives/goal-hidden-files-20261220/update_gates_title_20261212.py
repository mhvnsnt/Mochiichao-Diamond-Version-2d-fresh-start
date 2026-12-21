#!/usr/bin/env python3
import base64, hashlib, json, sys, urllib.request, urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/tab-title-fix-20261212"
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
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
print("branch head",head["sha"])
st,f=call("GET",f"/repos/{R}/contents/tests/e2e/gates.spec.ts?ref={BRANCH}"); assert st==200
txt=base64.b64decode(f["content"]).decode()
new=txt.replace('''// - index.html <title> is "My Google AI Studio App" (repo template
//   title, unchanged); no code anywhere sets document.title (GitHub
//   code search: 0 hits). The old /Mochiichao|react/i title regex
//   was wrong against the real build and is corrected here — the
//   brand text is asserted on screen ("DIAMOND VERSION"), not in
//   the <title>.''',
'''// - index.html <title> is "Mochiichao: Diamond Version" (fixed
//   2026-12-12; it was the repo template title "My Google AI Studio
//   App" until the Pages-restore playtest flagged it). Brand text is
//   also asserted on screen ("DIAMOND VERSION") below.''')
new=new.replace('''  // <title> is the repo template title (index.html); the brand is
  // asserted on screen in the test below, not in the <title>.
  await expect(page).toHaveTitle("My Google AI Studio App");''',
'''  await expect(page).toHaveTitle("Mochiichao: Diamond Version");''')
# stale live-site comment, same file, factual since PR #434
new=new.replace("// site: no live site exists (Pages is not enabled on this repo).",
                "// site (Pages live since PR #434, 2026-12-12).")
assert 'toHaveTitle("Mochiichao: Diamond Version")' in new
data=new.encode()
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
print("old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data)
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],
 "tree":[{"path":"tests/e2e/gates.spec.ts","mode":"100644","type":"blob","sha":blob["sha"]}]})
assert st==201,(st,tree)
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":"Update gates title assertion to new tab title\n\nPlaywright gate asserted the old template title; update it with the index.html fix in the same PR. 0 file deletions.\n","tree":tree["sha"],"parents":[head["sha"]]})
assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False})
assert st==200,(st,ref)
print(json.dumps({"new_head":commit["sha"],"gates_sha":blob["sha"],"gates_size":len(data)}))
