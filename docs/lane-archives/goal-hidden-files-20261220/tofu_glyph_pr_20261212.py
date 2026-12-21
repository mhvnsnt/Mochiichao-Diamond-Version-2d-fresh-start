#!/usr/bin/env python3
import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/title-subtitle-tofu-fix-20261212"; MAIN="16ae14c7ecdd11093e7958a37999c6508d38ef5a"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0055")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200 and main["sha"]==MAIN,(st,main.get("sha"))
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st); assert st in (201,422),ref

STAR='<svg aria-hidden="true" viewBox="0 0 24 24" style={{ width: 26, height: 26, flexShrink: 0, margin: \'0 10px\' }}><path d="M12 0 L14.5 9.5 L24 12 L14.5 14.5 L12 24 L9.5 14.5 L0 12 L9.5 9.5 Z" fill="currentColor" /></svg>'
# Subtitle: replace missing-glyph ✦ chars with inline SVG 4-point stars (same visual intent), identical in locked default + preset copy to keep them in sync.
old_sub="            ✦ DIAMOND VERSION ✦"
new_sub=("            {/* Playtest 2026-12-12: the ✦ glyph is missing from the pinned\n"
"                subtitle font stack and rendered as tofu boxes. Inline SVG\n"
"                4-point stars keep the same look on every platform. Keep\n"
"                this identical in IntroSequence + TitleStartScreen. */}\n"
f"            {STAR}\n"
"            <span>DIAMOND VERSION</span>\n"
f"            {STAR}")
edits={
 "src/components/game/TitleStartScreen.tsx":[(old_sub,new_sub),("RESET TITLE ✕ (R)","RESET TITLE × (R)")],
 "src/components/IntroSequence.tsx":[(old_sub,new_sub)],
}
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
tree_items=[]; results={}
for p,subs in edits.items():
 st,f=call("GET",f"/repos/{R}/contents/{p}?ref={BRANCH}"); assert st==200,(p,st)
 txt=base64.b64decode(f["content"]).decode()
 for old,new in subs:
  assert txt.count(old)==1,(p,old,txt.count(old)); txt=txt.replace(old,new)
 data=txt.encode(); results[p]={"blob":blob_sha(data),"size":len(data)}
 print(p,"old",f["sha"],f["size"],"new",blob_sha(data),len(data))
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data)
 tree_items.append({"path":p,"mode":"100644","type":"blob","sha":blob["sha"]})
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":"Title subtitle: SVG stars instead of missing-glyph tofu boxes\n\nLive playtest 2026-12-12 (1920x959): both ✦ glyphs flanking DIAMOND VERSION rendered as missing-glyph tofu boxes because the pinned subtitle font stack (Trebuchet MS / Segoe UI / system-ui) has no U+2726 on this platform; the RESET TITLE pill's ✕ was tofu too. Replace the subtitle glyphs with inline SVG 4-point stars (same look, renders everywhere), applied identically to the locked default in IntroSequence and its preset copy in TitleStartScreen so the two stay in sync, and use × in the reset pill. No coordinates, fonts, or layout changed. 2 files, 0 file deletions.\n","tree":tree["sha"],"parents":[head["sha"]]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Title subtitle: SVG stars instead of tofu boxes","head":BRANCH,"base":"main","body":"Live playtest 2026-12-12 at 1920x959: the ✦ glyphs flanking DIAMOND VERSION render as missing-glyph tofu boxes (pinned subtitle font stack has no U+2726 here), and RESET TITLE ✕ (R) shows tofu too. Fix: inline SVG 4-point stars in place of the glyphs, identical in IntroSequence (locked default) and TitleStartScreen (preset copy) to keep them in sync; × in the reset pill. Same look, no coordinate/font/layout change. 2 files, 0 deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"))
print(json.dumps({"head":commit["sha"],"files":results,"pr":pr.get("number")}))
