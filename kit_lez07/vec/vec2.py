"""Figura raster -> SVG: testo vero (Figtree), righe e riquadri geometrici, disegni tracciati in curve, fotografie incorporate."""
import sys,os,json,base64,io,re
import numpy as np,cv2,pytesseract,vtracer
from PIL import Image,ImageFont
MEDIA='/home/user/w/pptx/ppt/media/'
FONT={'r':'/root/.fonts/Figtree-Regular.ttf','b':'/root/.fonts/Figtree-Bold.ttf','m':'/root/.fonts/Figtree-Medium.ttf'}
_F={}
def font(w,s):
    k=(w,s)
    if k not in _F: _F[k]=ImageFont.truetype(FONT[w],s)
    return _F[k]
def load(n):
    p=MEDIA+n
    return cv2.imread(p,cv2.IMREAD_COLOR)
def b64png(img):
    ok,buf=cv2.imencode('.png',img); return 'data:image/png;base64,'+base64.b64encode(buf).decode()
def ocr_words(bgr,scale=3,psm=11,lang='ita',minconf=30):
    g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
    big=cv2.resize(g,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    d=pytesseract.image_to_data(big,lang=lang,config=f'--psm {psm}',output_type=pytesseract.Output.DICT)
    W=[]
    for i,t in enumerate(d['text']):
        t=t.strip()
        if not t or float(d['conf'][i])<minconf: continue
        x,y,w,h=[d[k][i]/scale for k in('left','top','width','height')]
        W.append({'t':t,'x':x,'y':y,'w':w,'h':h,'c':float(d['conf'][i])})
    return W
def inkmask(bgr,thr=170):
    g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY); return g<thr
def word_mask(sub):
    g=cv2.cvtColor(sub,cv2.COLOR_BGR2GRAY).astype(np.float32)
    bgv=float(np.median(np.concatenate([g[0,:],g[-1,:],g[:,0],g[:,-1]])))
    dev=np.abs(g-bgv); thr=0.45*dev.max() if dev.max()>25 else 1e9
    return dev>thr,bgv
def word_style(bgr,wd):
    x,y,w,h=[int(round(v)) for v in(wd['x'],wd['y'],wd['w'],wd['h'])]
    x0,y0=max(x-2,0),max(y-2,0); sub=bgr[y0:y+h+2,x0:x+w+2]
    ink,bgv=word_mask(sub)
    if ink.sum()<4: return (20,20,20),0.0
    g=cv2.cvtColor(sub,cv2.COLOR_BGR2GRAY).astype(np.float32); dev=np.abs(g-bgv)
    TEAL=np.array([170,176,126],np.float32); notteal=np.linalg.norm(sub.astype(np.float32)-TEAL,axis=2)>40
    ink=ink&notteal if (ink&notteal).sum()>=4 else ink
    sel=ink&(dev>=np.percentile(dev[ink],72)); col=tuple(int(v) for v in np.median(sub[sel],axis=0)[::-1])
    if bgv>200:
        k0=ink&(dev>=np.percentile(dev[ink],70)); c0=np.median(sub[k0],axis=0)[::-1]; hs=cv2.cvtColor(np.uint8([[c0[::-1]]]),cv2.COLOR_BGR2HSV)[0,0]
        if hs[2]<170:
            col=tuple(int(v) for v in c0) if (c0.max()-c0.min())>=30 else (int(c0.mean()),)*3
    if bgv>200 and sum(col)/3>110 and (max(col)-min(col))<40:
        k=ink&(dev>=np.percentile(dev[ink],85)); col=tuple(int(v) for v in np.median(sub[k],axis=0)[::-1])
        if sum(col)/3>110: col=(25,25,40)
    dt=cv2.distanceTransform(ink.astype(np.uint8),cv2.DIST_L2,3); sk=dt[dt>0]
    th=2*np.percentile(sk,90) if len(sk) else 0
    return col,th/max(h,1)
