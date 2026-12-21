import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/title-press-start-occlusion-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0210")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
path="src/components/game/TitleStartScreen.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old="""      {/* Layer 1: TitleScene canvas strip, anchored bottom. */}
      <div className="absolute inset-x-0 bottom-0 z-10">"""
new="""      {/* Layer 1: TitleScene canvas strip. While the preset video
          shows, the strip is raised so the walking figure + shadow
          clear the video's baked-in PRESS START: measured on the
          shipped 1280x720 preset videos (2026-12-12), the prompt
          occupies y658-683, i.e. its top is 62/720 = 8.61% of the
          displayed video height above the video's bottom edge.
          object-contain centres the video, so the prompt top sits
          (hostH - videoH)/2 + 8.61% of videoH above the host
          bottom, where videoH = min(100dvh, 56.25vw). The strip's
          shadow rides 22px above the strip bottom (TitleScene
          groundY = H-34, shadow at groundY+12), so offsetting the
          strip by promptTop - 10px puts the shadow 12px clear of
          the prompt. Capped at 12dvh: on portrait phones the
          letterboxed video sits far above the strip, which already
          clears the prompt from below, so no large raise is wanted.
          Playtest 2026-12-12: at bottom-0 the figure crossed in
          front of PRESS START and covered letters. On video
          failure there is no baked prompt, so the strip returns
          to the host bottom exactly as before. */}
      <div
        className="absolute inset-x-0 z-10"
        style={{
          bottom: showVideo
            ? 'max(0px, min(calc(max(0px, (100dvh - 56.25vw) / 2) + min(100dvh, 56.25vw) * 0.0861 - 10px), 12dvh))'
            : 0,
        }}
      >"""
assert txt.count(old)==1; txt=txt.replace(old,new)
old2=""" * TitleScene's own host is a 180px strip (its locked shape, kept
 * here): the strip is anchored to the bottom of the host, below"""
new2=""" * TitleScene's own host is a 180px strip (its locked shape, kept
 * here): while the video shows, the strip is raised just enough
 * for the walking figure to clear the video's baked-in PRESS
 * START (measured band in the Layer 1 comment below); otherwise
 * it is anchored to the bottom of the host, below"""
assert txt.count(old2)==1; txt=txt.replace(old2,new2)
data=txt.encode(); print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data),flush=True)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="Title: walking figure no longer crosses PRESS START\n\nPlaytest 2026-12-12 (live Pages, main 3b284f15): on preset titles the TitleScene strip's walking creature passes in front of the preset video's baked-in PRESS START and momentarily covers letters (the S of START). Measured the shipped 1280x720 preset videos: PRESS START occupies y658-683 in 8/9 presets checked (Mythar's bright body masks the row scan; same template), so the prompt top is 62/720 = 8.61% of displayed video height above the video bottom. While the video shows, raise the 180px strip by the contained-video prompt-top offset (letterbox + 8.61% of video height - 10px, capped 12dvh for portrait phones where the strip already clears from below) so figure + shadow pass above the prompt, the way a title prompt sits above scene sprites. Video-failure fallback keeps the strip at the host bottom. Locked default title untouched. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Title: walking figure clears baked-in PRESS START","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main 3b284f15): on preset titles the TitleScene strip's walking creature crosses in front of the preset video's baked-in PRESS START, momentarily covering letters.\n\nMeasured first: shipped preset videos are 1280x720; PRESS START occupies y658-683 in 8/9 presets frame-checked (Mythar's bright body masks the bright-row scan; same template), so prompt top = 62/720 = 8.61% of displayed video height above the video bottom.\n\nFix (`src/components/game/TitleStartScreen.tsx` only): while the video shows, raise the 180px strip by `max(0, min(letterbox + 8.61% of contained video height - 10px, 12dvh))` so figure + shadow (22px above strip bottom) pass above the prompt. Portrait phones cap at 12dvh (letterboxed video already clears the strip from above). Video-failure fallback: strip at host bottom, unchanged. Locked default title untouched.\n\n1 file, 0 file deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"),flush=True); assert st==201,pr
num=pr["number"]
for i in range(40):
 time.sleep(15)
 st,p=call("GET",f"/repos/{R}/pulls/{num}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p.get("mergeable"),p.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p=call("GET",f"/repos/{R}/pulls/{num}"); assert p["mergeable"] and p["mergeable_state"]=="clean",p["mergeable_state"]
st,files=call("GET",f"/repos/{R}/pulls/{num}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files],flush=True)
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{num}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],main2["commit"]["message"].splitlines()[0],flush=True)
st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True); assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"],"blob":f2["sha"],"size":f2["size"]}))
