"""Regolarizza i tratteggi: unisce i trattini tracciati in catene e applica un vero stroke-dasharray.
uso: python3 regdash.py figN.svg colore_stroke [maxgap]"""
import re, sys, math, statistics as st
def parse(d):
    out=[]
    for m in re.finditer(r'M([^M]*)',d):
        pts=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',m.group(1))]
        if pts: out.append(pts)
    return out
def plen(p): return sum(math.dist(p[i],p[i+1]) for i in range(len(p)-1))
RED=None
def redok(a,b):
    if RED is None: return True
    n=max(2,int(math.dist(a,b)/0.5)); ok=0
    for i in range(n+1):
        x=a[0]+(b[0]-a[0])*i/n; y=a[1]+(b[1]-a[1])*i/n
        hit=False
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                X,Y=int(round(x))+dx,int(round(y))+dy
                if 0<=X<RED.shape[1] and 0<=Y<RED.shape[0] and RED[Y,X]: hit=True
        ok+=hit
    return ok/(n+1)>=0.8
def chains(pieces,maxgap):
    left=[p for p in pieces]; res=[]
    while left:
        left.sort(key=lambda p:-plen(p))
        cur=left.pop(0)
        for end in (0,1):
            if end==1: cur=cur[::-1]
            while True:
                tail=cur[-1]; dv=(tail[0]-cur[max(0,len(cur)-3)][0],tail[1]-cur[max(0,len(cur)-3)][1])
                best=None
                for i,p in enumerate(left):
                    for rev in (0,1):
                        q=p[::-1] if rev else p
                        g=math.dist(tail,q[0])
                        if g>maxgap or not redok(tail,q[0]): continue
                        v=(q[0][0]-tail[0],q[0][1]-tail[1]); w=(q[-1][0]-q[0][0],q[-1][1]-q[0][1])
                        def ang(a,b):
                            na,nb=math.hypot(*a),math.hypot(*b)
                            if na<1e-6 or nb<1e-6: return 0
                            return math.degrees(math.acos(max(-1,min(1,(a[0]*b[0]+a[1]*b[1])/na/nb))))
                        if ang(dv,v)>25 or ang(dv,w)>40: continue
                        nd=math.hypot(*dv) or 1
                        if abs(v[0]*dv[1]-v[1]*dv[0])/nd>1.6: continue
                        if best is None or g<best[0]: best=(g,i,q)
                if not best: break
                left.pop(best[1]); cur=cur+best[2]
            if end==0: cur=cur[::-1] if False else cur
        res.append(cur)
    return res
def smooth(p,k=2):
    if len(p)<5: return p
    o=[p[0]]
    for i in range(1,len(p)-1):
        a=max(0,i-k); b=min(len(p),i+k+1); o.append((sum(x for x,_ in p[a:b])/(b-a),sum(y for _,y in p[a:b])/(b-a)))
    o.append(p[-1]); return o
def run(path,color,maxgap=7.0,dash=None,period=None,src=None):
    global RED
    if src:
        import numpy as np; from PIL import Image
        a=np.array(Image.open(src).convert('RGB')).astype(int); RED=((a[:,:,0]-a[:,:,1])>60)&((a[:,:,0]-a[:,:,2])>40)
    s=open(path).read()
    m=re.search(r'<path fill="none" stroke="%s"([^>]*?) d="([^"]*)"/>'%color,s)
    if not m: print('nessun path',color); return
    attrs,d=m.group(1),m.group(2)
    pcs=parse(d)
    lens=[plen(p) for p in pcs if plen(p)>0.3]
    ch=chains(pcs,maxgap)
    # periodo: distanze fra inizi di trattini consecutivi nelle catene lunghe
    starts=[]
    for p in pcs: starts.append(p[0])
    per=[]
    for p in pcs:
        d_=[math.dist(p[0],q[0]) for q in pcs if q is not p and 0.5<math.dist(p[0],q[0])<8]
        if d_: per.append(min(d_))
    P=period or st.median(per); D=dash or min(st.median(lens),P*0.7)
    segs=[]
    for c in ch:
        if plen(c)<2*P and len(c)<3: segs.append(c); continue
        c=smooth(c,1)
        (x0,y0),(x1,y1)=c[0],c[-1]; L=math.dist(c[0],c[-1])
        if L>6 and max(abs((x1-x0)*(y0-y)-(x0-x)*(y1-y0))/L for x,y in c)<1.3: c=[c[0],c[-1]]
        segs.append(c)
    dd=' '.join('M'+' L'.join('%.2f,%.2f'%q for q in c) for c in segs)
    attrs=re.sub(r' stroke-linecap="[^"]*"','',attrs)
    new='<path fill="none" stroke="%s"%s stroke-linecap="butt" stroke-dasharray="%.2f %.2f" d="%s"/>'%(color,attrs,D,P-D,dd)
    s=s[:m.start()]+new+s[m.end():]
    open(path,'w').write(s); print(path,color,'catene',len(ch),'periodo %.2f trattino %.2f'%(P,D))
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 7.0)
