import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/font-word-spacing-footer-20261212"; MAIN="f5c883445eb81603be9bc282ce2a75accc7e17ea"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0120")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()

EDITS={
 "src/lib/fonts.ts":[(
  """      const opt = fontById(M1_SHOW_ALL ? id : roles.dialogueFont);
      document.documentElement.style.setProperty(v, `'${opt.family}', "Trebuchet MS", "Segoe UI", system-ui, sans-serif`);
    }""",
  """      const opt = fontById(M1_SHOW_ALL ? id : roles.dialogueFont);
      document.documentElement.style.setProperty(v, `'${opt.family}', "Trebuchet MS", "Segoe UI", system-ui, sans-serif`);
    }
    // Playtest 2026-12-12: 01 Digitall's space glyph advance is
    // 0.039em (measured in 01-digitall.ttf; 'A' is 0.682em), so
    // word spacing collapses everywhere that font is used
    // ("CHOOSEASAVETOCONTINUE..."). Compensate with word-spacing
    // only while 01 Digitall is the effective font; every other
    // font keeps its own spacing (Yagiza space is 0.5em).
    const effective = fontById(M1_SHOW_ALL ? roles.mainFont : roles.dialogueFont);
    document.documentElement.style.setProperty('--game-word-spacing', effective.id === '01-digitall' ? '0.28em' : 'normal');""")],
 "src/index.css":[(
  """  font-family: var(--game-font, "Trebuchet MS", "Segoe UI", system-ui, sans-serif);
  -webkit-tap-highlight-color: transparent;""",
  """  font-family: var(--game-font, "Trebuchet MS", "Segoe UI", system-ui, sans-serif);
  /* Set by applyFontRoles (src/lib/fonts.ts): compensates fonts
   * whose space glyph is near-zero width (01 Digitall, 0.039em)
   * so words do not run together. Normal for all other fonts. */
  word-spacing: var(--game-word-spacing, normal);
  -webkit-tap-highlight-color: transparent;""")],
 "src/components/views/RosterView.tsx":[
  ("`Summary: ${current.nickname} —","`Summary: ${current.nickname || species?.name || 'Mochiichao'} —"),
  ("`${current.nickname} moved to the front of the team.`","`${current.nickname || species?.name || 'Mochiichao'} moved to the front of the team.`"),
  ("text={`${current.nickname} — Lv.","text={`${current.nickname || species?.name || 'Mochiichao'} — Lv.")],
}
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200 and main["sha"]==MAIN,(st,main.get("sha"))
tree_items=[]; summary={}
for path,edits in EDITS.items():
 st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200,path
 txt=base64.b64decode(f["content"]).decode()
 for old,new in edits:
  assert txt.count(old)==1,(path,old[:60],txt.count(old)); txt=txt.replace(old,new)
 data=txt.encode(); summary[path]={"old":f["sha"],"blob":blob_sha(data),"size":len(data)}
 print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data))
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_items.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
msg="Fix collapsed word spacing (01 Digitall) + Team footer undefined name\n\nPlaytest 2026-12-12 (live Pages, main f5c88344): HUD/menu/dialogue text rendered with words run together. Root cause measured in the shipped font file: 01-digitall.ttf space advance is 0.039em (A is 0.682em), and every font role currently resolves to the dialogue font, which was 01 Digitall in that save. applyFontRoles now sets --game-word-spacing to 0.28em only while 01 Digitall is effective (normal otherwise; Yagiza space is 0.5em), and body consumes it. Title/subtitle pinned fonts are untouched.\n\nAlso: Team detail footer (and Summary / moved-to-front messages) interpolated current.nickname directly, showing 'undefined' for a member with no nickname; fall back to species name like the list and heading already do. 3 files, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[head["sha"]]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Fix collapsed word spacing (01 Digitall space glyph) + Team footer 'undefined'","head":BRANCH,"base":"main","body":"Playtest defects (2026-12-12, live Pages main f5c88344):\n\n1. **Word spacing collapsed** in HUD/menus/dialogue (e.g. save-select subtitle rendered as one run-on string). Root cause measured in the shipped font: `01-digitall.ttf` space advance = **0.039em** (`A` = 0.682em; Yagiza space = 0.5em, which is why headings looked fine). Every font role currently resolves to the dialogue font, which was 01 Digitall in that save. Fix: `applyFontRoles` sets `--game-word-spacing: 0.28em` only while 01 Digitall is the effective font (`normal` otherwise), `body` consumes it. Pinned title/subtitle fonts untouched; no font choice changed.\n2. **Team footer showed `undefined`** for a member with no nickname (Summary and moved-to-front messages had the same miss). Fall back to species name, matching the party list and detail heading from PR #439.\n\n3 files, 0 file deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"))
print(json.dumps({"head":commit["sha"],"pr":pr.get("number"),"files":summary}))
