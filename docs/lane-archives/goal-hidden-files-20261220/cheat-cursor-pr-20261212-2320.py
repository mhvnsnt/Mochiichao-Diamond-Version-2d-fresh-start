import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/cheat-list-cursor-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2320")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
p="src/components/game/CheatCodesPanel.tsx"
st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()

old="import React, { useState } from 'react';"
new="import React, { useEffect, useState } from 'react';"
assert txt.count(old)==1; txt=txt.replace(old,new)

old="""  const recent = [...cheatLog].slice(-8).reverse();"""
new="""  // Keyboard cursor (Pokemon list-menu shape, same series as
  // Shop #505 / Save-Load #510): arrows/W/S move the selection
  // through the rows in displayed family order with wrap; the
  // description window follows. Enter/Space/Z is two-step like
  // click-then-Run: first press fills the entry box with the
  // selected code, second press (box already holds it) runs it —
  // so a stray confirm never fires a cheat. Held off while typing
  // in the entry box (arrows/letters belong to the code there).
  useEffect(() => {
    const rows = families.flatMap(g => g.rows);
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      if (down || up) {
        e.preventDefault(); e.stopPropagation();
        const pos = Math.max(0, rows.findIndex(d => d.code === selected.code));
        const next = rows[(pos + (down ? 1 : -1) + rows.length) % rows.length];
        if (next.code !== selected.code) pick(next);
        requestAnimationFrame(() => {
          document.querySelector(`[data-cheat-code="${next.code}"]`)?.scrollIntoView({ block: 'nearest' });
        });
      } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
        e.preventDefault(); e.stopPropagation();
        if (code === selected.code) run(); else pick(selected);
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, code, families]);

  const recent = [...cheatLog].slice(-8).reverse();"""
assert txt.count(old)==1; txt=txt.replace(old,new)

old="""                  <button
                    key={d.code}
                    role="option\""""
new="""                  <button
                    key={d.code}
                    data-cheat-code={d.code}
                    role="option\""""
assert txt.count(old)==1; txt=txt.replace(old,new)

files={p:txt.encode()}
for p2,d in files.items(): print(p2,"new blob",blob_sha(d),len(d),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN})
assert st in (201,422),(st,ref)
tree_items=[]
for p2,d in files.items():
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(d).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(d),(st,blob)
 tree_items.append({"path":p2,"mode":"100644","type":"blob","sha":blob["sha"]})
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree_items})
assert st==201,(st,tree)
msg="Cheat list: arrow-key cursor over code rows\n\nKeyboard playtest 2026-12-12: Cheat list arrows were dead/invisible (selection only by click). Arrows/W/S move through rows in displayed family order with wrap, description follows; Enter/Space/Z two-step (fill entry box, then run) so a stray confirm never fires a cheat. Held off while typing. Capture-phase stopPropagation per Shop #506. Click behaviour unchanged.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Cheat list: arrow-key cursor over code rows","head":BRANCH,"base":"main","body":"Playtest 2026-12-12: Cheat arrows dead/invisible. Keyboard cursor (Shop #505 pattern): arrows/W/S wrap through displayed family order, Enter/Z two-step fill-then-run. 1 file, 0 deletions."})
assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BRANCH}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,flush=True)
for i in range(80):
 time.sleep(15)
 st,p2=call("GET",f"/repos/{R}/pulls/{NUM}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p2.get("mergeable"),p2.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p2=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p2["mergeable"] and p2["mergeable_state"]=="clean",p2["mergeable_state"]
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert all(x["status"]!="removed" for x in fl) and len(fl)==1
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
for p2,d in files.items():
 st,f2=call("GET",f"/repos/{R}/contents/{p2}?ref=main")
 print("blob on main",p2,f2["sha"],f2["size"],"expected",blob_sha(d),len(d),flush=True)
 assert f2["sha"]==blob_sha(d) and f2["size"]==len(d)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