def line_shear(bgr,ws):
    """inclinazione (corsivo) della riga: massimizza la varianza della proiezione dopo il taglio"""
    x0=int(min(w['x'] for w in ws))-1; x1=int(max(w['x']+w['w'] for w in ws))+2
    y0=int(min(w['y'] for w in ws))-1; y1=int(max(w['y']+w['h'] for w in ws))+2
    sub=bgr[max(y0,0):y1,max(x0,0):x1]; ink,_=word_mask(sub); ink=ink.astype(np.uint8)
    if ink.sum()<30 or ink.shape[0]<6: return 0.0
    best=(0,0.0)
    for sh in np.linspace(-0.35,0.35,15):
        M=np.float32([[1,sh,-sh*ink.shape[0]/2],[0,1,0]]); r=cv2.warpAffine(ink,M,(ink.shape[1]+ink.shape[0],ink.shape[0]))
        v=r.sum(axis=0).astype(float); sc=(v**2).sum()
        if sc>best[0]: best=(sc,sh)
    return best[1]
def rgb(c): return '#%02x%02x%02x'%c
S_ref={}
def build_text(bgr,words):
    S_ref.clear()
    words=sorted(words,key=lambda w:(w['y']+w['h']/2))
    lines=[]
    for w in words:
        cy=w['y']+w['h']/2
        for L in lines:
            if abs(L['cy']-cy)<0.45*max(L['h'],w['h']): L['w'].append(w); L['cy']=np.mean([v['y']+v['h']/2 for v in L['w']]); L['h']=max(L['h'],w['h']); break
        else: lines.append({'w':[w],'cy':cy,'h':w['h']})
    out=[]; capf=font('r',100); cap=capf.getbbox('H',anchor='ls'); caph=cap[3]-cap[1]
    L2=[]
    for L in lines:
        ws_=sorted(L['w'],key=lambda w:w['x']); cur=[ws_[0]]
        for w in ws_[1:]:
            if w['x']-(cur[-1]['x']+cur[-1]['w'])>2.2*max(L['h'],8): L2.append({'ws':cur,'h':max(v['h'] for v in cur)}); cur=[w]
            else: cur.append(w)
        L2.append({'ws':cur,'h':max(v['h'] for v in cur)})
    lines=L2
    from collections import Counter
    hc=Counter(round(L['h']) for L in lines if len(L['ws'])>=2); H0=hc.most_common(1)[0][0] if hc else None
    for L in lines:
        ws=L['ws']
        st=[word_style(bgr,w) for w in ws]
        longest=int(np.argmax([len(w['t']) for w in ws])); col=st[longest][0]
        cols=[c for c,_ in st]
        bold=float(np.median([t for _,t in st]))>0.165
        wt='b' if bold else 'r'; f=font(wt,100)
        sizes=[100*w['w']/max(f.getbbox(w['t'],anchor='ls')[2]-f.getbbox(w['t'],anchor='ls')[0],1) for w in ws]
        big=[z for z,w in zip(sizes,ws) if len(w['t'])>=3] or sizes
        S=float(np.median(big))
        if all(len(w['t'])<=2 for w in ws) and any(not c.isalpha() for w in ws for c in w['t']): S=S_ref.get('v') or 100*float(np.median([w['h'] for w in ws]))/caph
        elif H0 and abs(L['h']-H0)<=0.2*H0 and len(ws)<=2 and len(''.join(w['t'] for w in ws))<12:
            S=S_ref.get('v',S)
        else: S_ref['v']=S if (H0 and abs(L['h']-H0)<=0.2*H0 and len(ws)>=3) else S_ref.get('v',S)
        sh=line_shear(bgr,ws) if (len(ws)>=2 or len(ws[0]['t'])>=5) else 0.0
        kk=S/100; base=[w['y']+w['h']-f.getbbox(w['t'],anchor='ls')[3]*kk for w in ws if len(w['t'])>=3]
        yb=float(np.median(base)) if base else None
        for wi,w in enumerate(ws):
            l,t,r,b=f.getbbox(w['t'],anchor='ls'); k=S/100; xx=w['x']-l*k
            if len(w['t'])<=2 and w['t'].isalpha() and 0<wi<len(ws)-1:
                g0=ws[wi-1]['x']+ws[wi-1]['w']; g1=ws[wi+1]['x']; gw=(r-l)*k
                if g1-g0>gw: xx=(g0+g1)/2-gw/2-l*k
            out.append({'t':w['t'],'x':xx,'y':(yb if (yb is not None and len(w['t'])>=3) else w['y']+w['h']-b*k),'size':S,'len':w['w'],'bold':bold,'col':(cols[ws.index(w)] if len(w['t'])>=3 else col),'sh':sh})
    return out
