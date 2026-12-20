from PIL import Image
import numpy as np, os, json
BASE=os.path.expanduser('~/workspace/mochiichao-work/ui-art/')
PANEL_COLORS={'CONTINUE':(255,150,200),'NEW GAME':(255,230,150),'SETTINGS':(140,210,255),'BACK TO TITLE':(160,230,180)}
def analyze(path, name):
    im=Image.open(path).convert('RGB')
    if name=='matched-gif':
        im.seek(0); im=im.convert('RGB')
    a=np.array(im).astype(int)
    H,W,_=a.shape
    print(f"\n=== {name} {W}x{H} ===")
    out={}
    for label,(r,g,b) in PANEL_COLORS.items():
        # panel mask: close to fill color (tolerance 30, and not too close to white)
        mask=(np.abs(a[:,:,0]-r)<35)&(np.abs(a[:,:,1]-g)<35)&(np.abs(a[:,:,2]-b)<35)
        ys,xs=np.where(mask)
        if len(xs)==0:
            print(f"{label}: panel NOT FOUND"); continue
        px0,px1,py0,py1=xs.min(),xs.max(),ys.min(),ys.max()
        # dark text pixels inside panel rect (shrink 2px)
        sub=a[py0:py1+1, px0:px1+1]
        dark=(sub[:,:,0]<90)&(sub[:,:,1]<90)&(sub[:,:,2]<90)
        dys,dxs=np.where(dark)
        if len(dxs)==0:
            print(f"{label}: panel x{px0}-{px1} y{py0}-{py1} NO DARK TEXT"); continue
        # split rows by y gaps >3px
        rows=[]
        ysorted=sorted(set(dys.tolist()))
        cur=[ysorted[0]]
        for y in ysorted[1:]:
            if y-cur[-1]<=3: cur.append(y)
            else: rows.append(cur); cur=[y]
        rows.append(cur)
        rowinfo=[]
        for rr in rows:
            m=np.isin(dys, rr)
            xx=dxs[m]
            rowinfo.append({'y0':int(min(rr)),'y1':int(max(rr)),'x0':int(xx.min()),'x1':int(xx.max()),'h':int(max(rr)-min(rr)+1)})
        tx0,tx1=int(dxs.min()),int(dxs.max())
        print(f"{label}: panel x{px0}-{px1} (w{px1-px0+1}) y{py0}-{py1} (h{py1-py0+1}) | text x{tx0}-{tx1} (w{tx1-tx0+1}) leftMargin={tx0} centreOff={(tx0+tx1)/2-(px1-px0)/2:.1f} rows={rowinfo}")
        out[label]={'panel':[int(px0),int(py0),int(px1),int(py1)],'text_x':[tx0,tx1],'rows':rowinfo}
    return out
res={}
res['v32']=analyze(BASE+'mochiichao-main-menu-phi-fade-v32.png','v32')
res['proof']=analyze(BASE+'menu-perfect-verification-proof-20261026.gif','proof')
res['matched']=analyze(BASE+'menu-v32-rise-fade-sine-matched.gif','matched-gif')
res['render']=analyze(BASE+'perfect-menu-render-cloudfix2-seeded-20261026.png','render')
json.dump(res, open(BASE+'text-measure-20261026/measure-raw.json','w'), indent=1)
