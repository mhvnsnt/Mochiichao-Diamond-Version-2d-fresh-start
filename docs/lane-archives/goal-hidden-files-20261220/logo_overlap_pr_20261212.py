#!/usr/bin/env python3
import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/preset-logo-press-overlap-20261212"; MAIN="8bc88dc358c21c929a95e0dacce54362156a6763"; P="src/components/game/TitleStartScreen.tsx"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0045")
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
old="""          <img
            src={heavensentLogo}
            alt="M Heavensent Studios"
            className="absolute object-contain"
            style={{ left: 322, top: 944, width: 556, height: 556 }}"""
new="""          {/* Preset-only deviation from the locked copy (playtest
              2026-12-12): the locked studio slot (left 322, top 944,
              556x556) sits under the old press line at y=927, but
              preset videos bake PRESS START at the very bottom,
              inside that slot — the logo artwork covered it (only
              "TART" readable at 1920x959). On preset screens the
              studio logo shrinks to 300x300 centred in the empty
              slot between the subtitle (ends y=772) and the video's
              PRESS START, so both stay readable. The locked
              default title in IntroSequence is untouched. */}
          <img
            src={heavensentLogo}
            alt="M Heavensent Studios"
            className="absolute object-contain"
            style={{ left: 450, top: 800, width: 300, height: 300 }}"""
assert txt.count(old)==1; txt=txt.replace(old,new)
data=txt.encode()
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
print("old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"}); assert st==201 and blob["sha"]==blob_sha(data)
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":P,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":"Preset title: shrink studio logo so it stops covering PRESS START\n\nLive playtest 2026-12-12 (1920x959): on preset title screens the M Heavensent Studios logo (locked slot left 322, top 944, 556x556) sat directly on the PRESS START baked into the preset video at the bottom; only TART was readable. The locked slot was designed under the old press line at y=927, which preset videos do not use. Preset screens only: logo 300x300 centred at left 450, top 800, in the empty slot between the subtitle and PRESS START. Locked default title untouched. 1 file changed, 0 file deletions.\n","tree":tree["sha"],"parents":[head["sha"]]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Preset title: studio logo no longer covers PRESS START","head":BRANCH,"base":"main","body":"Live playtest 2026-12-12 at 1920x959: PRESS START baked into the preset title video was covered by the M Heavensent Studios logo overlay (locked slot 322/944, 556x556); only TART readable. Root cause: locked slot sits under the old press line (y=927), but preset videos put PRESS START at the very bottom, inside that slot. Fix, preset screens only: logo 300x300 centred (left 450, top 800) between subtitle and PRESS START. Locked default title in IntroSequence untouched. 1 file, 0 deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"))
print(json.dumps({"head":commit["sha"],"blob":blob["sha"],"size":len(data),"pr":pr.get("number")}))
