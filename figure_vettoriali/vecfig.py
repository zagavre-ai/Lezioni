import sys,json,subprocess,io,os,html,re
import numpy as np, cv2, vtracer
from PIL import Image, ImageFont
FB='/root/.fonts/Figtree-Bold.ttf'; FR='/root/.fonts/Figtree-Regular.ttf'
if not os.path.exists(FR): FR=FB
def ocr(img,psm=11,lang='ita'):
    cv2.imwrite('/tmp/_o.png',img)
    r=subprocess.run(['tesseract','/tmp/_o.png','-','--psm',str(psm),'-l',lang,'tsv'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
    out=[]
    for l in r.stdout.split('\n')[1:]:
        p=l.split('\t')
        if len(p)<12 or not p[11].strip(): continue
        try: c=float(p[10])
        except: continue
        out.append(dict(x=int(p[6]),y=int(p[7]),w=int(p[8]),h=int(p[9]),t=p[11],c=c))
    return out
def words(up,minc=55,rots=(0,'btt','ttb')):
    H,W0=up.shape[:2]; res=[]
    for r in rots:
        if r==0: im=up
        elif r=='btt': im=cv2.rotate(up,cv2.ROTATE_90_CLOCKWISE)
        else: im=cv2.rotate(up,cv2.ROTATE_90_COUNTERCLOCKWISE)
        for w in ocr(im):
            if w['c']<minc: continue
            rx,ry,rw,rh=w['x'],w['y'],w['w'],w['h']
            if r==0: b=(rx,ry,rw,rh)
            elif r=='btt': b=(ry,H-rx-rw,rh,rw)
            else: b=(W0-ry-rh,rx,rh,rw)
            res.append(dict(x=b[0],y=b[1],w=b[2],h=b[3],t=w['t'],c=w['c'],rot=r))
    res.sort(key=lambda a:-a['c']); keep=[]
    for a in res:
        ok=True
        for k in keep:
            ix=max(0,min(a['x']+a['w'],k['x']+k['w'])-max(a['x'],k['x'])); iy=max(0,min(a['y']+a['h'],k['y']+k['h'])-max(a['y'],k['y']))
            if ix*iy>0.3*min(a['w']*a['h'],k['w']*k['h']): ok=False;break
        if ok: keep.append(a)
    return keep
def textcolor(up,b):
    x,y,w,h=b; roi=up[max(0,y):y+h,max(0,x):x+w].reshape(-1,3).astype(int)
    if len(roi)==0: return '#000000'
    g=roi.sum(1); k=max(1,len(roi)//6); idx=np.argsort(g)[:k]; c=np.median(roi[idx],0).astype(int)
    return '#%02x%02x%02x'%(c[2],c[1],c[0])
def textsvg(w,S,col,bold=False):
    f=ImageFont.truetype(FB if bold else FR,100); bb=f.getbbox(w['t']); asc=f.getmetrics()[0]
    th=bb[3]-bb[1]; tw=bb[2]-bb[0]
    horiz=w['rot']==0
    Hh=w['h'] if horiz else w['w']; L=w['w'] if horiz else w['h']
    fs=100*Hh/th; fs=min(fs,100*L/tw*1.5)
    k=fs/100; X0=-bb[0]*k; top=(asc-bb[1])*k   # ink-top to baseline
    t=html.escape(w['t']); common=f'font-family="Figtree" font-weight="{700 if bold else w.get("wt",400)}" font-size="{fs/S:.2f}" textLength="{L/S:.2f}" lengthAdjust="spacingAndGlyphs" fill="{col}"'
    if horiz: return f'<text x="{(w["x"]+X0)/S:.2f}" y="{(w["y"]+top)/S:.2f}" {common}>{t}</text>'
    if w['rot']=='ttb': return f'<text transform="translate({(w["x"]+w["w"]-top)/S:.2f},{w["y"]/S:.2f}) rotate(90)" x="{X0/S:.2f}" y="0" {common}>{t}</text>'
    return f'<text transform="translate({(w["x"]+top)/S:.2f},{(w["y"]+w["h"])/S:.2f}) rotate(-90)" x="{X0/S:.2f}" y="0" {common}>{t}</text>'

def crop_ocr(img,wl,psm=7):
    cv2.imwrite('/tmp/_c.png',img)
    r=subprocess.run(['tesseract','/tmp/_c.png','-','--psm',str(psm),'-l','ita','-c','tessedit_char_whitelist='+wl,'tsv'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
    best=('',0)
    for l in r.stdout.split('\n')[1:]:
        p=l.split('\t')
        if len(p)>=12 and p[11].strip():
            try: c=float(p[10])
            except: continue
            best=(best[0]+p[11].strip(),min(best[1],c) if best[0] else c)
    return best
def blue_mask(up):
    b,g,r=[up[:,:,i].astype(int) for i in range(3)]
    return (((b-r)>45)&((g-r)>25)).astype(np.uint8)
def find_blue_labels(up,S,wl='0123456789,.startSTART'):
    m=blue_mask(up); items=[]; used=np.zeros_like(m)
    for kx,ky,mode in ((S*2,S*0.6,'h'),(S*0.6,S*2,'v')):
        d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_RECT,(int(kx)*2+1,int(ky)*2+1)))
        n,lab,st,_=cv2.connectedComponentsWithStats(d)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            sub=(m[y:y+h,x:x+w]*(lab[y:y+h,x:x+w]==i)); 
            if sub.sum()<S*S*6: continue
            ys,xs=np.nonzero(sub)
            if len(xs)==0: continue
            bx,by,bw,bh=xs.min()+x,ys.min()+y,xs.max()-xs.min()+1,ys.max()-ys.min()+1
            if used[by:by+bh,bx:bx+bw].sum()>0.5*sub.sum(): continue
            if bw<S*3 or bh<S*3: continue
            if max(bw,bh)>S*60: continue
            pad=S*3
            crop=up[max(0,by-pad):by+bh+pad,max(0,bx-pad):bx+bw+pad].copy()
            cm=m[max(0,by-pad):by+bh+pad,max(0,bx-pad):bx+bw+pad]
            gray=np.where(cm>0,0,255).astype(np.uint8)   # clean black-on-white from the blue mask
            gray=cv2.copyMakeBorder(gray,20,20,20,20,cv2.BORDER_CONSTANT,value=255)
            orients=[0] if bw>=bh*0.8 and mode=='h' else []
            if bh>bw*0.8: orients+=['btt','ttb']
            if mode=='h' and 0 not in orients: orients=[0]+orients
            cand=None
            for o in orients:
                g=gray if o==0 else cv2.rotate(gray,cv2.ROTATE_90_CLOCKWISE if o=='btt' else cv2.ROTATE_90_COUNTERCLOCKWISE)
                t,c=crop_ocr(g,wl)
                t=t.strip()
                if re.fullmatch(r'\d+([,.]\d+)?|start',t.lower()) and c>=40:
                    if cand is None or c>cand[1]: cand=(t.lower() if t.lower()=='start' else t,c,o)
            if cand:
                items.append(dict(x=int(bx),y=int(by),w=int(bw),h=int(bh),t=cand[0],c=cand[1],rot=cand[2],col='blue'))
                used[by:by+bh,bx:bx+bw]=1
    return items

def trace_binary(mask,col,S,filter_speckle=6,corner=60,length=3.0):
    # mask uint8 0/1, returns svg path elements (scaled to /S) in colour col
    img=np.where(mask>0,0,255).astype(np.uint8)
    img=cv2.cvtColor(img,cv2.COLOR_GRAY2RGBA)
    c=vtracer.Config(clustering='binary',mode='spline',filter_speckle=filter_speckle,corner_threshold=corner,length_threshold=length,path_precision=2,splice_threshold=45)
    svg=c.convert_pixels(img.tobytes(),img.shape[1],img.shape[0])
    paths=re.findall(r'<path d="([^"]+)"[^>]*fill="([^"]+)"[^>]*?(?:transform="translate\(([^)]*)\)")?[^>]*/>',svg)
    out=[]
    for d,fill,tr in paths:
        if fill.lower() in ('#000000','#000'):
            out.append((d,tr))
    return out
def rot_item(n,poly_fn,S=4):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    m=blue_mask(up); ys,xs=np.nonzero(m); k=poly_fn(xs/S,ys/S); xs,ys=xs[k],ys[k]
    P=np.stack([xs,ys],1).astype(np.float64); c=P.mean(0); u,sv,vt=np.linalg.svd(P-c,full_matrices=False)
    ax=vt[0]; 
    if ax[1]>0: ax=-ax
    ang=float(np.degrees(np.arctan2(ax[1],ax[0]))); pr=(P-c)@ax; pq=(P-c)@np.array([-ax[1],ax[0]])
    return dict(cx=float(c[0])/S,cy=float(c[1])/S,L=float(pr.max()-pr.min())/S,H=float(pq.max()-pq.min())/S,ang=ang,pts=(xs,ys),rot='free',col='blue')
def build(name,src,labels,S=4,dark_thr=215,dark_thr2=185,dark_thr3=105,gauss=0.8,blue_col=None,dark_col='#2b2b2b',mid_col='#808080',extra_svg='',speckle=8,erase_pad=2,keep_dark_mask=None,mid_xmax=None,halo=0,adaptive=None,adapt_x=None):
    im=cv2.imread(src); H0,W0=im.shape[:2]
    up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    if gauss: up=cv2.GaussianBlur(up,(0,0),gauss)
    bm0=blue_mask(up); gray0=cv2.cvtColor(up,cv2.COLOR_BGR2GRAY)
    er=np.zeros(gray0.shape,np.uint8)   # pixels to erase
    for l in labels:
        if l['rot']=='free':
            tmp=np.zeros_like(er); tmp[l['pts'][1],l['pts'][0]]=1; er|=cv2.dilate(tmp,np.ones((9,9),np.uint8))
        else:
            pad=S*1; y0=max(0,l['y']-pad); x0=max(0,l['x']-pad)
            box=np.zeros_like(er); box[y0:l['y']+l['h']+pad,x0:l['x']+l['w']+pad]=1
            if l.get('col')=='blue': er|=(box&cv2.dilate(bm0,np.ones((5,5),np.uint8)))
            else: er|=(box&(gray0<235).astype(np.uint8))
    er=cv2.dilate(er,np.ones((erase_pad*2+1,erase_pad*2+1),np.uint8))
    up2=up.copy(); up2[er>0]=255
    bm=blue_mask(up2); gray=cv2.cvtColor(up2,cv2.COLOR_BGR2GRAY)
    # text colour: core of label pixels; line colour: remaining blue pixels
    lm=np.zeros(er.shape,np.uint8)
    for l in labels:
        if l.get('col')=='blue' and l['rot']!='free': lm[l['y']:l['y']+l['h'],l['x']:l['x']+l['w']]=1
        elif l['rot']=='free': lm[l['pts'][1],l['pts'][0]]=1
    def medcol(mask,dark=True):
        px=up[mask>0]
        if len(px)==0: return '#1E8ACB'
        idx=np.argsort(px.sum(1))[:max(1,len(px)*4//10)]; c=np.median(px[idx],0)
        return '#%02x%02x%02x'%(int(c[2]),int(c[1]),int(c[0]))
    text_blue=medcol(bm0&lm); 
    if blue_col is None: blue_col=medcol(bm0&(1-lm)) if (bm0&(1-lm)).sum()>50 else text_blue
    parts=[]
    def layer(mask,col):
        for d,tr in trace_binary(mask,col,S,filter_speckle=speckle):
            if tr: tx,ty=[float(v) for v in tr.split(',')]; t=f' transform="translate({tx/S:.2f},{ty/S:.2f}) scale({1/S})"'
            else: t=f' transform="scale({1/S})"'
            parts.append(f'<path d="{d}" fill="{col}"{t}/>')
    gm=((gray<dark_thr2)&(bm==0)).astype(np.uint8); dk=((gray<dark_thr3)&(bm==0)).astype(np.uint8)
    if adaptive:
        bl,Cc=adaptive; gg=cv2.GaussianBlur(gray,(0,0),1.5)
        gm=(cv2.adaptiveThreshold(gg,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,bl,Cc)>0)&(gray<246)&(bm==0); gm=gm.astype(np.uint8)
    if mid_xmax: gm[:,int(mid_xmax*S):]=0
    if adapt_x:
        xmin,bl_,C_,sg_=adapt_x; gg=cv2.GaussianBlur(gray,(0,0),sg_)
        ad=((cv2.adaptiveThreshold(gg,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,bl_,C_)>0)&(gray<244)&(bm==0)).astype(np.uint8)
        gm[:,int(xmin*S):]=ad[:,int(xmin*S):]
    if halo: gm=(gm&(1-cv2.dilate(dk,np.ones((halo,halo),np.uint8)))).astype(np.uint8)
    layer(gm,mid_col); layer(dk,dark_col); layer(bm,blue_col)
    txt=[]
    for l in labels:
        col=l.get('col_hex') or (text_blue if l.get('col')=='blue' else l.get('dcol','#3a3a3a'))
        bold=l.get('bold',l.get('col')=='blue')
        if l['rot']=='free':
            f=ImageFont.truetype(FB if bold else FR,100); bb=f.getbbox(l['t']); asc=f.getmetrics()[0]; th=bb[3]-bb[1]; tw=bb[2]-bb[0]
            fs=100*l['H']/th; fs=min(fs,100*l['L']/tw*1.5); k=fs/100
            txt.append(f'<text transform="translate({l["cx"]:.2f},{l["cy"]:.2f}) rotate({l["ang"]:.2f})" x="{(-l["L"]/2-bb[0]*k):.2f}" y="{(-l["H"]/2+(asc-bb[1])*k):.2f}" font-family="Figtree" font-weight="{700 if bold else 400}" font-size="{fs:.2f}" textLength="{l["L"]:.2f}" lengthAdjust="spacingAndGlyphs" fill="{col}">{html.escape(l["t"])}</text>')
        elif not l.get('skip'): txt.append(textsvg(l,S,col,bold=bold))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W0} {H0}" width="{W0}" height="{H0}"><rect width="{W0}" height="{H0}" fill="#fff"/>'+''.join(parts)+extra_svg+''.join(txt)+'</svg>'
    open(name,'w').write(svg); return svg
def render(svg,png,scale=1,bg='white'):
    from playwright.sync_api import sync_playwright
    m=re.search(r'viewBox="0 0 (\d+) (\d+)"',open(svg).read()); w,h=int(m[1]),int(m[2])
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=scale)
        pg.goto('file://'+os.path.abspath(svg)); pg.screenshot(path=png); b.close()

def blue_groups(up,S,minarea=6):
    m=blue_mask(up); out=[]
    d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_RECT,(int(S*1.2)*2+1,int(S*0.5)*2+1)))
    n,lab,st,_=cv2.connectedComponentsWithStats(d)
    for i in range(1,n):
        x,y,w,h,a=st[i]; sub=m[y:y+h,x:x+w]*(lab[y:y+h,x:x+w]==i)
        ys,xs=np.nonzero(sub)
        if len(xs)<minarea*S*S/4: continue
        out.append(dict(x=int(xs.min()+x),y=int(ys.min()+y),w=int(xs.max()-xs.min()+1),h=int(ys.max()-ys.min()+1)))
    out.sort(key=lambda g:(g['y']//(S*15),g['x']))
    return out
def annotate(src,S,groups,out):
    im=cv2.imread(src); up=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    for i,g in enumerate(groups):
        x,y,w,h=[v*2//S for v in (g['x'],g['y'],g['w'],g['h'])]
        cv2.rectangle(up,(x-2,y-2),(x+w+2,y+h+2),(0,0,255),1); cv2.putText(up,str(i),(x,max(10,y-4)),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    cv2.imwrite(out,up)

def mk(G,spec,rot=0):
    """spec: list of (text, [ids]) or (text,[ids],rot,extra) -> labels"""
    L=[]
    for s in spec:
        t,ids=s[0],s[1]; r=s[2] if len(s)>2 else rot; ex=s[3] if len(s)>3 else {}
        x0=min(G[i]['x'] for i in ids); y0=min(G[i]['y'] for i in ids); x1=max(G[i]['x']+G[i]['w'] for i in ids); y1=max(G[i]['y']+G[i]['h'] for i in ids)
        L.append(dict(x=x0,y=y0,w=x1-x0,h=y1-y0,t=t,rot=r,col='blue',**ex))
    return L

def propose(n,S=4,minh=16,dark_words=False):
    src=f'/home/user/w/figs/{n}.png'; im=cv2.imread(src); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    G=blue_groups(up,S)
    G=[g for g in G if max(g['w'],g['h'])>=minh*S*0.9 or (g['h']>=12*S and g['w']>=3*S and False)]
    # merge
    changed=True
    def near(a,b):
        ox=min(a['x']+a['w'],b['x']+b['w'])-max(a['x'],b['x']); oy=min(a['y']+a['h'],b['y']+b['h'])-max(a['y'],b['y'])
        gx=-ox; gy=-oy; m=max(min(a['h'],b['h']),min(a['w'],b['w']))*0.6
        if oy>0.5*min(a['h'],b['h']) and gx<m: return True
        if ox>0.3*min(a['w'],b['w']) and gy<0.6*min(a['h'],b['h']) and ((a['h']>a['w']*1.1 and b['h']>b['w']*0.5) or (b['h']>b['w']*1.1 and a['h']>a['w']*0.5)) and max(a['h'],b['h'])<S*90 and min(a['w'],b['w'])<S*40: return True
        return False
    groups=[dict(g,ids=[i]) for i,g in enumerate(G)]
    while changed:
        changed=False
        for i in range(len(groups)):
            for j in range(i+1,len(groups)):
                a,b=groups[i],groups[j]
                if near(a,b):
                    x0=min(a['x'],b['x']);y0=min(a['y'],b['y']);x1=max(a['x']+a['w'],b['x']+b['w']);y1=max(a['y']+a['h'],b['y']+b['h'])
                    groups[i]=dict(x=x0,y=y0,w=x1-x0,h=y1-y0,ids=a['ids']+b['ids']); del groups[j]; changed=True; break
            if changed: break
    m=blue_mask(up); items=[]
    for g in groups:
        bx,by,bw,bh=g['x'],g['y'],g['w'],g['h']; pad=S*3
        cm=m[max(0,by-pad):by+bh+pad,max(0,bx-pad):bx+bw+pad]
        gray=cv2.copyMakeBorder(np.where(cm>0,0,255).astype(np.uint8),20,20,20,20,cv2.BORDER_CONSTANT,value=255)
        cands=[]
        for o in ([0] if bw>=bh*0.9 else [0,'btt','ttb']):
            gg=gray if o==0 else cv2.rotate(gray,cv2.ROTATE_90_CLOCKWISE if o=='btt' else cv2.ROTATE_90_COUNTERCLOCKWISE)
            t,c=crop_ocr(gg,'0123456789,.startSTART')
            if t: cands.append((c,t,o))
        cands.sort(reverse=True)
        t,o=(cands[0][1],cands[0][2]) if cands else ('?',0)
        items.append(dict(x=bx,y=by,w=bw,h=bh,t=t.lower() if t.lower()=='start' else t,rot=o,col='blue'))
    items.sort(key=lambda a:(a['y']//(S*25),a['x']))
    # dark words
    D=[]
    if dark_words:
        gimg=up.copy(); gimg[blue_mask(up)>0]=255
        for w in words(gimg,minc=80,rots=(0,)):
            if len(w['t'])>=3 and re.search('[A-Za-zàèéìòù]{3}',w['t']): D.append(dict(x=w['x'],y=w['y'],w=w['w'],h=w['h'],t=w['t'],rot=0,col='dark'))
    a=cv2.resize(im,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
    allI=items+D
    for i,g in enumerate(allI):
        x,y,w,h=[int(v*1.5/S) for v in (g['x'],g['y'],g['w'],g['h'])]
        cv2.rectangle(a,(x-1,y-1),(x+w+1,y+h+1),(0,0,255),1); cv2.putText(a,str(i),(x,max(10,y-3)),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    cv2.imwrite(f'/home/user/w/vec/{n}_p.png',a)
    json.dump(allI,open(f'/home/user/w/vec/{n}_items.json','w'))
    print(' '.join(f"{i}:{g['t']}{'' if g['rot']==0 else '/'+str(g['rot'])}" for i,g in enumerate(allI)))
    return allI

def groups2(n,S=4,r=4,maxdim=95,mind=14):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    m=blue_mask(up); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r*S//2*2+1,2*r*S//2*2+1)))
    nn,lab,st,_=cv2.connectedComponentsWithStats(d)
    G=[]
    for i in range(1,nn):
        x,y,w,h,a=st[i]; sub=m[y:y+h,x:x+w]*(lab[y:y+h,x:x+w]==i); ys,xs=np.nonzero(sub)
        if len(xs)==0: continue
        bx,by,bw,bh=int(xs.min()+x),int(ys.min()+y),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)
        pts=np.stack([xs+x,ys+y],1).astype(np.float32); (cx,cy),(rw,rh),ang=cv2.minAreaRect(pts)
        G.append(dict(x=bx,y=by,w=bw,h=bh,fill=float(len(xs))/(bw*bh),ang=float(ang),rw=float(rw),rh=float(rh)))
    G.sort(key=lambda g:(g['y']//(S*40),g['x']))
    return G,up
def sheet(n,G,up,S=4,out=None,tile=150,cols=10):
    rows=(len(G)+cols-1)//cols; H=tile+24
    sh=np.full((rows*H,cols*tile,3),255,np.uint8)
    for i,g in enumerate(G):
        pad=S*3; c=up[max(0,g['y']-pad):g['y']+g['h']+pad,max(0,g['x']-pad):g['x']+g['w']+pad]
        sc=min((tile-4)/c.shape[0],(tile-4)/c.shape[1]); c=cv2.resize(c,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
        r,cc=divmod(i,cols); sh[r*H+22:r*H+22+c.shape[0],cc*tile+2:cc*tile+2+c.shape[1]]=c
        cv2.putText(sh,f"{i} {g['w']//S}x{g['h']//S}",(cc*tile+2,r*H+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    cv2.imwrite(out,sh); return sh.shape

def inkbox(n,region,S=4,thr=170):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    x0,y0,x1,y1=[int(v*S) for v in region]; roi=up[y0:y1,x0:x1]; g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY)
    mk=(g<thr)&(blue_mask(roi)==0); ys,xs=np.nonzero(mk)
    if len(xs)==0: raise Exception('no ink '+str(region))
    return dict(x=int(xs.min()+x0),y=int(ys.min()+y0),w=int(xs.max()-xs.min()+1),h=int(ys.max()-ys.min()+1))

def dark_groups(n,S=2,thr=170,hmax=40,wmax=500):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    g=cv2.cvtColor(up,cv2.COLOR_BGR2GRAY); m=((g<thr)&(blue_mask(up)==0)).astype(np.uint8)
    d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_RECT,(int(S*9),int(S*5))))
    nn,lab,st,_=cv2.connectedComponentsWithStats(d); G=[]
    for i in range(1,nn):
        x,y,w,h,a=st[i]
        if h/S>hmax or w/S>wmax or h/S<7: continue
        sub=m[y:y+h,x:x+w]*(lab[y:y+h,x:x+w]==i); ys,xs=np.nonzero(sub)
        if len(xs)<10*S*S: continue
        bx,by,bw,bh=int(xs.min()+x),int(ys.min()+y),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)
        G.append(dict(x=bx//S,y=by//S,w=bw//S,h=bh//S))   # original px
    G.sort(key=lambda g:(g['y']//30,g['x']))
    return G,im
def dsheet(n,G,im,out,tile=200,cols=6):
    rows=(len(G)+cols-1)//cols; H=tile//2+24
    sh=np.full((rows*H,cols*tile,3),255,np.uint8)
    for i,g in enumerate(G):
        p=4; c=im[max(0,g['y']-p):g['y']+g['h']+p,max(0,g['x']-p):g['x']+g['w']+p]
        sc=min((tile-4)/c.shape[1],(tile//2-4)/c.shape[0],4); c=cv2.resize(c,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
        r,cc=divmod(i,cols); sh[r*H+20:r*H+20+c.shape[0],cc*tile+2:cc*tile+2+c.shape[1]]=c
        cv2.putText(sh,f"{i} {g['w']}x{g['h']}@{g['x']},{g['y']}",(cc*tile+2,r*H+13),cv2.FONT_HERSHEY_SIMPLEX,0.38,(0,0,255),1)
    cv2.imwrite(out,sh)

def build_color(name,src,labels,S=3,gauss=0.6,speckle=10,color_precision=5,layer_diff=20,corner=60,extra_svg='',erase_thr=130,erase_pad=3,dcol='#1a1a1a',blue_sep=False,drop_base=False,bg='#ffffff',norm_bg=None,bg_cut=238,hier='stacked',flat=None,line_thr=110,flat_k=7,blue_thr=None,bcol_dark=False,bright_thr=95,flat_white=236,flat_med=15,flat_minlen=0):
    """labels: dicts in original px (x,y,w,h,t,rot,col[,thr]) -> text removed (inpaint), rest traced in colour"""
    im=cv2.imread(src); H0,W0=im.shape[:2]
    up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    if gauss: up=cv2.GaussianBlur(up,(0,0),gauss)
    gray=cv2.cvtColor(up,cv2.COLOR_BGR2GRAY); bm=blue_mask(up)
    er=np.zeros(gray.shape,np.uint8)
    for l in labels:
        if l.get('noerase'): continue
        x0,y0,x1,y1=[int(v*S) for v in (l['x']-3,l['y']-2,l['x']+l['w']+3,l['y']+l['h']+2)]
        box=np.zeros_like(er); box[max(0,y0):y1,max(0,x0):x1]=1
        if l.get('col')=='blue': er|=box&cv2.dilate(bm,np.ones((5,5),np.uint8))
        elif l.get('light'): er|=box&(gray>l.get('thr',200)).astype(np.uint8)
        else: er|=box&(gray<l.get('thr',erase_thr)).astype(np.uint8)
    er=cv2.dilate(er,np.ones((erase_pad*2+1,erase_pad*2+1),np.uint8))
    bl_paths=''
    if blue_sep:
        if blue_thr:
            ub=up.astype(int); bm2=(((ub[:,:,0]-ub[:,:,2])>blue_thr[0])&((ub[:,:,1]-ub[:,:,2])>blue_thr[1])&(gray<blue_thr[2])).astype(np.uint8)
        else: bm2=blue_mask(up)
        bm2=cv2.morphologyEx(bm2,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
        ub=up.astype(int); bright=(bm2>0)&((ub[:,:,0]-ub[:,:,2])>bright_thr)
        classes=[bright.astype(np.uint8)] if not blue_thr else [bright.astype(np.uint8),((bm2>0)&~bright).astype(np.uint8)]
        for mk_ in classes:
            px=up[mk_>0]
            if len(px)==0: continue
            bc=np.median(px[np.argsort(-(px[:,0].astype(int)-px[:,2].astype(int)))[:max(1,len(px)//3)]],0) if mk_ is classes[0] else np.median(px[np.argsort(px.astype(int).sum(1))[:max(1,len(px)*4//10)]],0)
            bcol='#%02x%02x%02x'%(int(bc[2]),int(bc[1]),int(bc[0]))
            for d,tr in trace_binary(mk_&(1-(er>0)).astype(np.uint8),bcol,S,filter_speckle=6):
                bl_paths+=f'<path d="{d}" fill="{bcol}" transform="scale({1/S})"/>' if not tr else ''
        er=er|cv2.dilate(bm2,np.ones((7,7),np.uint8))
    up2=cv2.inpaint(up,er,4,cv2.INPAINT_TELEA)
    if norm_bg:
        k=np.array([255.0/norm_bg[2],255.0/norm_bg[1],255.0/norm_bg[0]]); up2=np.clip(up2.astype(float)*k,0,255).astype(np.uint8); up2[up2.min(2)>=bg_cut]=255
    flat_lines=''
    if flat:
        g2=cv2.cvtColor(up2,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(up2,cv2.COLOR_BGR2HSV)
        lm=((g2<line_thr)&(hsv[:,:,1]<90)).astype(np.uint8)
        lm=cv2.morphologyEx(lm,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
        if flat_minlen:
            nn_,lb_,st_,_=cv2.connectedComponentsWithStats(lm); keep_=np.zeros(nn_,bool)
            keep_[1:]=np.maximum(st_[1:,2],st_[1:,3])>=flat_minlen*S
            lm=keep_[lb_].astype(np.uint8)
        for l_ in labels:  # nessuna 'linea' dentro le scritte cancellate: restano solo residui dell'inpainting
            if l_.get('noerase'): continue
            lm[max(0,int((l_['y']-3)*S)):int((l_['y']+l_['h']+3)*S),max(0,int((l_['x']-3)*S)):int((l_['x']+l_['w']+3)*S)]=0
        for d,tr in trace_binary(lm,'#2b2b2b',S,filter_speckle=8):
            flat_lines+=f'<path d="{d}" fill="#2b2b2b" transform="scale({1/S})"/>' if not tr else ''
        base=cv2.inpaint(up2,cv2.dilate(lm,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA)
        up2=cv2.GaussianBlur(base,(0,0),flat*S/3); cv2.imwrite('/tmp/flat_full.png',up2)
    if flat:
        sm=cv2.resize(up2,None,fx=0.25,fy=0.25,interpolation=cv2.INTER_AREA).reshape(-1,3).astype(np.float32)
        K=flat_k; crit=(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,40,0.5)
        _,_,cent=cv2.kmeans(sm,K,None,crit,3,cv2.KMEANS_PP_CENTERS)
        d=np.stack([((up2.astype(np.float32)-c_)**2).sum(2) for c_ in cent],0); lab_=d.argmin(0)
        lab_=lab_.astype(np.uint8)
        wk=int(np.argmin([((c_-255)**2).sum() for c_ in cent]))
        g0=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY); hs0=cv2.cvtColor(base,cv2.COLOR_BGR2HSV)
        lab_[(g0>flat_white)&(hs0[:,:,1]<40)]=wk      # il bianco dell'originale resta bianco (niente alone)
        if isinstance(flat_med,tuple):               # (mediana sinistra, mediana destra, x di taglio in px originali)
            a_=cv2.medianBlur(lab_,flat_med[0]); b_=cv2.medianBlur(lab_,flat_med[1]); xs_=int(flat_med[2]*S); lab_=np.concatenate([a_[:,:xs_],b_[:,xs_:]],1)
        else: lab_=cv2.medianBlur(lab_,flat_med)            # toglie puntini isolati dei tratteggi
        order=np.argsort(-np.array([(lab_==k).sum() for k in range(K)]))
        flat_body=''
        for k in order:
            col='#%02x%02x%02x'%(int(cent[k][2]),int(cent[k][1]),int(cent[k][0]))
            mk=(lab_==k).astype(np.uint8); mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
            if k!=order[0]: mk=cv2.dilate(mk,np.ones((5,5),np.uint8))
            for dd,tr in trace_binary(mk,col,S,filter_speckle=30):
                flat_body+=f'<path d="{dd}" fill="{col}"/>' if not tr else ''
        body=flat_body; svg=None
    else:
        rgba=cv2.cvtColor(up2,cv2.COLOR_BGR2RGBA)
        c=vtracer.Config(clustering='color-cluster',hierarchical=hier,mode='spline',filter_speckle=speckle,color_precision=color_precision,layer_difference=layer_diff,corner_threshold=corner,length_threshold=3.0,path_precision=2,splice_threshold=45)
        svg=c.convert_pixels(rgba.tobytes(),rgba.shape[1],rgba.shape[0])
        body=re.search(r'<svg[^>]*>(.*)</svg>',svg,re.S).group(1)
    if not flat:
        body=re.sub(r'(<path[^>]*d="M0,0C[^"]*"[^>]*fill=")#[0-9A-Fa-f]{6}(")',r'\1#FFFFFF\2',body,count=1)
        body=re.sub(r'(<path[^>]*fill=")#[0-9A-Fa-f]{6}("[^>]*d="M0,0C)',r'\1#FFFFFF\2',body,count=1)
    if norm_bg:
        m=[norm_bg[0]/255,norm_bg[1]/255,norm_bg[2]/255]
        flt=f'<defs><filter id="nb" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m[0]:.4f} 0 0 0 0  0 {m[1]:.4f} 0 0 0  0 0 {m[2]:.4f} 0 0  0 0 0 1 0"/></filter></defs>'
        body=flt+f'<g filter="url(#nb)"><g transform="scale({1/S})">'+body+'</g>'+bl_paths+'</g>'
    else: body=f'<g transform="scale({1/S})">'+body+'</g>'+bl_paths
    body+=flat_lines
    txt=[]
    for l in labels:
        if l.get('skip'): continue
        col=l.get('col_hex') or dcol; bold=l.get('bold',False)
        ll=dict(l); 
        for k in ('x','y','w','h'): ll[k]=l[k]*S
        txt.append(textsvg(ll,S,col,bold=bold) if l['rot']!='free' else '')
    out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W0} {H0}" width="{W0}" height="{H0}"><rect width="{W0}" height="{H0}" fill="{bg}"/>'+body+extra_svg+''.join(txt)+'</svg>'
    open(name,'w').write(out); return out
