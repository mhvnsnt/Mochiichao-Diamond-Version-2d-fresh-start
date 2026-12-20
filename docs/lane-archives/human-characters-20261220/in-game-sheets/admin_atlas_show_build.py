import json, sys
from PIL import Image, ImageDraw
import numpy as np
def trim_resize(im):
    a=np.array(im.convert("RGB")).astype(int); bg=a[0,0]
    mask=(abs(a-bg).sum(axis=2)>30); ys,xs=np.where(mask)
    if len(ys)==0: return im.resize((64,64),Image.LANCZOS)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)).resize((64,64),Image.LANCZOS)
def trim(im):
    a=np.array(im.convert("RGB")).astype(int); bg=a[0,0]
    mask=(abs(a-bg).sum(axis=2)>30); ys,xs=np.where(mask)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)) if len(ys) else im
# args: name model world walk battle_front battle_back portrait world_note walk_note
name,model,world_p,walk_p,battle_p,back_p,portrait_p,world_note,walk_note=sys.argv[1:10]
world_im=Image.open(world_p).convert("RGBA"); w,h=world_im.size
panels=[world_im.crop((i*w//4,0,(i+1)*w//4,h)) for i in range(4)]
world_ordered=[trim_resize(p) for p in panels]
walk_im=Image.open(walk_p).convert("RGBA"); wh,hh=walk_im.size
steps=[trim_resize(walk_im.crop((i*wh//4,0,(i+1)*wh//4,hh))) for i in range(4)]
battle=Image.open(battle_p).convert("RGBA").resize((64,64),Image.LANCZOS)
portrait=Image.open(portrait_p).convert("RGBA").resize((64,64),Image.LANCZOS)
cells=world_ordered+world_ordered+steps+[battle,portrait]
names=["world_front","world_back","world_left","world_right","walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle","walk_front_step","walk_back_step","walk_left_step","walk_right_step","battle","portrait"]
atlas=Image.new("RGBA",(256,256),(0,0,0,0))
for i,c in enumerate(cells): atlas.paste(c,((i%4)*64,(i//4)*64))
atlas.save(f"admin-{name}-atlas-64x64-2026-10-26.png")
man={"atlas":f"admin-{name}-atlas-64x64-2026-10-26.png","cell_size":64,"cells":[{"index":i,"name":n} for i,n in enumerate(names)],"world":world_p,"walk":walk_p,"battle":battle_p,"portrait":portrait_p,"world_note":world_note,"walk_note":walk_note}
open(f"admin-{name}-atlas-manifest-2026-10-26.json","w").write(json.dumps(man,indent=2))
print("atlas",atlas.size)
items=[("MODEL",model),("WORLD 4 VIEWS",world_p),("WALK 4 FRAMES",walk_p),("BATTLE FRONT",battle_p),("BATTLE BACK",back_p),("PORTRAIT",portrait_p)]
W=1600; sheet=Image.new("RGB",(W,2400),(20,20,20)); d=ImageDraw.Draw(sheet)
y=10; d.text((10,y),f"{name.upper()} — show sheet 2026-10-26 — STAGED ONLY, NOT PR'd, NOT LIVE — Mars eye-check owed",fill=(255,220,0)); y+=30
for label,p in items:
    im=trim(Image.open(p).convert("RGBA")); im.thumbnail((1560,340))
    bg=Image.new("RGBA",im.size,(230,230,230,255)); bg.alpha_composite(im)
    sheet.paste(bg.convert("RGB"),(20,y)); d.text((20,y+342),label,fill=(255,255,255)); y+=375
sheet=sheet.crop((0,0,W,y)); sheet.save(f"admin-{name}-show-2026-10-26.png"); print("show",sheet.size)
