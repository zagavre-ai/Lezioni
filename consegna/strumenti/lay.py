import numpy as np
from PIL import Image, ImageDraw
CW,CH=1324,631  # default; sovrascrivibile      # content box
PT=44.0             # target line pitch (px) -> em ~ 33
def _cc(m,B=6):
    H,W=m.shape; h,w=(H+B-1)//B,(W+B-1)//B
    g=np.zeros((h,w),bool)
    for y in range(h):
        for x in range(w):
            g[y,x]=m[y*B:(y+1)*B,x*B:(x+1)*B].sum()>=6
    seen=np.zeros_like(g); out=[]
    for y in range(h):
        for x in range(w):
            if g[y,x] and not seen[y,x]:
                st=[(y,x)]; seen[y,x]=True; ys=[];xs=[]
                while st:
                    a,b=st.pop(); ys.append(a); xs.append(b)
                    for da in(-1,0,1):
                        for db in(-1,0,1):
                            c,d=a+da,b+db
                            if 0<=c<h and 0<=d<w and g[c,d] and not seen[c,d]: seen[c,d]=True; st.append((c,d))
                out.append((min(xs)*B,min(ys)*B,(max(xs)+1)*B,(max(ys)+1)*B))
    return out
def load(path):
    im=Image.open(path).convert('RGB'); rgb=np.array(im).astype(int)
    R,G,Bc=rgb[:,:,0],rgb[:,:,1],rgb[:,:,2]
    pink=(R>235)&(G>180)&(G<232)&(Bc>180)&(abs(G-Bc)<25)&(R-G>22)
    gold=(R>140)&(G>100)&(G<180)&(Bc<80)&(R-G<70)
    d=ImageDraw.Draw(im)
    for x0,y0,x1,y1 in _cc(pink):
        w,h=x1-x0,y1-y0
        if w<60 or h<40 or pink[y0:y1,x0:x1].mean()<0.05: continue
        if 0.7<w/h<1.4 and w<260:      # QR + scritta AUDIOLETTURA sotto
            d.rectangle((x0-10,y0-10,x1+10,y1+85),fill='white')
        else:
            d.rectangle((x0-8,y0-8,x1+8,y1+8),fill='white')
    for x0,y0,x1,y1 in _cc(gold):
        w,h=x1-x0,y1-y0
        if w>150 and 20<h<90 and w/h>3.0 and gold[y0:y1,x0:x1].mean()>0.45:   # pulsante ENTRA NEL TESTO
            d.rectangle((x0-12,y0-12,x1+12,y1+12),fill='white')
    return im
def _bands_1d(a,gap):
    xs=np.where(a.sum(0)>=2)[0]
    if len(xs)==0: return []
    out=[]; s=p=xs[0]
    for x in xs[1:]:
        if x-p>gap: out.append([s,p]); s=x
        p=x
    out.append([s,p])
    ch=True
    while ch and len(out)>1:
        ch=False
        for i,(x0,x1) in enumerate(out):
            if x1-x0<90:
                cand=[]
                if i>0: cand.append((x0-out[i-1][1],i-1))
                if i<len(out)-1: cand.append((out[i+1][0]-x1,i+1))
                g,j=min(cand)
                if g<=130:
                    out[j]=[min(out[j][0],x0),max(out[j][1],x1)]; out.pop(i); ch=True; break
    return out
def bands_of(im, gap=40, rgap=26):
    a=np.array(im.convert('L'))<170
    rgb=np.array(im).astype(int)
    pink=(rgb[:,:,0]>215)&(rgb[:,:,1]>110)&(rgb[:,:,1]<200)&(rgb[:,:,2]>110)&(abs(rgb[:,:,1]-rgb[:,:,2])<35)&(rgb[:,:,0]-rgb[:,:,1]>35)
    rows=np.where(a.sum(1)>=2)[0]
    blocks=[]; s=p=rows[0]
    for y in rows[1:]:
        if y-p>rgap: blocks.append((s,p)); s=y
        p=y
    blocks.append((s,p))
    res=[]
    for bi,(ya,yb) in enumerate(blocks):
        if yb-ya<18: continue
        sub=a[ya:yb+1]
        for x0,x1 in _bands_1d(sub,gap):
            if pink[ya:yb+1,x0:x1+1].sum()>300 and x1-x0<500: continue
            ys=np.where(a[ya:yb+1,x0:x1+1].sum(1)>=1)[0]
            if a[ya:yb+1,x0:x1+1].sum()<2500: continue   # briciole: numeri di riga isolati, resti di etichette
            res.append((x0,x1,ya+ys.min(),ya+ys.max(),bi))
    return res,a
