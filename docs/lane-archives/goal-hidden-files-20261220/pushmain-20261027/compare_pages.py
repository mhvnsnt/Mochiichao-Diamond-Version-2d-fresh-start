import json, hashlib, os
tree=json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/main_tree.json"))
mp={e["path"]: e["sha"] for e in tree["tree"] if e["type"]=="blob"}
def blobsha(p):
    d=open(p,"rb").read(); return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\0"+d).hexdigest()
cases=[
 ("main-clone-atlas-wiring","src/lib/humanSheets.ts"),
 ("main-clone-audit","src/components/IntroSequence.tsx"),
 ("main-clone-battle-portrait","src/components/game/DialogueBox.tsx"),
 ("main-clone-battle-portrait","src/components/views/BattleView.tsx"),
 ("main-clone-boot-restore","src/components/IntroSequence.tsx"),
 ("main-clone-npc-facing","src/components/game/PixiWorldCanvas.tsx"),
 ("main-clone-npc-producer","src/world/FullWorldMaps.ts"),
 ("main-clone-phonefix1","src/components/IntroSequence.tsx"),
 ("main-clone-publish10","src/components/IntroSequence.tsx"),
 ("main-clone-walk-anim","src/components/game/PixiWorldCanvas.tsx"),
 ("main-clone-walk-anim","src/lib/humanSheets.ts"),
 ("menu-publish21","src/lib/lockedV32Menu.ts"),
 ("wiring-batch1-clone","src/world/FullWorldMaps.ts"),
 ("wiring-batch2-clone","src/lib/music.ts"),
]
root="/home/hatch/workspace/mochiichao-work/pages-build"
for clone, rel in cases:
    p=os.path.join(root,clone,rel)
    if not os.path.exists(p): print(f"MISSING {clone} {rel}"); continue
    lh=blobsha(p); mh=mp.get(rel)
    print(f"{'MATCH' if mh==lh else 'DIFFERS' if mh else 'NOT-ON-MAIN'} {clone} {rel} local={lh[:8]} main={str(mh)[:8]}")
# untracked files in boot-restore / restore clones
for clone, rel in [
 ("main-clone-boot-restore","src/assets/ui/mochiichao-main-logo-official-band.png"),
 ("main-clone-boot-restore","src/lib/titlePlayerPreference.ts"),
 ("main-clone-restore","docs/locked-default-title-menu.md"),
 ("main-clone-restore","src/assets/ui/main-menu-v32-background.png"),
 ("main-clone-restore","src/assets/ui/mochiichao-main-logo.png"),
 ("main-clone-restore","src/assets/ui/puffy-cloud.svg"),
]:
    p=os.path.join(root,clone,rel)
    if not os.path.exists(p): print(f"MISSING {clone} {rel}"); continue
    lh=blobsha(p); mh=mp.get(rel)
    print(f"{'MATCH' if mh==lh else 'DIFFERS' if mh else 'NOT-ON-MAIN'} {clone} {rel} local={lh[:8]} main={str(mh)[:8]}")