def erase_text(bgr,words,pad=2):
    m=np.zeros(bgr.shape[:2],np.uint8)
    for w in words:
        x,y,ww,hh=[int(round(v)) for v in(w['x'],w['y'],w['w'],w['h'])]
        x0,y0=max(x-pad,0),max(y-pad,0); x1,y1=min(x+ww+pad,bgr.shape[1]),min(y+hh+pad,bgr.shape[0])
        ink,_=word_mask(bgr[y0:y1,x0:x1]); m[y0:y1,x0:x1]|=ink.astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((3,3),np.uint8))
    return cv2.inpaint(bgr,m,3,cv2.INPAINT_TELEA)
def rules(bgr,minlen=90):
    """righe orizzontali/verticali nette, con posizione e spessore al sotto-pixel: (x0,y0,x1,y1,spessore,colore)"""
    g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY).astype(np.float32); bg=float(np.percentile(g,60))
    hsv0=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV)
    ink=((g<min(bg-30,190))&(hsv0[...,1]<100)).astype(np.uint8)
    R=[]
    for hor in(True,False):
        k=cv2.getStructuringElement(cv2.MORPH_RECT,(minlen,1) if hor else (1,minlen))
        op=cv2.morphologyEx(ink,cv2.MORPH_OPEN,k)
        n,lab,st,_=cv2.connectedComponentsWithStats(op,8)
        for i in range(1,n):
            x,y,w,h,a=st[i]; thick=h if hor else w; length=w if hor else h
            if thick>4 or length<minlen or a<0.9*thick*length: continue
            if hor: reg=g[max(y-2,0):y+h+2,x:x+w]; prof=np.median(reg,axis=1); off=max(y-2,0)
            else: reg=g[y:y+h,max(x-2,0):x+w+2]; prof=np.median(reg,axis=0); off=max(x-2,0)
            base=float(max(prof[0],prof[-1])); dev=np.clip(base-prof,0,None); pk=dev.max()
            if pk<25: continue
            hsv=cv2.cvtColor(bgr[y:y+h,x:x+w],cv2.COLOR_BGR2HSV).reshape(-1,3)
            if np.median(hsv[:,1])>110 and not (70<np.median(hsv[:,0])<110): continue
            idx=np.arange(len(prof)); cen=off+float((dev*idx).sum()/dev.sum())+0.5
            wid=float(dev.sum()/pk)
            sel=(bgr[y:y+h,x:x+w] if True else None).reshape(-1,3); gg=sel.sum(axis=1)
            col=tuple(int(v) for v in np.median(sel[gg<=np.percentile(gg,20)],axis=0)[::-1])
            if hor: R.append((float(x),cen,float(x+w),cen,wid,col,(x,y,w,h)))
            else: R.append((cen,float(y),cen,float(y+h),wid,col,(x,y,w,h)))
    return R
def snap(bgr,r,pad=6,thr=235):
    x,y,w,h=r; H,W=bgr.shape[:2]
    x0,y0,x1,y1=max(x-pad,0),max(y-pad,0),min(x+w+pad,W),min(y+h+pad,H)
    m=(bgr[y0:y1,x0:x1].min(axis=2)<thr); cols=m.mean(axis=0)>0.3; rows=m.mean(axis=1)>0.3
    xs=np.where(cols)[0]; ys=np.where(rows)[0]
    if len(xs)==0 or len(ys)==0: return r
    return (x0+int(xs[0]),y0+int(ys[0]),int(xs[-1]-xs[0]+1),int(ys[-1]-ys[0]+1))