def pitch(a,x0,x1,y0,y1):
    sub=a[y0:y1+1,x0:x1+1]
    w=sub.shape[1]
    if sub.shape[0]>250:
        p=sub.sum(1).astype(float); p-=p.mean()
        ac=np.correlate(p,p,'full')[len(p)-1:]
        hi=min(96,len(ac))
        seg=ac[30:hi]; mx=seg.max()
        k=30+next(i for i in range(1,len(seg)-1) if seg[i]>=0.7*mx and seg[i]>=seg[i-1] and seg[i]>=seg[i+1])
        if 31<k<94 and ac[k]>0.25*ac[0]: return float(k)
    r=sub.sum(1)>=max(2,0.012*w)
    starts=[];prev=False;gap=0
    for y,v in enumerate(r):
        if v and not prev: starts.append(y)
        prev=v
    # unisci run separati da <4px (accenti)
    d=[b-a_ for a_,b in zip(starts,starts[1:]) if 22<=b-a_<=100]
    if len(d)>=2: return float(np.median(d))
    return 50.0
def lay_slide(im):
    """ritorna lista di schermate: dict(canvas=PIL RGB, info) ; info per rapporto"""
    bs,a=bands_of(im)
    info=[]
    items=[]
    for (x0,x1,y0,y1,bi) in bs:
        w=x1-x0+1; h=y1-y0+1
        pt=pitch(a,x0,x1,y0,y1) if w>200 else 50.0
        items.append(dict(x0=x0,x1=x1,y0=y0,y1=y1,w=w,h=h,pt=pt,bi=bi))
    byarea=sorted(items,key=lambda d:-d['w']*d['h'])
    if len(items)>1 and byarea[0]['w']<800 and byarea[1]['w']>0.7*byarea[0]['w'] and byarea[0]['bi']==byarea[1]['bi']:
        main=None; sec=sorted(items,key=lambda d:(d['bi'],d['x0']))
    else:
        main=byarea[0]
        stack=sorted([d for d in items if d is main or d['w']>=0.6*main['w']],key=lambda d:d['y0'])
        sec=[d for d in items if d not in stack]
        sec.sort(key=lambda d:(d['bi'],d['x0']))
    def crop(d,s,pad=6):
        c=im.crop((max(0,d['x0']-pad),max(0,d['y0']-pad),min(im.width,d['x1']+pad+1),min(im.height,d['y1']+pad+1)))
        return c.resize((max(1,round(c.width*s)),max(1,round(c.height*s))),Image.LANCZOS)
    screens=[]
    if main is not None:
        parts=[];pp=[]
        for d in stack:
            s=min((CW-8)/(d['w']+12),PT/d['pt'],1.3); parts.append(crop(d,s)); pp.append(round(float(d['pt']*s),1))
        W=max(p.width for p in parts); Ht=sum(p.height for p in parts)+14*(len(parts)-1)
        mc=Image.new('RGB',(W,Ht),'white'); y=0
        for p in parts: mc.paste(p,((W-p.width)//2,y)); y+=p.height+14
        screens.append(dict(img=mc,kind='testo',pitch=min(pp)))
        info.append(('testo',pp,min(pp)))
    if sec:
        sc=[]
        for d in sec:
            ss=min((CW-8)/(d['w']+12),PT/d['pt'],1.3)
            sc.append([d,ss])
        # righe
        rows=[];cur=[]
        for d,ss in sc:
            if cur and cur[-1][0]['bi']!=d['bi']:
                rows.append(cur); cur=[]
            tot=sum((x[0]['w']+12)*x[1] for x in cur)+(d['w']+12)*ss+30*len(cur)
            if cur and tot>CW-8:
                f=(CW-8)/tot
                if f>=0.9:
                    for x in cur: x[1]*=f
                    ss*=f; cur.append([d,ss]); continue
                rows.append(cur); cur=[[d,ss]]
            else: cur.append([d,ss])
        if cur: rows.append(cur)
        imgs=[]
        for r in rows:
            cs=[crop(d,ss) for d,ss in r]
            rw=sum(c.width for c in cs)+30*(len(cs)-1); rh=max(c.height for c in cs)
            row=Image.new('RGB',(rw,rh),'white'); x=0
            for c in cs: row.paste(c,(x,0)); x+=c.width+30
            imgs.append(row)
            info.append(('laterale',[round(ss,2) for d,ss in r],[round(d['pt']*ss,1) for d,ss in r]))
        W=max(i.width for i in imgs); Ht=sum(i.height for i in imgs)+24*(len(imgs)-1)
        can=Image.new('RGB',(W,Ht),'white'); y=0
        for i in imgs: can.paste(i,((W-i.width)//2,y)); y+=i.height+24
        screens.append(dict(img=can,kind='note' if main is not None else 'testo',pitch=min(info[-1][2])))
    return screens,info
