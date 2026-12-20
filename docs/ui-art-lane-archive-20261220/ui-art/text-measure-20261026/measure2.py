from PIL import Image
import numpy as np, os, json
BASE=os.path.expanduser('~/workspace/mochiichao-work/ui-art/')
# zones: (x0,y0,x1,y1) in image coords
ZONES={
 'v32': {'CONTINUE':(300,788,900,898),'NEW GAME':(300,918,900,988),'SETTINGS':(300,1008,900,1078),'BACK TO TITLE':(300,1098,900,1168)},
 'proof': {'CONTINUE':(150,394,450,449),'NEW GAME':(150,459,450,494),'SETTINGS':(150,504,450,539),'BACK TO TITLE':(150,549,450,584)},
 'matched': {'CONTINUE':(150,394,450,449),'NEW GAME':(150,459,450,494),'SETTINGS':(150,504,450,539),'BACK TO TITLE':(150,549,450,584)},
 'render': {'CONTINUE':(98,434,293,470),'NEW GAME':(98,476,293,499),'SETTINGS':(98,506,293,528),'BACK TO TITLE':(98,535,293,557)},
}
FILES={'v32':'mochiichao-main-menu-phi-fade-v32.png','proof':'menu-perfect-verification-proof-20261026.gif','matched':'menu-v32-rise-fade-sine-matched.gif','render':'perfect-menu-render-cloudfix2-seeded-20261026.png'}
out={}
for name,fn in FILES.items():
    im=Image.open(BASE+fn)
    if name=='matched': im.seek(0)
    im=im.convert('RGB'); a=np.array(im).astype(int)
    print(f"\n=== {name} {im.size} ===")
    out[name]={}
    for label,(x0,y0,x1,y1) in ZONES[name].items():
        zone=a[y0:y1+1, x0:x1+1]
        # sample centre fill color
        cy,cx=zone.shape[0]//2, zone.shape[1]//2
        dark=(zone[:,:,0]<90)&(zone[:,:,1]<90)&(zone[:,:,2]<90)
        dys,dxs=np.where(dark)
        if len(dxs)==0:
            print(f"{label}: zone x{x0}-{x1} y{y0}-{y1} fill~{tuple(zone[cy,cx])} NO DARK"); continue
        # row split
        ysorted=sorted(set(dys.tolist())); rows=[]; cur=[ysorted[0]]
        for y in ysorted[1:]:
            if y-cur[-1]<=2: cur.append(y)
            else: rows.append(cur); cur=[y]
        rows.append(cur)
        rowinfo=[]
        for rr in rows:
            m=np.isin(dys,rr); xx=dxs[m]
            rowinfo.append({'y_rel':[int(min(rr)),int(max(rr))],'x_rel':[int(xx.min()),int(xx.max())],'h':int(max(rr)-min(rr)+1)})
        tx0,tx1=int(dxs.min()),int(dxs.max()); w=x1-x0+1
        print(f"{label}: zone w{w} h{y1-y0+1} fill~{tuple(zone[cy,cx])} | text rel x{tx0}-{tx1} leftMargin={tx0} rightMargin={w-1-tx1} centreOff={(tx0+tx1)/2-(w-1)/2:.1f} rows={rowinfo}")
        out[name][label]={'zone':[x0,y0,x1,y1],'text_rel_x':[tx0,tx1],'rows':rowinfo}
json.dump(out, open(BASE+'text-measure-20261026/measure-zones.json','w'), indent=1)
