import sys, json, numpy as np, cv2
from PIL import Image
from skimage.morphology import skeletonize
K=4
def load(src):
    im = Image.open(src).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM)
    w,h = im.size
    return im, np.array(im.resize((w*K,h*K), Image.LANCZOS)).astype(int), w, h
def rdp(pts, eps):
    pts=np.array(pts,float).reshape(-1,1,2).astype(np.float32)
    return cv2.approxPolyDP(pts, eps, False).reshape(-1,2)
def smooth(p,w=3):
    p=np.array(p,float)
    if len(p)<2*w+2: return p
    q=p.copy()
    for i in range(w,len(p)-w): q[i]=p[i-w:i+w+1].mean(0)
    return q
def trace_skeleton(sk):
    """return list of polylines (list of (x,y)) from skeleton bool image"""
    sk = sk.copy().astype(np.uint8)
    H,W = sk.shape
    ys,xs = np.nonzero(sk)
    pts=set(zip(xs.tolist(),ys.tolist()))
    def nb(p):
        x,y=p
        return [(x+dx,y+dy) for dx in(-1,0,1) for dy in(-1,0,1) if (dx or dy) and (x+dx,y+dy) in pts]
    deg={p:len(nb(p)) for p in pts}
    nodes={p for p,d in deg.items() if d!=2}
    visited=set()
    paths=[]
    def walk(start,nxt):
        path=[start,nxt]; prev=start; cur=nxt
        while cur not in nodes:
            ns=[n for n in nb(cur) if n!=prev and n not in path[-3:]]
            if not ns: break
            # prefer 4-neighbors
            ns.sort(key=lambda n: abs(n[0]-cur[0])+abs(n[1]-cur[1]))
            prev,cur=cur,ns[0]; path.append(cur)
            if len(path)>200000: break
        return path
    seen_edges=set()
    for n in list(nodes):
        for m in nb(n):
            e=(n,m)
            if e in seen_edges: continue
            p=walk(n,m)
            seen_edges.add((p[0],p[1])); seen_edges.add((p[-1],p[-2]))
            for q in p: visited.add(q)
            paths.append(p)
    # loops with no nodes
    for p in pts:
        if p not in visited:
            q=[p]; prev=None; cur=p
            while True:
                visited.add(cur)
                ns=[n for n in nb(cur) if n not in visited]
                if not ns: break
                cur=ns[0]; q.append(cur)
            paths.append(q+[q[0]])
    return paths
