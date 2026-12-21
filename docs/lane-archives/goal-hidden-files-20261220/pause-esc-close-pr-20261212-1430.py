import sys, json, base64, time
sys.path.insert(0,'/tmp')
from gh import req
R="/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s,main=req("GET",R+"/commits/main"); print("main",main['sha'][:8])
s,d=req("GET",R+"/contents/src/world/WorldEngine.tsx?ref=main")
txt=base64.b64decode(d['content']).decode(); sha=d['sha']
old='''    const handler = (e: KeyboardEvent) => {
      if (screen === "overworld") {'''
new='''    const handler = (e: KeyboardEvent) => {
      if (screen === "overworld" && pauseOpen) {
        // Playtest 2026-12-12: Esc opened pause but could not close
        // it (this branch re-set pauseOpen(true)), and field keys
        // still acted under the menu. Pokemon field menus close on
        // B/Start; here Escape / X is B, so it closes pause, and
        // every other field key is ignored while pause is open.
        if (e.key === "Escape" || e.key === "x" || e.key === "X") {
          e.preventDefault();
          if (!e.repeat) { playCue('ui.cancel'); setPauseOpen(false); }
        }
        return;
      }
      if (screen === "overworld") {'''
assert txt.count(old)==1, txt.count(old)
txt=txt.replace(old,new)
old2="}, [screen, move, dialog, playerPos, playerDir, battleState, buttonMode, battleMenu, doModeSwap, doEngage, doDistract]);"
assert txt.count(old2)==1
txt=txt.replace(old2,"}, [screen, pauseOpen, move, dialog, playerPos, playerDir, battleState, buttonMode, battleMenu, doModeSwap, doEngage, doDistract]);")
branch="muse/pause-esc-closes-20261212"
s,r=req("POST",R+"/git/refs",{"ref":"refs/heads/"+branch,"sha":main['sha']}); print("ref",s)
s,r=req("PUT",R+"/contents/src/world/WorldEngine.tsx",{"message":"Pause: Escape/X closes pause, field keys ignored while open","content":base64.b64encode(txt.encode()).decode(),"sha":sha,"branch":branch})
print("put",s, r.get('content',{}).get('sha','')[:8])
s,pr=req("POST",R+"/pulls",{"title":"Pause: Escape/X closes pause, field keys ignored while open","head":branch,"base":"main","body":"Playtest 2026-12-12 (PR #480 build): Esc opened pause but could not close it; closing needed BACK TO GAME click. Cause: overworld key handler re-set pauseOpen(true) and field keys still acted under menu. Fix: while pauseOpen, Escape/X (B button) closes with ui.cancel cue, other field keys ignored; pauseOpen added to handler deps. 1 file, 0 file deletions."})
print("pr",s,pr.get('number'),pr.get('html_url'))
open('/tmp/prnum.txt','w').write(str(pr['number']))
