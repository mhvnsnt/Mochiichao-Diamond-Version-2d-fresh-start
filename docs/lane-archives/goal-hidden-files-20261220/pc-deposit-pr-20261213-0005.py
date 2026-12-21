import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/pc-party-deposit-keys-20261213"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261213-0005")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
p="src/components/views/PcView.tsx"
st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
def rep(old,new):
 global txt
 assert txt.count(old)==1,old[:80]
 txt=txt.replace(old,new)
rep("  const [selected, setSelected] = useState(() => boxCursor[0] || 0);",
"  const [selected, setSelected] = useState(() => boxCursor[0] || 0);\n  // Party cursor for the empty-box keyboard path (below): a cursor,\n  // not game state, same as the box cursor.\n  const [partyIdx, setPartyIdx] = useState(0);")
rep("""      const len = boxCreatures.length;
      if (confirm || len === 0) return;""",
"""      const len = boxCreatures.length;
      if (confirm) return;""")
rep("""      const pos = Math.min(selected, len - 1);
      let next: number | null = null;""",
"""      // Empty box (playtest queue 2026-12-12): the box cursor has
      // nothing to move through, so arrows/WASD cycle the party
      // cursor and Enter/Z opens that member's Deposit confirm —
      // previously Deposit was mouse-only with an empty box. The
      // deposit guard (never empty the party) matches the button.
      if (len === 0) {
        if (party.length === 0) return;
        const cur = Math.min(partyIdx, party.length - 1);
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === 's' || e.key === 'S' || e.key === 'd' || e.key === 'D') {
          e.preventDefault(); playCue('ui.cursor'); setPartyIdx((cur + 1) % party.length);
        } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft' || e.key === 'w' || e.key === 'W' || e.key === 'a' || e.key === 'A') {
          e.preventDefault(); playCue('ui.cursor'); setPartyIdx((cur - 1 + party.length) % party.length);
        } else if (e.key === 'Enter' || e.key === 'z' || e.key === 'Z') {
          if (STORAGE_RULES.depositBlockedWhenItWouldEmptyParty && party.length <= 1) return;
          e.preventDefault(); playCue('ui.confirm');
          setConfirm({ kind: 'deposit', id: party[cur].id, name: party[cur].nickname });
        }
        return;
      }
      // Enter/Z on a selected box slot opens its Withdraw confirm
      // (same confirm the button opens; Y/N answers it).
      if (e.key === 'Enter' || e.key === 'z' || e.key === 'Z') {
        const m = boxCreatures[Math.min(selected, len - 1)];
        if (!m || party.length >= STORAGE_RULES.partyMax) return;
        e.preventDefault(); playCue('ui.confirm');
        setConfirm({ kind: 'withdraw', id: m.id, name: m.nickname });
        return;
      }
      const pos = Math.min(selected, len - 1);
      let next: number | null = null;""")
rep("  }, [selected, confirm, boxCreatures.length, pcColumns, safeBox]);",
"  }, [selected, confirm, boxCreatures.length, pcColumns, safeBox, party, partyIdx]);")
rep("""          {party.map(m => (
            <div key={m.id} className="game-panel p-3 mb-2 flex items-center gap-3">""",
"""          {party.map((m, i) => (
            <div key={m.id} data-pc-party-idx={i} className={`game-panel p-3 mb-2 flex items-center gap-3 ${boxCreatures.length === 0 && i === Math.min(partyIdx, Math.max(0, party.length - 1)) ? 'ring-2 ring-yellow-300' : ''}`}>""")
rep("""                <div className="font-bold text-white truncate">{m.nickname}</div>""",
"""                <div className="font-bold text-white truncate">{boxCreatures.length === 0 && i === Math.min(partyIdx, Math.max(0, party.length - 1)) ? '► ' : ''}{m.nickname}</div>""")
rep("""        <MenuHelpLine text={selectedCreature ? `${selectedCreature.nickname} — Box ${safeBox + 1}, slot ${selected + 1}. Withdraw moves it to your team; Deposit moves a team member here.` : 'Select a box, then a slot.'} />""",
"""        <MenuHelpLine text={selectedCreature ? `${selectedCreature.nickname} — Box ${safeBox + 1}, slot ${selected + 1}. Arrows move, Enter/Z withdraws to your team; Deposit moves a team member here.` : party.length > 0 ? 'Box empty — arrows choose a team member, Enter/Z deposits it here.' : 'Select a box, then a slot.'} />""")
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
msg="PC: keyboard Deposit path when box is empty, Enter/Z Withdraw\n\nPlaytest queue: arrow cursor was box-only and returned early on an empty box, so Deposit was mouse-only. Empty box: arrows/WASD cycle party cursor, Enter/Z opens Deposit confirm (same guard as button). Non-empty box: Enter/Z opens selected slot's Withdraw confirm. Y/N confirm unchanged.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"PC: keyboard Deposit (empty box) + Enter/Z Withdraw","head":BRANCH,"base":"main","body":"Playtest queue: PC arrow cursor was box-only; with an empty box Deposit had no keyboard path. Empty box: arrows/WASD cycle party cursor (ring + arrow shown), Enter/Z opens Deposit confirm with the same never-empty-party guard as the button. Non-empty box: Enter/Z opens selected slot Withdraw confirm. Existing Y/N confirm answers both. 1 file, 0 deletions."})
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
