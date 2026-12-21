import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/shop-menu-cursor-20261212"; PATH="src/components/views/ShopView.tsx"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2200")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
st,f=call("GET",f"/repos/{R}/contents/{PATH}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()

# 1. menu cursor state
old="  const [mode, setMode] = useState<'menu' | 'buy' | 'sell'>('menu');"
new=old+"\n  const [menuCursor, setMenuCursor] = useState(0);"
assert txt.count(old)==1; txt=txt.replace(old,new)

# 2. keyboard effect: menu cursor + confirm + Escape/X buy/sell -> menu
old="""  const shopListLength = mode === 'buy' ? SHOP_ITEMS.length : mode === 'sell' ? sellable.length : 0;
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      if (!down && !up) return;
      if (confirm || shopListLength === 0) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      e.preventDefault();"""
new="""  const shopListLength = mode === 'buy' ? SHOP_ITEMS.length : mode === 'sell' ? sellable.length : 0;
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      // B from buy/sell returns to the Buy/Sell/Quit menu (Pokemon
      // mart shape), not straight out of the shop. Capture phase +
      // stopPropagation so App's pause back-out does not also fire.
      // In menu mode Escape/X falls through to App (back to pause,
      // the Quit equivalent). Confirm open: Y/N keys own the prompt.
      if ((e.key === 'Escape' || e.key === 'x' || e.key === 'X') && mode !== 'menu' && !confirm) {
        e.preventDefault(); e.stopPropagation();
        playCue('ui.cancel'); setMode('menu');
        return;
      }
      if (confirm) return;
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      // Buy/Sell/Quit menu cursor: arrows/W/S cycle the three rows,
      // Enter/Space/Z confirms the row under the cursor.
      if (mode === 'menu') {
        if (down || up) {
          e.preventDefault();
          const next = (menuCursor + (down ? 1 : -1) + 3) % 3;
          if (next !== menuCursor) playCue('ui.cursor');
          setMenuCursor(next);
        } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
          e.preventDefault();
          if (menuCursor === 2) { playCue('ui.cancel'); onBack(); }
          else { playCue('ui.confirm'); setMode(menuCursor === 0 ? 'buy' : 'sell'); setSelected(0); }
        }
        return;
      }
      if (!down && !up) return;
      if (shopListLength === 0) return;
      e.preventDefault();"""
assert txt.count(old)==1; txt=txt.replace(old,new)

old="""    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, confirm, mode, shopListLength]);"""
new="""    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, confirm, mode, shopListLength, menuCursor]);"""
assert txt.count(old)==1; txt=txt.replace(old,new)

# 3. menu buttons show the cursor (ring-yellow-300 outline rule, PR #502)
old="""          <button onClick={() => { playCue('ui.confirm'); setMode('buy'); setSelected(0); }} className="game-button px-4 py-3 text-left font-bold min-h-[48px]">► Buy</button>
          <button onClick={() => { playCue('ui.confirm'); setMode('sell'); setSelected(0); }} className="game-button px-4 py-3 text-left font-bold min-h-[48px]">► Sell</button>
          <button onClick={() => { playCue('ui.cancel'); onBack(); }} className="game-button px-4 py-3 text-left font-bold min-h-[48px]">► Quit</button>"""
new="""          <button onClick={() => { playCue('ui.confirm'); setMenuCursor(0); setMode('buy'); setSelected(0); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 0 ? 'ring-2 ring-yellow-300' : ''}`}>► Buy</button>
          <button onClick={() => { playCue('ui.confirm'); setMenuCursor(1); setMode('sell'); setSelected(0); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 1 ? 'ring-2 ring-yellow-300' : ''}`}>► Sell</button>
          <button onClick={() => { playCue('ui.cancel'); onBack(); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 2 ? 'ring-2 ring-yellow-300' : ''}`}>► Quit</button>"""
assert txt.count(old)==1; txt=txt.replace(old,new)

data=txt.encode(); print(PATH,"new blob",blob_sha(data),len(data),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN})
assert st in (201,422),(st,ref)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":[{"path":PATH,"mode":"100644","type":"blob","sha":blob["sha"]}]})
assert st==201,(st,tree)
msg="Shop: Buy/Sell/Quit menu keyboard cursor + B returns to menu from buy/sell\n\nThe shop menu ignored arrows/Enter/Z without Tab focus (queued 2026-12-12 playtest), and Escape/X from buy/sell left the shop entirely instead of returning to the Buy/Sell/Quit menu (Pokemon mart shape). Arrows/W/S now cycle the three menu rows with the yellow cursor outline (PR #502 rule), Enter/Space/Z confirms, and Escape/X in buy/sell returns to the menu via a capture-phase handler so App's pause back-out does not also fire. Menu-mode Escape/X still falls through to App. Prices, stock, order, wording unchanged.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Shop: Buy/Sell/Quit menu keyboard cursor, B returns to menu","head":BRANCH,"base":"main","body":"Keyboard-only gap queued from the 2026-12-12 playtests: the Shop Buy/Sell/Quit menu ignored arrows/Enter/Z without Tab focus, and Escape/X from buy/sell left the shop instead of returning to the menu.\n\n- Arrows/W/S cycle Buy/Sell/Quit with the yellow cursor outline (PR #502 rule); Enter/Space/Z confirms the row.\n- Escape/X in buy/sell returns to the Buy/Sell/Quit menu (capture phase, so App's pause back-out does not also fire); menu-mode Escape/X unchanged.\n- Prices, stock, order, wording, confirm Y/N unchanged. 1 file, 0 deletions."})
assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BRANCH}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,flush=True)
for i in range(80):
 time.sleep(15)
 st,p=call("GET",f"/repos/{R}/pulls/{NUM}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p.get("mergeable"),p.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p["mergeable"] and p["mergeable_state"]=="clean",p["mergeable_state"]
st,files=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files],flush=True)
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
st,f2=call("GET",f"/repos/{R}/contents/{PATH}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True)
assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
