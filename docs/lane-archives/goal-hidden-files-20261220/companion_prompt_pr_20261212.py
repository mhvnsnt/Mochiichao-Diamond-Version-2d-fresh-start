import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/companion-prompt-facing-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0140")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()

st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8])
path="src/world/WorldEngine.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old="""        // S8 slice 4: the follower prompt rides the same A button —
        // adjacent follower, no NPC/door/sign facing, ranger mode.
        const followerAdjacent = !!(follower && controlMode !== "creature" && Math.abs(follower.x - playerPos.x) + Math.abs(follower.y - playerPos.y) === 1);
        const label = npc ? `Talk to ${npc.name}` : door ? (isDoorOpen(door.condition, badges) ? `Enter ${door.label || "door"}` : `Sealed: ${door.label || "door"}`) : sign ? "Read sign" : followerAdjacent ? `Talk to ${battleMonName(followerLead)}` : null;"""
new="""        // S8 slice 4: the follower prompt rides the same A button.
        // Playtest 2026-12-12: gating on mere adjacency left the
        // "Talk to <follower>" pill on screen almost permanently
        // (the follower trails one tile behind), overlaying the
        // top frame. Gate the PROMPT on facing the follower, like
        // NPC/door/sign above; interact() itself still allows
        // talking to an adjacent follower from any direction
        // (HGSS behaviour), so A-press talk is unchanged.
        const followerFaced = !!(follower && controlMode !== "creature" && follower.x === fx && follower.y === fy);
        const label = npc ? `Talk to ${npc.name}` : door ? (isDoorOpen(door.condition, badges) ? `Enter ${door.label || "door"}` : `Sealed: ${door.label || "door"}`) : sign ? "Read sign" : followerFaced ? `Talk to ${battleMonName(followerLead)}` : null;"""
assert txt.count(old)==1, txt.count(old); txt=txt.replace(old,new)
old2="""            style={{ top: 'max(5.5rem, calc(env(safe-area-inset-top) + 5.5rem))' }}"""
new2="""            style={{ bottom: 'max(6.5rem, calc(env(safe-area-inset-bottom) + 6.5rem))' }}"""
assert txt.count(old2)==1; txt=txt.replace(old2,new2)
data=txt.encode(); print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="Companion prompt: show only when facing follower, anchor bottom-center\n\nPlaytest 2026-12-12 (live Pages, main b5986a48): the 'A - Talk to <follower>' pill was effectively always on, because it gated on mere follower adjacency and the follower trails one tile behind; it also overlaid the top playfield frame. Gate the prompt on facing the follower tile, same as NPC/door/sign prompts. interact() is untouched: talking to an adjacent follower with A from any direction (HGSS behaviour) still works. Prompt anchor moves from top-center (5.5rem) to bottom-center (6.5rem, clear of D-pad and A/B clusters). 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Companion prompt only when facing follower + bottom-center anchor","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main b5986a48): the `A — Talk to <follower>` pill was effectively always on — it gated on mere follower adjacency, and the follower trails one tile behind the player — overlaying the top playfield frame even when facing empty floor/wall or away from an NPC.\n\nFix (prompt display only, `src/world/WorldEngine.tsx`):\n- Follower prompt now requires facing the follower tile, same rule as NPC/door/sign prompts.\n- `interact()` untouched: A-press talk to an adjacent follower from any direction (HGSS behaviour) still works.\n- Prompt anchor top-center (5.5rem) → bottom-center (6.5rem, clear of D-pad left and A/B right).\n\n1 file, 0 file deletions."})
print("pr",st,pr.get("number"),pr.get("html_url")); assert st==201,pr
num=pr["number"]
# wait checks + mergeable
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
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files])
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{num}/merge",{"merge_method":"merge"}); print("merge",st,m); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],main2["commit"]["message"].splitlines()[0])
st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data)); assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"],"blob":f2["sha"],"size":f2["size"]}))