def run(src, prefix, icons=None):
    im,a,w,h=load(src)
    R,G,B=a[...,0],a[...,1],a[...,2]
    mx=a.max(2); mn=a.min(2)
    white=(mn>238)
    blue=(B>190)&(B-R>50)&(G>140)&(R<175)&(mx-mn>50)
    pink=(R>170)&(R-G>50)&(R-B>20)
    gray=(~white)&(~blue)&(~pink)&(mx-mn<45)&(mx<235)
    # pieces
    bm=cv2.morphologyEx(blue.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    cs,_=cv2.findContours(bm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    pieces=[]
    pm=np.zeros(bm.shape,np.uint8)
    from skimage import measure
    Rf=cv2.GaussianBlur(a[...,0].astype(np.float32),(0,0),1.2*K/2)
    for c in cs:
        if cv2.contourArea(c)<(30*K)**2*0.3: continue
        cv2.drawContours(pm,[c],-1,1,-1)
        x,y,ww,hh=cv2.boundingRect(c)
        x0,y0=max(x-6,0),max(y-6,0); x1,y1=min(x+ww+6,Rf.shape[1]),min(y+hh+6,Rf.shape[0])
        sub=Rf[y0:y1,x0:x1]
        best=None
        for ct in measure.find_contours(sub,150.0):
            if len(ct)<20: continue
            ar=abs(cv2.contourArea(ct[:,::-1].astype(np.float32).reshape(-1,1,2)))
            if best is None or ar>best[0]: best=(ar,ct)
        ct=best[1]
        pts=np.stack([ct[:,1]+x0,ct[:,0]+y0],1)
        ap=rdp(pts,0.22*K)
        P=(ap+0.5)/K
        if np.allclose(P[0],P[-1]): P=P[:-1]
        n_=len(P); out_=P.copy()
        for i in range(n_):
            u=P[i-1]-P[i]; v=P[(i+1)%n_]-P[i]
            lu,lv=np.linalg.norm(u),np.linalg.norm(v)
            if lu<8 or lv<8: continue
            ang=np.degrees(np.arccos(np.clip(u@v/(lu*lv),-1,1)))
            if ang<25:
                bis=(u/lu+v/lv); bis/=np.linalg.norm(bis)
                out_[i]=P[i]-bis*2.8
        pieces.append(out_.tolist())
    pm_d=cv2.dilate(pm,np.ones((4*K,4*K),np.uint8))
    # inside-piece non-blue (text, grain line)
    inner=(pm>0)&(~blue)
    # outside gray
    icon_polys=[]
    if icons:
        from skimage import measure as _m
        lumf=cv2.GaussianBlur(a.mean(2).astype(np.float32),(0,0),0.7*K/2)
        for (ix0,iy0,ix1,iy1) in icons:
            X0,Y0,X1,Y1=int(ix0*K),int(iy0*K),int(ix1*K),int(iy1*K)
            sub=np.pad(lumf[Y0:Y1,X0:X1],1,constant_values=255)
            for ct in _m.find_contours(sub,200.0):
                if len(ct)<12: continue
                ap=rdp(np.stack([ct[:,1]-1+X0,ct[:,0]-1+Y0],1),0.2*K)
                icon_polys.append(((ap+0.5)/K).tolist())
            gray[Y0:Y1,X0:X1]=False
    g=(gray&(pm_d==0)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(g,connectivity=8)
    linesmask=np.zeros_like(g); textmask=np.zeros_like(g)
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        wn,hn=ww/K,hh/K
        istext = max(wn,hn)<28 or (4<=hn<=17 and wn<=140 and ar/(ww*hh)>=0.13)
        if istext: textmask[lab==i]=1
        else: linesmask[lab==i]=1
    sk=skeletonize(cv2.dilate(linesmask,np.ones((3,3),np.uint8))>0)
    paths=trace_skeleton(sk)
    polys=[]
    for p in paths:
        if len(p)<3*K: continue
        ap=rdp(smooth(p,4),0.3*K)
        polys.append((ap/K).tolist())
    # pink dashes
    pk=pink.astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(pk,connectivity=8)
    dashes=[]
    n,lab,st,_=cv2.connectedComponentsWithStats(pk,connectivity=8)
    for i in range(1,n):
        if st[i][4]<3*K: continue
        m=cv2.dilate((lab==i).astype(np.uint8),np.ones((3,3),np.uint8))
        sk2=skeletonize(m>0)
        for p in trace_skeleton(sk2):
            if len(p)<2: continue
            ap=rdp(smooth(p),0.5*K)
            dashes.append((ap/K).tolist())
    # text clusters: gray small comps + cyan comps + inner-white
    cy=((B>200)&(B-R>38)&(R<205)&(mn<228)&(~pink)).astype(np.uint8)
    cy=cy&(pm_d==0)
    tm=(textmask|cy)
    tm=cv2.dilate(tm,cv2.getStructuringElement(cv2.MORPH_RECT,(int(4.2*K),int(2.2*K))))
    n,lab,st,_=cv2.connectedComponentsWithStats(tm,connectivity=8)
    texts=[]
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        m=(lab==i)&((textmask|cy)>0)
        if m.sum()<4*K: continue
        ys,xs=np.nonzero(m)
        col=a[ys,xs].mean(0).tolist()
        texts.append(dict(bbox=[xs.min()/K,ys.min()/K,(xs.max()+1)/K,(ys.max()+1)/K],color=[round(c) for c in col],kind='out'))
    # inside piece text (white) + grain lines
    wm=((inner&(a[...,0]>150))).astype(np.uint8)
    wm=wm&(pm>0)
    # erode piece border zone away
    pe=cv2.erode(pm,np.ones((int(2.5*K),int(2.5*K)),np.uint8))
    wm=wm&pe
    wd=cv2.dilate(wm,cv2.getStructuringElement(cv2.MORPH_RECT,(int(3.5*K),int(3.5*K))))
    n,lab,st,_=cv2.connectedComponentsWithStats(wd,connectivity=8)
    grains=[]
    for i in range(1,n):
        m=(lab==i)&(wm>0)
        if m.sum()<3*K: continue
        ys,xs=np.nonzero(m)
        bb=[xs.min()/K,ys.min()/K,(xs.max()+1)/K,(ys.max()+1)/K]
        col=a[ys,xs].mean(0).tolist()
        texts.append(dict(bbox=bb,color=[round(c) for c in col],kind='in',npx=int(m.sum())))
    pe2=cv2.erode(pm,np.ones((5*K,5*K),np.uint8)); gm=((a[...,1]<189)&(a[...,0]<156)&(pe2>0)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(gm,connectivity=8)
    grains=[]
    for i in range(1,n):
        if max(st[i][2],st[i][3])<8*K: continue
        ys,xs=np.nonzero(lab==i)
        pts=np.stack([xs,ys],1).astype(np.float32)
        vx,vy,x0,y0=cv2.fitLine(pts,cv2.DIST_L2,0,0.01,0.01).flatten()
        t=(pts-[x0,y0])@[vx,vy]
        p1=np.array([x0,y0])+t.min()*np.array([vx,vy]); p2=np.array([x0,y0])+t.max()*np.array([vx,vy])
        dv=np.array([vx,vy])
        def ext(p,sgn):
            q=p.copy()
            for _ in range(120*K):
                nq=q+sgn*dv*1.0
                x,y=int(round(nq[0])),int(round(nq[1]))
                if not(0<=x<a.shape[1] and 0<=y<a.shape[0]): break
                px=a[y,x]
                if px[0]<165 and px[1]<190 and px.min()<200: q=nq
                else: break
            return q
        p1=ext(p1,-1); p2=ext(p2,1)
        grains.append((p1/K).tolist()+(p2/K).tolist()+[float(a[ys,xs].mean(0)[0]),float(a[ys,xs].mean(0)[1]),float(a[ys,xs].mean(0)[2]),int(len(xs))/K])
    lum=a.mean(2)
    lm=(linesmask>0)
    ln=int(sk.sum())
    cov=float(((255-lum[lm&(pm_d==0)])/(255-np.percentile(lum[lm],3))).sum())/max(ln,1)
    sc2=dict(line_core=float(np.percentile(lum[lm],3)),line_width_native=cov/K*1.0, text_core=float(np.percentile(lum[(textmask>0)],3)) if textmask.sum() else None,
        cyan_core=a[cy>0][np.argsort(a[cy>0].sum(1))[:max(1,int((cy>0).sum()*0.03))]].mean(0).round().tolist() if cy.sum() else None)
    # sample colors
    sc=dict(blue=a[blue].mean(0).round().tolist(), gray=a[gray&(pm_d==0)&(linesmask>0)].mean(0).round().tolist() if linesmask.sum() else None,
        pink=a[pink].mean(0).round().tolist() if pink.sum() else None)
    for i,t in enumerate(texts): t['id']=i
    json.dump(dict(w=w,h=h,pieces=pieces,polys=polys,dashes=dashes,texts=texts,grains=grains,icons=icon_polys,colors=sc,stats=sc2),open(prefix+'.json','w'))
    # annotated overlay
    ov=cv2.cvtColor(np.array(im.resize((w*2,h*2),Image.LANCZOS)),cv2.COLOR_RGB2BGR)
    for t in texts:
        b=[int(v*2) for v in t['bbox']]
        cv2.rectangle(ov,(b[0]-1,b[1]-1),(b[2]+1,b[3]+1),(0,0,255) if t['kind']=='out' else (0,160,0),1)
        cv2.putText(ov,str(t['id']),(b[0],max(10,b[1]-2)),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,200),1)
    cv2.imwrite(prefix+'_ann.png',ov)
    print(sc2,len(grains),'grains');print(len(pieces),'pieces',len(polys),'polys',len(dashes),'dashes',len(texts),'texts',sc)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)>3 else None)