def tighten(bgr,ws):
    out=[]
    for w in ws:
        x,y,ww,hh=w['x'],w['y'],w['w'],w['h']
        x0,y0=max(int(x)-2,0),max(int(y)-2,0); x1,y1=min(int(x+ww)+3,bgr.shape[1]),min(int(y+hh)+3,bgr.shape[0])
        ink,_=word_mask(bgr[y0:y1,x0:x1])
        ys,xs=np.where(ink)
        if len(xs)<3: out.append(w); continue
        n=dict(w); n['x']=float(x0+xs.min()); n['y']=float(y0+ys.min()); n['w']=float(xs.max()-xs.min()+1); n['h']=float(ys.max()-ys.min()+1); out.append(n)
    return out
def ring_dirty(bgr,w,m=4,frac=0.05,rm=None):
    x,y,ww,hh=int(w['x']),int(w['y']),int(w['w']),int(w['h']); H,W=bgr.shape[:2]
    x0,y0,x1,y1=max(x-m,0),max(y-m,0),min(x+ww+m,W),min(y+hh+m,H)
    sub=bgr[y0:y1,x0:x1].astype(np.float32); g=sub.mean(axis=2)
    bgv=np.median(np.concatenate([g[0,:],g[-1,:],g[:,0],g[:,-1]]))
    dev=np.abs(g-bgv)>45
    if rm is not None: dev=dev&~rm[y0:y1,x0:x1]
    ring=np.ones_like(dev); ring[(y-y0):(y-y0)+hh,(x-x0):(x-x0)+ww]=False
    n=ring.sum(); return n>0 and dev[ring].sum()/n>frac
