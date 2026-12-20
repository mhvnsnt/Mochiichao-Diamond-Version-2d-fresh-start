import sys; sys.path.insert(0,'/home/hatch/workspace/mochiichao-work/western-heart-anims')
from analyze_bvh import parse_bvh, fk
from PIL import Image, ImageDraw
import numpy as np, math
def render(path, frame, out):
    nodes,data,ft=parse_bvh(path)
    p=fk(nodes,data,frame)
    # head yaw proxy: use Head vs Neck/Chest positions + hand positions printed
    print(out, 'frames',len(data),'joints',len(nodes), {k:[round(float(x),1) for x in p[k]] for k in ['Hips','Head','LeftHand','RightHand','LeftFoot','RightFoot'] if k in p})
    img=Image.new('RGB',(640,640),(30,30,36)); d=ImageDraw.Draw(img)
    # front view X-Y, scale fit
    pts={k:(320+v[2]*14, 600-v[1]*14) for k,v in p.items()}
    for n in nodes:
        if n['parent'] is not None and n['parent']>=0:
            a=pts[nodes[n['parent']]['name']]; b=pts[n['name']]
            d.line([a,b],fill=(240,200,80),width=4)
    for k,(x,y) in pts.items(): d.ellipse([x-4,y-4,x+4,y+4],fill=(255,255,255))
    d.text((10,10),f"{out} frame {frame}",fill=(255,255,255))
    img.save(out)
base='/home/hatch/workspace/mochiichao-work/western-heart-anims/'
render(base+'staging-cape-jones/3d-assets/animation/mocap-cmu/137_41.bvh',2600,base+'previews/b0124-idle-13741-2600.png')
render(base+'staging-cape-jones/3d-assets/animation/mocap-cmu/40_10.bvh',4900,base+'previews/b0124-look-4010-4900.png')
