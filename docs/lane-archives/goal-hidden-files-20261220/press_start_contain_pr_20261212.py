#!/usr/bin/env python3
import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/press-start-contain-20261212"; MAIN="64f78a4aece6db0c79a0eee6dae9e797f63c0bae"; P="src/components/game/TitleStartScreen.tsx"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0035")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200 and main["sha"]==MAIN,(st,main.get("sha"))
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st)
assert st in (201,422),ref
st,f=call("GET",f"/repos/{R}/contents/{P}?ref={BRANCH}"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old='''          src={videoUrl}
          className="absolute inset-0 w-full h-full object-cover"'''
new='''          src={videoUrl}
          className="absolute inset-0 w-full h-full object-contain"'''
assert txt.count(old)==1; txt=txt.replace(old,new)
old2="object-cover, full host. Only the selected preset's video"
if old2 in txt: txt=txt.replace(old2,"object-contain, full host (contain, not cover: the preset\n *      video has PRESS START baked in, and cover cropped it off\n *      the bottom on wide hosts — playtest 2026-12-12; the painted\n *      background layer fills the bars). Only the selected preset's video")
data=txt.encode()
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
print("old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"}); assert st==201 and blob["sha"]==blob_sha(data)
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":P,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":"Title preset video object-contain so PRESS START is not cropped\n\nLive playtest 2026-12-12 (1920x959): PRESS START baked into the preset video was cut off at the bottom edge because the video rendered object-cover full-host, cropping top/bottom on wide hosts. object-contain shows the whole video; the painted background layer behind fills the bars. Locked default title untouched. 1 file changed, 0 file deletions.\n","tree":tree["sha"],"parents":[head["sha"]]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Title preset video object-contain: stop PRESS START cropping on wide screens","head":BRANCH,"base":"main","body":"Live playtest 2026-12-12 at 1920x959: PRESS START (baked into the preset title video) was cut off at the bottom edge. Root cause: video rendered object-cover full-host in TitleStartScreen layer 0, so wide hosts crop the video top/bottom; the LockedStage overlay cannot clip. Fix: object-contain for the preset video only; painted background layer -1 fills the bars. Locked default title untouched. 1 file, 0 deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"))
print(json.dumps({"head":commit["sha"],"blob":blob["sha"],"size":len(data),"pr":pr.get("number")}))