def good_word(w):
    t=w['t']
    if w['c']<50 and not re.fullmatch(r'[\d.,/%+()-]+',t): return False
    if len(t)==1 and not re.fullmatch(r"[A-Za-zÀ-ú0-9&(),.:;/+\-–]",t): return False
    if len(t)==1 and w['c']<70 and not t.isalnum(): return False
    if len(t)<=2 and w['c']<70: return False
    return True
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
FILL={}
TINT=set()
def palette(res,bg,k=6,**kw):
    hsv=cv2.cvtColor(res,cv2.COLOR_BGR2HSV).reshape(-1,3); px=res.reshape(-1,3).astype(np.float32)
    P=[]
    dark=px[(px.max(axis=1)<115)&(hsv[:,1]<70)]
    if len(dark)>20:
        lum=dark.sum(axis=1); P.append(np.median(dark[lum<=np.percentile(lum,60)],axis=0)); FILL[tuple(P[-1])]=np.median(dark[lum<=np.percentile(lum,8)],axis=0)
    col=(hsv[:,1]>95)&(hsv[:,2]>75)
    sel=px[col]
    if len(sel)>60:
        sel=sel[::max(1,len(sel)//20000)]; K=min(k,max(1,len(sel)//40))
        _,lab,cen=cv2.kmeans(sel,K,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,0.5),3,cv2.KMEANS_PP_CENTERS)
        cnt=np.bincount(lab.ravel(),minlength=K)
        for i in np.argsort(-cnt):
            if cnt[i]<0.03*len(sel): continue
            pts=sel[lab.ravel()==i]; d=np.linalg.norm(pts-bg,axis=1); c=np.median(pts[d>=np.percentile(d,35)],axis=0); FILL[tuple(c)]=np.median(pts[d>=np.percentile(d,85)],axis=0)
            if any(np.linalg.norm(c-p)<42 for p in P): continue
            P.append(c)
    # tinte piatte chiare/medie (fasce, sfondi di cella): saturazione bassa-media
    flat=(hsv[:,2]>=115)&(hsv[:,2]<=252)&(hsv[:,1]>9)&(hsv[:,1]<=110)
    sel=px[flat]
    if len(sel)>400:
        sel=sel[::max(1,len(sel)//20000)]; K=min(3,max(1,len(sel)//200))
        _,lab,cen=cv2.kmeans(sel,K,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,0.5),3,cv2.KMEANS_PP_CENTERS)
        cnt=np.bincount(lab.ravel(),minlength=K)
        for i in np.argsort(-cnt):
            if cnt[i]<0.10*len(sel): continue
            c=np.median(sel[lab.ravel()==i],axis=0)
            if any(np.linalg.norm(c-p)<22 for p in P): continue
            P.append(c); FILL[tuple(c)]=c; TINT.add(tuple(c))
    return P
def potrace_pgm(img_u8):
    import subprocess,tempfile
    f=tempfile.mktemp(suffix='.pgm'); Image.fromarray(img_u8).save(f)
    r=subprocess.run(['potrace','-b','svg','-r','72','--turdsize','3','--alphamax','1.0','--opttolerance','0.25','-o','-',f],capture_output=True,text=True)
    os.remove(f); s=r.stdout; a=s.index('<g'); b=s.rindex('</g>')+4
    return s[a:b]
def trace(res,up=4,bg=None,**kw):
    TINT.clear(); H,W=res.shape[:2]
    bg=np.array([255,255,255],np.float32) if bg is None else np.array(bg,np.float32)
    P=palette(res,bg)
    px=res.astype(np.float32); sat=cv2.cvtColor(res,cv2.COLOR_BGR2HSV)[...,1]
    # distanza dal segmento bianco->colore e alfa (quanto è lontano il pixel dal bianco verso il colore)
    best=np.full((H,W),1e9,np.float32); lab=np.full((H,W),-1,np.int32); alp=np.zeros((len(P),H,W),np.float32)
    for i,c in enumerate(P):
        v=c-bg; vv=float(v@v); a=np.clip(((px-bg)@v)/vv,0,1.15); proj=bg+a[...,None]*v
        dist=np.linalg.norm(px-proj,axis=2); alp[i]=np.clip(a,0,1)
        if c.max()<115:
            L=px.mean(axis=2); dk=float(c.mean()); aa=np.clip(1.7*(255-L)/max(255-dk,1),0,1.1)
            spr=px.max(axis=2)-px.min(axis=2); ok=(sat<70)&(L<185)&(spr<30); dist=np.where(ok,0.0,1e9); alp[i]=np.clip(aa,0,1)
        if tuple(c) in TINT: dist=np.where(np.linalg.norm(px-c,axis=2)<16,0.0,1e9); alp[i]=1

        better=dist<best; best=np.where(better,dist,best); lab=np.where(better,i,lab)
    # luminosità per ordine di sovrapposizione: chiari sotto, scuri sopra
    order=sorted(range(len(P)),key=lambda i:-float(P[i].mean()))
    out=[]
    for i in order:
        m=np.where(lab==i,alp[i],0).astype(np.float32)
        # i pixel ambigui al bordo con un altro colore: tieni anche l'alfa vicino
        if tuple(P[i]) not in TINT: m=np.maximum(m,np.where((lab!=i)&(alp[i]>0.8)&(best<35),alp[i],0))
        m=cv2.GaussianBlur(m,(0,0),0.6); big=cv2.resize(m,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC)
        if (big>0.5).sum()<up*up*3: continue
        thr=0.38 if P[i].max()<115 else 0.42
        g=(255*(1-np.clip(big*(0.5/thr),0,1))).astype(np.uint8)
        body=potrace_pgm(g)
        c=tuple(int(v) for v in FILL.get(tuple(P[i]),P[i])[::-1])
        out.append(body.replace('fill="#000000"',f'fill="{rgb(c)}"'))
    return '\n'.join(out)
def vectorize(name,photos=(),words=None,psm=11,minconf=30,use_rules=True,up=4,tracekw=None,drop_words=lambda w:False,extra_words=()):
    bgr=load(name); H,W=bgr.shape[:2]; photos=[snap(bgr,p) for p in photos]
    ws=words if words is not None else [w for w in ocr_words(bgr,psm=psm,minconf=minconf) if good_word(w) and not drop_words(w)]
    # parole dentro alle fotografie non vanno ridisegnate
    def inphoto(w): 
        cx,cy=w['x']+w['w']/2,w['y']+w['h']/2
        return any(x<=cx<=x+ww and y<=cy<=y+hh for x,y,ww,hh in photos)
    ws=tighten(bgr,[w for w in ws if not inphoto(w)])
    extra_words=tighten(bgr,[dict(w,c=99) for w in extra_words])
    rm=np.zeros(bgr.shape[:2],np.uint8)
    for x0,y0,x1,y1,wid,col,(x,y,w_,h_) in rules(bgr): rm[max(y-2,0):y+h_+2,max(x-2,0):x+w_+2]=1
    rm=rm.astype(bool)
    if words is None: ws=[w for w in ws if not (len(w['t'])<=3 and ring_dirty(bgr,w,rm=rm)) and not (w['c']<80 and ring_dirty(bgr,w,frac=0.02,rm=rm))]
    ws=ws+list(extra_words)
    txt=build_text(bgr,ws)
    L=bgr.mean(axis=2); lt=bgr[L>225]
    bgc=np.median(lt,axis=0) if len(lt)>0.15*L.size else np.array([255,255,255.])
    if np.linalg.norm(bgc-255)<5: bgc=np.array([255,255,255.])
    res=erase_text(bgr,ws)
    for x,y,w,h in photos: res[y:y+h,x:x+w]=bgc.astype(np.uint8)
    R=rules(res) if use_rules else []
    mk=np.zeros(res.shape[:2],np.uint8)
    for x0,y0,x1,y1,wid,col,(x,y,w,h) in R:
        mk[max(y-1,0):y+h+1,max(x-1,0):x+w+1]=255
    if R: res=cv2.inpaint(res,mk,2,cv2.INPAINT_TELEA)
    body=trace(res,up=up,bg=bgc)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',f'<rect width="{W}" height="{H}" fill="{rgb(tuple(int(v) for v in bgc[::-1]))}"/>',f'<g transform="scale({1/up:.6f})">{body}</g>']
    g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
    for x0,y0,x1,y1,wid,col,_ in R:
        svg.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{rgb(col)}" stroke-width="{wid:.2f}"/>')
    for x,y,w,h in photos:
        svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{b64png(bgr[y:y+h,x:x+w])}" preserveAspectRatio="none"/>')
    for t in txt:
        sty=f'font-family:Figtree;font-size:{t["size"]:.2f}px;font-weight:{700 if t["bold"] else 400};'
        if t['sh']>0.17: sty+='font-style:italic;'
        tl=f' textLength="{t["len"]:.2f}" lengthAdjust="spacingAndGlyphs"' if len(t['t'])>=3 else ''
        svg.append(f'<text x="{t["x"]:.2f}" y="{t["y"]:.2f}"{tl} fill="{rgb(t["col"])}" style="{sty}">{esc(t["t"])}</text>')
    svg.append('</svg>')
    return '\n'.join(svg),txt
def render(svg_path,out_png,scale=4):
    from playwright.sync_api import sync_playwright
    s=open(svg_path).read(); m=re.search(r'viewBox="0 0 (\d+) (\d+)"',s); W,H=int(m.group(1)),int(m.group(2))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        pg=br.new_page(viewport={'width':W,'height':H},device_scale_factor=scale)
        pg.set_content(f'<html><body style="margin:0;background:#fff">{s}</body></html>'); pg.wait_for_timeout(300)
        pg.screenshot(path=out_png,clip={'x':0,'y':0,'width':W,'height':H}); br.close()
def compare(name,svg_path,out):
    bgr=load(name); H,W=bgr.shape[:2]; render(svg_path,out+'_r.png',4)
    r=cv2.imread(out+'_r.png'); o=cv2.resize(bgr,(W*4,H*4),interpolation=cv2.INTER_CUBIC)
    d=cv2.absdiff(r,o).max(axis=2); 
    cv2.imwrite(out+'_diff.png',255-np.clip(d*2,0,255).astype(np.uint8))
    return float((d>60).mean())
if __name__=='__main__':
    n=sys.argv[1]; ph=json.loads(sys.argv[2]) if len(sys.argv)>2 else []
    svg,txt=vectorize(n,photos=[tuple(p) for p in ph])
    base='/home/user/w/vec/'+n.split('.')[0]; open(base+'.svg','w').write(svg)
    print(len(txt),'parole;',len(svg)//1024,'KB;','diff>60:',round(compare(n,base+'.svg',base),4))
