from PIL import Image
import numpy as np, os, json
BASE=os.path.expanduser('~/workspace/mochiichao-work/ui-art/')
# (file, scale_to_full, panels: label -> (x0,y0,x1,y1) in image coords, inset)
CASES={
 'v32': ('mochiichao-main-menu-phi-fade-v32.png', 1.0, {'CONTINUE':(300,788,900,898),'NEW GAME':(300,918,900,988),'SETTINGS':(300,1008,900,1078),'BACK TO TITLE':(300,1098,900,1168)}, 8),
 'proof': ('menu-perfect-verification-proof-20261026.gif', 2.0, {'CONTINUE':(150,394,450,449),'NEW GAME':(150,459,450,494),'SETTINGS':(150,504,450,539),'BACK TO TITLE':(150,549,450,584)}, 4),
 'matched': ('menu-v32-rise-fade-sine-matched.gif', 2.0, {'CONTINUE':(150,394,450,449),'NEW GAME':(150,459,450,494),'SETTINGS':(150,504,450,539),'BACK TO TITLE':(150,549,450,584)}, 4),
 'render': ('perfect-menu-render-cloudfix2-seeded-20261026.png', 600/192, {'CONTINUE':(99,435,290,470),'NEW GAME':(99,478,290,500),'SETTINGS':(99,507,290,529),'BACK TO TITLE':(99,536,290,558)}, 3),
}
out={}
for name,(fn,scale,panels,inset) in CASES.items():
    im=Image.open(BASE+fn)
    if name=='matched': im.seek(0)
    im=im.convert('RGB'); a=np.array(im).astype(int)
    print(f"\n=== {name} scale_to_full={scale:.3f} ===")
    out[name]={}
    for label,(x0,y0,x1,y1) in panels.items():
        ix0,iy0,ix1,iy1=x0+inset,y0+inset,x1-inset,y1-inset
        zone=a[iy0:iy1+1, ix0:ix1+1]
        dark=(zone[:,:,0]<100)&(zone[:,:,1]<100)&(zone[:,:,2]<100)
        h=iy1-iy0+1
        bands={}
        if label=='CONTINUE':
            bands={'label':(0,int(h*0.55)),'sublabel':(int(h*0.55),h)}
        else:
            bands={'label':(0,h)}
        info={}
        for bname,(by0,by1) in bands.items():
            sub=dark[by0:by1]
            dys,dxs=np.where(sub)
            if len(dxs)==0: info[bname]=None; continue
            # row split for height
            ysorted=sorted(set(dys.tolist())); rows=[]; cur=[ysorted[0]]
            for y in ysorted[1:]:
                if y-cur[-1]<=2: cur.append(y)
                else: rows.append(cur); cur=[y]
            rows.append(cur)
            # main row = tallest
            main=max(rows,key=len)
            m=np.isin(dys,main); xx=dxs[m]
            # full-scale values: margin = (inset + dx) * scale ; panel full width 600
            info[bname]={
              'margin_full': round((inset+int(xx.min()))*scale,1),
              'right_full': round((600-(inset+int(xx.max())))*scale,1) if False else round(( (x1-x0+1) - (inset+int(xx.max())) )*scale,1),
              'centre_off_full': round((((inset+int(xx.min()))+(inset+int(xx.max())))/2 - (x1-x0+1)/2)*scale,1),
              'glyph_h_full': round((max(main)-min(main)+1)*scale,1),
              'text_w_full': round((int(xx.max())-int(xx.min())+1)*scale,1),
              'y_top_full': round((y0+inset+int(min(main)))*scale,1) if name!='render' else round((int(min(main)))*scale,1),
            }
            # cursor: leftmost cluster in label band (gap-separated dark x groups)
            if bname=='label':
                xs_sorted=sorted(set(dxs.tolist()))
                # find gap >4px in the main row's x set
                mxs=sorted(set(xx.tolist())); groups=[]; cur=[mxs[0]]
                for x in mxs[1:]:
                    if x-cur[-1]<=4: cur.append(x)
                    else: groups.append(cur); cur=[x]
                groups.append(cur)
                info[bname]['x_groups']=[(int(g[0]),int(g[-1])) for g in groups]
        print(f"{label}: {json.dumps(info)}")
        out[name][label]=info
json.dump(out, open(BASE+'text-measure-20261026/measure-full.json','w'), indent=1)
