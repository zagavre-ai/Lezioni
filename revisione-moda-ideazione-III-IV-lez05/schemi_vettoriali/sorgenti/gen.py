import math, random
random.seed(7)
O=[]
def A(s): O.append(s)
def f(v): return ('%.1f'%v).rstrip('0').rstrip('.')
def pts(P): return ' '.join(f(x)+','+f(y) for x,y in P)

def bez(p0,p1,p2,p3,n):
    r=[]
    for i in range(n+1):
        t=i/n;u=1-t
        r.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    return r
def catmull(P,n=14):
    r=[]
    P=[P[0]]+P+[P[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(n):
            t=k/n
            r.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in (0,1)))
    r.append(P[-2]);return r
def smooth(P): # path through points, closed=False
    Q=catmull(P,10);return 'M'+'L'.join(f(x)+','+f(y) for x,y in Q)


def hair(spine,w0,fill,dark,light,ox=0,ncurl=14,amp=0.14,nstr=9,sw=1.6,tip_wave=True,wig=14,wl=70,lobe=0.1):
    S0=catmull(spine,16);n=len(S0)
    # wiggle spine
    S=[];cum=[0]
    for a,b in zip(S0,S0[1:]): cum.append(cum[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    norms=[]
    for i,(x,y) in enumerate(S0):
        a=S0[max(i-1,0)];b=S0[min(i+1,n-1)]
        dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or 1
        norms.append((-dy/L,dx/L))
    tot=cum[-1]
    for i,(x,y) in enumerate(S0):
        t=i/(n-1);o=wig*min(1,t*3)*(0.6+0.7*t)*math.sin(cum[i]/wl*2*math.pi)
        S.append((x+norms[i][0]*o,y+norms[i][1]*o))
    norms=[]
    for i,(x,y) in enumerate(S):
        a=S[max(i-1,0)];b=S[min(i+1,n-1)]
        dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or 1
        norms.append((-dy/L,dx/L))
    def W(i):
        t=i/(n-1);return w0*(1-t**1.4)**0.9*(1+lobe*math.sin(cum[i]/wl*2*math.pi*2))+1.5
    top=[(S[i][0]+norms[i][0]*W(i),S[i][1]+norms[i][1]*W(i)) for i in range(n)]
    bot=[(S[i][0]-norms[i][0]*W(i),S[i][1]-norms[i][1]*W(i)) for i in range(n)]
    A('<path d="M%sZ" fill="%s" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/>'%('L'.join(f(x)+','+f(y) for x,y in top+bot[::-1]),fill,dark))
    # long strands
    for k in range(nstr):
        sgn=-0.85+1.7*k/(nstr-1)
        P=[]
        for i,(x,y) in enumerate(S):
            nx,ny=norms[i];w=W(i)
            o=sgn*w+0.12*w*math.sin(cum[i]/wl*2*math.pi*2+k)
            P.append((x+nx*o,y+ny*o))
        col=light if k%3==1 else dark
        A('<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"/>'%('L'.join(f(x)+','+f(y) for x,y in P),col,sw*0.8,0.8 if col==dark else 0.55))
    # ringlet cross arcs
    step=3
    i=3
    while i<n-3:
        w=W(i)
        if w>3:
            nx,ny=norms[i];x,y=S[i];tx,ty=ny,-nx
            sh=0.55*w
            Q=[(x+nx*w+tx*sh*0.0,y+ny*w),(x+nx*w*0.3+tx*sh,y+ny*w*0.3+ty*sh),(x-nx*w*0.3+tx*sh*0.2,y-ny*w*0.3+ty*sh*0.2),(x-nx*w,y-ny*w)]
            A('<path d="M%sC%s %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="0.9"/>'%(pts([Q[0]]),pts([Q[1]]),pts([Q[2]]),pts([Q[3]]),dark,sw*0.8))
            L2=[(q[0]+tx*2.6,q[1]+ty*2.6) for q in Q]
            A('<path d="M%sC%s %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="0.6"/>'%(pts([L2[0]]),pts([L2[1]]),pts([L2[2]]),pts([L2[3]]),light,sw*0.6))
        i+=step


def hair_curls(spine,w0,fill,dark,light,wig=12,wl=50,tilt=0.55,sp=0.85,nl=5,wexp=0.9):
    S0=catmull(spine,16);n=len(S0);cum=[0]
    for a,b in zip(S0,S0[1:]): cum.append(cum[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    tot=cum[-1]
    def at(sv):
        i=min(max(__import__("bisect").bisect_left(cum,sv),1),n-1);a,b=S0[i-1],S0[i];seg=cum[i]-cum[i-1] or 1;t=(sv-cum[i-1])/seg
        x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t;ang=math.atan2(b[1]-a[1],b[0]-a[0]);return x,y,ang
    L=[];sv=0.0;row=0
    while sv<tot-3:
        t=sv/tot;w=w0*(1-t**1.3)**wexp+2.5
        x,y,ang=at(sv)
        o=wig*min(1,t*3)*math.sin(sv/wl*2*math.pi)
        nx,ny=-math.sin(ang),math.cos(ang)
        if w>13:
            for sg in (-1,1):
                ph=0 if sg<0 else w*0.35
                x2,y2,a2=at(min(tot-1,sv+ph))
                L.append((x2+nx*(o+sg*0.48*w),y2+ny*(o+sg*0.48*w),a2,w*0.56))
        else:
            L.append((x+nx*o,y+ny*o,ang,w*0.8))
        sv+=max(4,w*0.55)
    for (x,y,ang,w) in reversed(L):
        deg=math.degrees(ang+tilt)
        rx=max(3,w*1.3);ry=w
        g='transform="translate(%s %s) rotate(%s)"'%(f(x),f(y),f(deg))
        A('<g %s><ellipse rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="1.4"/>'%(g,f(rx),f(ry),fill,dark))
        for k in range(nl):
            u=-0.7+1.4*k/(nl-1)
            c=light if k%2==0 else dark
            yy=ry*0.88*math.sqrt(max(0,1-u*u))
            A('<path d="M%s,%s Q%s,0 %s,%s" fill="none" stroke="%s" stroke-width="%s" opacity="%s" stroke-linecap="round"/>'%(f(u*rx),f(-yy),f(u*rx+ry*0.3),f(u*rx),f(yy),c,'1.0' if c==dark else '0.9','0.9' if c==dark else '0.7'))
        A('</g>')

def stroke(P,col,w,op=1,smoothp=True,extra=''):
    d=smooth(P) if smoothp else 'M'+'L'.join(f(x)+','+f(y) for x,y in P)
    A('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" opacity="%s" %s/>'%(d,col,w,op,extra))
def poly(P,fill,st='none',sw=2,op=1,sm=True,extra=''):
    if sm:
        Q=catmull(P+[P[0]],10)[:-1] if False else catmull(P,10)
        d='M'+'L'.join(f(x)+','+f(y) for x,y in Q)+'Z'
    else: d='M'+'L'.join(f(x)+','+f(y) for x,y in P)+'Z'
    A('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" opacity="%s" %s/>'%(d,fill,st,sw,op,extra))
def limb(P,w,fill='url(#skin)',edge='#8a5a4a'):
    d=smooth(P)
    A('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'%(d,edge,w+4))
    A('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'%(d,fill,w))

# ---------- greca ----------
def meander_pts(N,P,H):
    # unit pattern in (u in [0,N*P], v in [0,H]) ; returns polyline list
    out=[]
    a=P
    for i in range(N):
        x0=i*P
        out+= [(x0,H),(x0,0),(x0+0.72*a,0),(x0+0.72*a,0.68*H),(x0+0.30*a,0.68*H),(x0+0.30*a,0.34*H),(x0+0.50*a,0.34*H)]
        out+= [(x0+0.50*a,0.34*H),(x0+0.30*a,0.34*H)] if False else []
        out+= [(x0+0.30*a,0.34*H)] if False else []
        out+= [(x0+0.50*a,H),(x0+P,H)]
    return out
def densify(L,step=4):
    r=[L[0]]
    for a,b in zip(L,L[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1]);m=max(1,int(d/step))
        for k in range(1,m+1): r.append((a[0]+(b[0]-a[0])*k/m,a[1]+(b[1]-a[1])*k/m))
    return r
def meander2(N,P,H):
    out=[]
    for i in range(N):
        x0=i*P
        seg=[(0,H),(0,0),(0.72*P,0),(0.72*P,0.66*H),(0.3*P,0.66*H),(0.3*P,0.33*H),(0.5*P,0.33*H),(0.5*P,H),(P,H)]
        if i%2: seg=[(a_,H-b_) for a_,b_ in seg]
        out+=[(x0+a_,b_) for a_,b_ in seg]
    return out
def greca_map(mapfn,N,P,H,col,sw,rails=True,fillbg=None,rail=None,dense=False):
    rail=rail or sw*0.9
    """mapfn(u,v)->(x,y) with u in [0,N*P], v in [0,H]"""
    ml=densify((meander2 if dense else meander_pts)(N,P,H),P/6)
    d='M'+'L'.join('%s,%s'%tuple(f(c) for c in mapfn(u,v)) for u,v in ml)
    if fillbg:
        top=[mapfn(u,0) for u in [i*N*P/60 for i in range(61)]];bt=[mapfn(u,H) for u in [i*N*P/60 for i in range(61)]]
        A('<path d="M%sZ" fill="%s"/>'%('L'.join(f(x)+','+f(y) for x,y in top+bt[::-1]),fillbg))
    A('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="miter"/>'%(d,col,sw))
    if rails:
        for v in (-rail*0.5,H+rail*0.5):
            r='M'+'L'.join('%s,%s'%tuple(f(c) for c in mapfn(i*N*P/60,v)) for i in range(61))
            A('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(r,col,rail))
def ellipse_map(cx,cy,rx,ry,t0,t1,N,P,H,vy=1.0):
    def fn(u,v):
        t=t0+(t1-t0)*u/(N*P)
        ex,ey=cx+rx*math.cos(t),cy+ry*math.sin(t)
        # shrink/grow in direction of ellipse centre -> use vertical offset (cylinder wall)
        return (ex,ey+v*vy)
    return fn
def line_map(pts_,N,P,H):
    L=densify(pts_,2);cum=[0]
    for a,b in zip(L,L[1:]): cum.append(cum[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    tot=cum[-1]
    def fn(u,v):
        s=u/(N*P)*tot
        import bisect
        i=min(max(bisect.bisect_left(cum,s),1),len(L)-1)
        a,b=L[i-1],L[i];seg=cum[i]-cum[i-1] or 1;t=(s-cum[i-1])/seg
        x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
        dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1
        nx,ny=-dy/l,dx/l
        if ny<0: nx,ny=-nx,-ny
        return (x+nx*v,y+ny*v)
    return fn,tot

INK='#3f3f33'
A('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3196 1312" width="3196" height="1312">')
A('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e2e0"/><stop offset="1" stop-color="#e5e5e5"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d9cb"/><stop offset="1" stop-color="#e3b09a"/></linearGradient>
<linearGradient id="face" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f5d6c8"/><stop offset="1" stop-color="#e2b09c"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0cfa6"/><stop offset=".6" stop-color="#e2b88c"/><stop offset="1" stop-color="#c99a6e"/></linearGradient>
<linearGradient id="woodh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3dcbc"/><stop offset="1" stop-color="#dcb88c"/></linearGradient>
<linearGradient id="cloth" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#efeee6"/><stop offset=".25" stop-color="#fbfaf6"/><stop offset=".75" stop-color="#fdfcf9"/><stop offset="1" stop-color="#ecebe3"/></linearGradient>
<linearGradient id="cloth2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ece6d6"/><stop offset=".2" stop-color="#f8f4ea"/><stop offset=".8" stop-color="#faf6ec"/><stop offset="1" stop-color="#e8e1cf"/></linearGradient>
<linearGradient id="cyl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e7e3dc"/><stop offset=".08" stop-color="#f6f3ee"/><stop offset=".5" stop-color="#fbf9f5"/><stop offset=".92" stop-color="#f3f0ea"/><stop offset="1" stop-color="#e2ded6"/></linearGradient>
<linearGradient id="cyl2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9e5de"/><stop offset=".1" stop-color="#f7f4ef"/><stop offset=".9" stop-color="#f5f2ec"/><stop offset="1" stop-color="#e6e2da"/></linearGradient>
<linearGradient id="inner" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ebe8e1"/><stop offset="1" stop-color="#f8f6f1"/></linearGradient>
<radialGradient id="olive" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#8d8f3c"/><stop offset="1" stop-color="#8d8f3c" stop-opacity="0"/></radialGradient>
<filter id="b6" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="b12" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="b3"><feGaussianBlur stdDeviation="2.5"/></filter>
</defs>''')
A('<rect width="3196" height="1312" fill="url(#bg)"/>')
INK='#3f3f33'
RED='#c52a3a'
GR='#9e1c44'


import random as _r
def clipdef(cid,P,sm=True):
    Q=catmull(P,8) if sm else P
    A('<clipPath id="%s"><path d="M%sZ"/></clipPath>'%(cid,'L'.join(f(x)+','+f(y) for x,y in Q)))
def pen(cid,x0,x1,y0,y1,n,cx,flare,seed,lmin=70,lmax=260,col='#34342a',wmin=1.0,wmax=2.6,wob=5):
    R=_r.Random(seed)
    A('<g clip-path="url(#%s)">'%cid)
    for i in range(n):
        x=R.uniform(x0,x1);y=R.uniform(y0,y1);L=R.uniform(lmin,lmax)
        lean=flare*(x-cx)/200.0
        P=[];m=4
        for k in range(m+1):
            t=k/m
            P.append((x+lean*L*t+R.uniform(-wob,wob)*(t>0), y+L*t))
        stroke(P,col,round(R.uniform(wmin,wmax),2),round(R.uniform(0.35,0.9),2))
    A('</g>')
def shade_lines(cid,x0,x1,y0,y1,n,cx,flare,seed,col='#a9a67a',lmin=40,lmax=140):
    R=_r.Random(seed)
    A('<g clip-path="url(#%s)">'%cid)
    for i in range(n):
        x=R.uniform(x0,x1);y=R.uniform(y0,y1);L=R.uniform(lmin,lmax);lean=flare*(x-cx)/200.0
        stroke([(x,y),(x+lean*L*.5+R.uniform(-4,4),y+L*.5),(x+lean*L+R.uniform(-5,5),y+L)],col,R.uniform(4,10),R.uniform(0.15,0.35),True,'filter="url(#b3)"')
    A('</g>')
def scallops(P,n,depth,col=INK,w=2.4,seed=1):
    # row of small loops along polyline P (ruffle edge)
    fn,tot=line_map(P,1,1,1)
    R=_r.Random(seed)
    d=''
    for i in range(n):
        u0=i/n;u1=(i+1)/n
        a=fn(u0,0);b=fn(u1,0);m=fn((u0+u1)/2,depth*R.uniform(.7,1.3))
        d+='M%s,%s Q%s,%s %s,%s '%(f(a[0]),f(a[1]),f(2*m[0]-(a[0]+b[0])/2),f(2*m[1]-(a[1]+b[1])/2),f(b[0]),f(b[1]))
    A('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="0.85"/>'%(d,col,w))
def zigzag(P,amp,seg,col=INK,w=2.2,fill=None,seed=3):
    fn,tot=line_map(P,1,1,1);R=_r.Random(seed)
    n=int(tot/seg);pp=[]
    for i in range(n+1):
        v=amp*R.uniform(.4,1.2) if i%2 else 0
        pp.append(fn(i/n,v))
    stroke(pp,col,w,0.9,False)
def face_feat(sh,mir=1):
    pass


def face_feats(tf,ton='#8a5a4a',blush='#e49a8a'):
    A('<g transform="%s">'%tf)
    shade([(298,248),(336,252),(356,242),(344,262),(308,264)],'#a9705a',0.45,'b3')
    shade([(288,264),(340,262),(346,296),(298,306)],'#a9705a',0.4,'b6')
    shade([(318,222),(346,226),(344,244),(322,244)],blush,0.55,'b6')
    shade([(268,205),(284,176),(300,176),(292,236),(276,236)],'#b98068',0.35,'b6')
    stroke([(332,198),(346,195),(358,202)],ton,2.4,0.85)
    stroke([(352,197),(358,210),(367,213),(360,219)],ton,2.2,0.9)
    stroke([(358,224),(363,228),(358,233)],'#b8605c',3,0.9)
    stroke([(358,237),(355,247)],ton,1.8,0.6)
    A('<ellipse cx="297" cy="224" rx="7" ry="13" fill="none" stroke="%s" stroke-width="1.8" opacity="0.7"/>'%ton)
    stroke([(272,214),(286,192),(310,178)],ton,1.6,0.5)
    A('</g>')

def fold(P,w=2.6,col=INK,op=0.85): stroke(P,col,w,op)
def shade(P,col,op=0.35,blur='b6'):
    poly(P,col,'none',0,op,True,'filter="url(#%s)"'%blur)

# =========================================================== FIGURE 1  (offset 0)
A('<g id="fig1">')
# shadow floor none. back hair behind head
hair_curls([(318,168),(285,195),(232,222),(180,236),(128,252),(78,266),(38,282)],40,'#54463c','#1f1a17','#928579',wig=10,wl=60)
hair_curls([(345,154),(312,142),(276,164),(262,205)],24,'#54463c','#1f1a17','#928579',wig=0,wl=60)

# neck + face
poly([(286,250),(284,290),(300,318),(345,312),(338,262)],'url(#skin)','#8a5a4a',2)
poly([(294,200),(298,176),(318,166),(342,172),(356,192),(366,210),(358,222),(360,236),(354,248),(338,258),(312,262),(298,250),(293,225)],'url(#face)','#8a5a4a',2)
face_feats('translate(0,0)')
stroke([(266,200),(288,172),(318,156),(346,151)],'#7a1018',17)
stroke([(266,200),(288,172),(318,156),(346,151)],'#c4272f',13)
stroke([(270,196),(292,172),(320,159),(344,154)],'#e8645f',3,0.8)
# arms
limb([(205,338),(120,360),(55,386),(-40,408)],40)
limb([(405,334),(480,350),(545,382),(630,402),(710,422)],38)
# hand right
poly([(708,412),(735,420),(765,432),(792,436),(820,445),(812,452),(790,447),(805,460),(800,466),(776,455),(768,468),(756,460),(745,448),(715,436)],'url(#skin)','#8a5a4a',2)
for (x,y,w,h,r) in [(55,386,40,18,-20),(545,380,30,34,-10),(712,422,18,30,0)]:
    A('<rect x="%s" y="%s" width="%s" height="%s" rx="7" fill="#efc8b2" stroke="#7a4a3a" stroke-width="2.5" transform="rotate(%s %s %s)"/>'%(f(x-w/2),f(y-h/2),w,h,r,x,y))
# dress: tunic
tun=[(200,298),(248,288),(262,300),(312,334),(348,298),(400,292),(410,320),(440,360),(470,420),(482,500),(470,560),(485,600),(468,632),(440,628),(412,620),(380,634),(340,612),(305,640),(262,632),(230,650),(190,640),(100,668),(97,640),(110,590),(116,520),(130,470),(160,420),(190,350)]
poly(tun,'url(#cloth)','#3a3a30',2.6)
# skirt
sk=[(185,642),(260,632),(340,622),(430,628),(440,700),(452,800),(468,900),(495,1010),(525,1110),(532,1212),(480,1228),(430,1222),(385,1236),(340,1226),(300,1244),(255,1240),(210,1252),(160,1232),(110,1218),(66,1190),(88,1100),(104,990),(118,880),(124,780),(140,700)]
poly(sk,'url(#cloth)','#3a3a30',2.6)
# feet
poly([(250,1236),(272,1290),(260,1312),(320,1312),(340,1260),(335,1232)],'url(#skin)','#8a5a4a',2)
# olive/pink shading
shade([(120,640),(200,640),(210,760),(190,900),(150,1000),(110,1200),(80,1190),(100,1000)],'#bdb98a',0.35)
shade([(190,640),(440,630),(430,660),(300,670),(200,670)],'#c7c28d',0.55)
shade([(95,640),(180,650),(150,610),(110,600)],'#b8b180',0.5)
shade([(70,1160),(300,1210),(530,1190),(520,1230),(300,1250),(80,1220)],'#cdc9a0',0.55)
shade([(240,700),(300,780),(280,900),(230,880)],'#e9c4c4',0.4)
shade([(380,700),(430,800),(420,900),(380,820)],'#e9c4c4',0.35)
shade([(380,330),(440,400),(470,470),(440,500),(400,440)],'#d8d6c2',0.55)
shade([(200,390),(260,420),(240,560),(190,540)],'#d9d7c4',0.5)
# red scalloped border: ricci irregolari
cl=[(125,470),(138,560),(142,650),(128,760),(118,880),(108,1000),(96,1110),(82,1200)]
Lc=densify(cl,2)
shade([(108,470),(172,480),(176,650),(160,780),(148,900),(135,1000),(122,1110),(108,1200),(62,1190),(84,1100),(96,980),(108,860),(114,760),(120,650),(108,560)],'#e58f9f',0.6,'b3')
cum=[0]
for a_,b_ in zip(Lc,Lc[1:]): cum.append(cum[-1]+math.hypot(b_[0]-a_[0],b_[1]-a_[1]))
import bisect
_R=_r.Random(11)
sx=0
while sx<cum[-1]-4:
    i=min(bisect.bisect_left(cum,sx),len(Lc)-1);x,y=Lc[i]
    for off in [(-19,-6,8,21),(-16,-3,10,22),(-12,0,12),(-9,4,14),(-7,6,12)][min(4,int(sx/200))]:
        if _R.random()<0.12: continue
        xx=x+off+_R.uniform(-3,3);yy=y+_R.uniform(-5,5)+(5 if off in (-6,21) else 0)
        r_=_R.uniform(4.6,7.2)
        A('<circle cx="%s" cy="%s" r="%s" fill="#f2b3bf" fill-opacity="0.75" stroke="#a8223f" stroke-width="2.3"/>'%(f(xx),f(yy),f(r_)))
        A('<path d="M%s,%s a%s,%s 0 1 1 %s,%s" fill="none" stroke="#c5304f" stroke-width="1.6"/>'%(f(xx-r_*.5),f(yy+r_*.1),f(r_*.5),f(r_*.5),f(r_*.9),f(-r_*.3)))
    sx+=9.5
# fold lines
F=[ [(240,300),(262,360),(250,430),(262,500),(255,580),(248,630)],
 [(312,340),(330,380),(325,440),(345,520),(350,600)],
 [(370,330),(372,360),(390,400),(420,430),(450,470),(470,520)],
 [(420,330),(445,400),(468,450)],
 [(215,330),(225,400),(215,470),(205,540),(190,620)],
 [(205,640),(200,700),(190,800),(195,900),(180,1000),(165,1110),(150,1200)],
 [(250,640),(255,720),(250,800),(262,900),(258,1000),(255,1120),(252,1220)],
 [(300,640),(298,720),(302,820),(310,900),(318,1000),(320,1100),(325,1225)],
 [(350,630),(358,720),(365,820),(380,920),(395,1020),(410,1120),(420,1220)],
 [(400,630),(410,720),(428,820),(448,920),(468,1020),(490,1120),(505,1215)],
 [(150,700),(158,800),(165,900),(172,1000)],
 [(440,700),(452,780),(462,860)],
 [(196,640),(225,650),(262,636),(300,650),(340,630),(380,640),(420,636)],
 [(205,625),(225,590),(260,600),(300,590),(345,596),(395,600),(445,590)],
 [(265,300),(275,320),(296,340)],[(380,300),(372,330),(350,345)],
 [(115,470),(150,455),(185,430)],[(98,665),(150,640),(200,660)],
 [(470,540),(440,580),(450,620)],[(160,420),(180,520),(172,610)],
]
for p in F: fold(p,2.4,INK,0.8)
for p in [[(230,720),(232,760)],[(330,700),(334,760)],[(283,800),(288,850)],[(380,780),(386,830)],[(172,820),(176,860)],[(430,900),(436,950)]]: fold(p,5,'#6a6a58',0.35)
clipdef('cs1',sk);clipdef('ct1',tun)
pen('cs1',90,520,650,1000,48,300,0.34,5,90,300,'#34342a',0.9,2.0)
pen('cs1',90,520,900,1180,22,300,0.45,6,60,160,'#3a3a30',1.0,2.0)
pen('ct1',110,470,330,560,34,300,0.2,8,50,150)
shade_lines('cs1',100,520,660,1100,26,300,0.34,9,'#a9a67a')
scallops([(100,668),(150,652),(190,642),(262,634),(340,616),(412,624),(470,632)],14,13,INK,2.6,2)
scallops([(190,646),(262,640),(340,622),(412,630)],8,9,INK,1.8,4)
for p in [[(100,668),(110,650)],[(470,632),(480,600)]]: fold(p,2.4)
# shoulder knots
for (x,y,dx) in [(228,298,-1),(378,298,1)]:
    poly([(x-30,y+8),(x-14,y-8),(x+10,y-10),(x+30,y+2),(x+22,y+22),(x-8,y+28)],'#efeee3','#3a3a30',2.2)
    stroke([(x-20,y+6),(x-10,y+22)],INK,1.8);stroke([(x,y-6),(x+6,y+20)],INK,1.8);stroke([(x+16,y),(x+18,y+18)],INK,1.8)
A('<circle cx="404" cy="296" r="8" fill="#6d6a50" stroke="#2e2e24" stroke-width="2"/>')
A('<circle cx="208" cy="302" r="5" fill="#6d6a50" stroke="#2e2e24" stroke-width="2"/>')
A('</g>')

# =========================================================== FIGURE 2 (offset 800)
A('<g id="fig2" transform="translate(800,0)">')
hair_curls([(345,190),(400,212),(455,238),(505,256),(555,266),(603,270),(645,276)],42,'#54463c','#1f1a17','#928579',wig=10,wl=60)
hair_curls([(372,156),(340,146),(312,168),(304,214)],24,'#54463c','#1f1a17','#928579',wig=0,wl=60)

poly([(322,262),(326,300),(350,330),(395,318),(388,262)],'url(#skin)','#8a5a4a',2)
poly([(296,192),(322,170),(358,168),(382,190),(388,222),(384,254),(362,276),(338,288),(322,278),(304,270),(298,260),(300,252),(286,244),(291,232),(293,212)],'url(#face)','#8a5a4a',2)
face_feats('translate(655,7) scale(-1,1)')
stroke([(308,186),(330,168),(358,172),(378,200),(388,226)],'#7a1018',16)
stroke([(308,186),(330,168),(358,172),(378,200),(388,226)],'#c4272f',12)

# left raised arm
limb([(245,345),(220,430),(195,515)],36)
limb([(195,515),(165,460),(140,415)],28)
A('<g transform="translate(-12,-7)">')
# hand left
poly([(115,405),(124,382),(150,376),(158,396),(140,422),(125,420)],'url(#skin)','#8a5a4a',2)
for P in [[(130,382),(104,340),(94,322)],[(120,384),(98,330),(92,310)],[(135,380),(122,325),(118,308)],[(146,380),(142,332),(144,312)],[(153,384),(160,350),(158,338)]]:
    pass
for P,w in [([(126,386),(88,346),(58,332)],9),([(128,382),(104,322),(91,292)],10),([(140,378),(120,310),(112,288)],10),([(150,380),(146,314),(152,296)],9),([(156,386),(174,342),(168,320)],9)]:
    stroke(P,'#8a5a4a',w+3);stroke(P,'#f3d0c0',w)
A('</g>')
# right arm
limb([(455,395),(478,455),(495,495)],34)
limb([(495,495),(570,480),(625,462)],28)
poly([(618,462),(628,430),(640,402),(650,394),(662,405),(676,410),(668,424),(655,420),(650,440),(640,462),(625,476)],'url(#skin)','#8a5a4a',2)
A('<rect x="476" y="480" width="26" height="30" rx="7" fill="#efc8b2" stroke="#7a4a3a" stroke-width="2.5"/>')
# back drape (left cape)
cape=[(240,338),(215,420),(190,500),(160,540),(120,560),(76,612),(150,584),(190,600),(165,650),(140,700),(128,725),(170,712),(230,690),(260,620),(330,610)]
poly(cape,'url(#cloth)','#3a3a30',2.4)
# long skirt right/back
skr=[(300,615),(420,605),(480,606),(500,650),(520,750),(545,850),(548,940),(535,1040),(512,1120),(480,1200),(440,1250),(400,1262),(340,1250),(290,1272),(240,1262),(160,1275),(90,1255),(40,1235),(0,1200),(8,1090),(18,1040),(90,990),(140,900),(185,800),(250,700)]
poly(skr,'url(#cloth)','#3a3a30',2.6)
# leg
poly([(235,1058),(262,1090),(250,1180),(235,1230),(190,1270),(160,1285),(150,1250),(170,1170),(190,1110)],'url(#skin)','#8a5a4a',2)
# foot
poly([(398,1218),(440,1218),(470,1250),(520,1280),(500,1286),(430,1280),(392,1292),(380,1250)],'url(#skin)','#8a5a4a',2)
# front drape layers
d1=[(270,640),(300,720),(262,780),(300,800),(270,850),(250,900),(235,960),(250,1040),(235,1060),(205,1000),(160,960),(120,900),(160,860),(120,830),(165,790),(210,720)]
poly(d1,'url(#cloth)','#3a3a30',2.4,1,False)
# olive stripe
poly([(268,650),(290,640),(300,720),(260,820),(230,930),(215,1010),(205,1000),(212,900),(240,780)],'#8a8e3c','none',0,0.85,True,'filter="url(#b3)"')
poly([(272,652),(292,642),(300,722),(262,822),(232,932),(217,1012),(204,1002),(213,902),(242,782)],'#7e8433','none',0,0.9,True)
for k in range(26):
    yy=660+k*13;xx=290-(yy-650)*0.27
    stroke([(xx-10,yy+6),(xx+6,yy-4)],'#5a6126',2.0,0.8)
# tunic
tn=[(240,335),(262,318),(300,330),(325,330),(362,365),(395,330),(430,322),(450,332),(492,360),(512,420),(500,500),(496,540),(510,575),(498,602),(470,605),(440,590),(400,598),(360,608),(320,596),(290,598),(262,610),(230,612),(190,600),(210,540),(220,470),(232,400)]
poly(tn,'url(#cloth)','#3a3a30',2.6)
# shading
shade([(250,610),(330,600),(420,590),(400,625),(300,640)],'#bfbc8a',0.6)
shade([(190,720),(120,800),(60,960),(10,1060),(30,1180),(120,1200),(140,950)],'#c4c093',0.5)
shade([(300,700),(380,640),(450,700),(480,820),(430,800)],'#e9c7c7',0.4)
shade([(380,900),(450,880),(500,1000),(460,1100),(400,1010)],'#e9c7c7',0.35)
shade([(20,1160),(200,1230),(420,1250),(520,1200),(420,1280),(200,1285),(20,1240)],'#c9c5a0',0.45)
shade([(90,1060),(180,1010),(200,1130),(140,1210),(60,1160)],'#b9b585',0.5)
shade([(410,350),(490,390),(500,470),(440,430)],'#d9d7c4',0.5)
shade([(260,350),(320,420),(300,540),(250,500)],'#d9d7c4',0.5)
for p in [
 [(256,330),(258,380),(262,440),(268,500),(285,575)],[(320,335),(310,400),(325,470),(335,570)],[(362,368),(366,430),(380,500),(385,590)],
 [(430,326),(440,390),(455,450),(470,520),(498,590)],[(235,400),(232,480),(225,560),(205,600)],
 [(496,480),(470,500),(440,520),(420,590)],[(300,330),(340,345),(362,365)],[(325,332),(362,365),(398,332)],
 [(150,584),(180,570),(205,545)],[(128,722),(180,640),(228,560)],[(76,612),(128,566)],
 [(310,640),(340,720),(372,820),(400,930),(430,1040),(450,1140),(442,1230)],
 [(360,630),(400,720),(440,820),(480,920),(505,1020),(500,1120),(475,1215)],
 [(440,625),(488,720),(520,840),(540,930)],
 [(420,640),(430,720),(420,780)],
 [(290,780),(330,830),(350,900),(330,1000),(340,1100),(320,1250)],
 [(260,950),(290,1050),(280,1180),(270,1262)],
 [(205,1000),(160,1050),(120,1090),(100,1180),(90,1250)],
 [(180,820),(140,900),(100,950),(60,1010),(14,1050)],
 [(90,990),(60,1090),(40,1150),(25,1230)],
 [(130,1090),(110,1180),(100,1255)],
 [(300,610),(280,690),(250,740),(210,760)],
 [(250,700),(215,780),(170,850),(120,900)],
 [(240,830),(225,880),(205,960)],
 [(400,1262),(405,1210),(420,1150)],
 [(250,610),(295,620),(330,606),(380,615),(430,602),(470,614)],
]: fold(p,2.4,INK,0.8)
for p in [[(210,1030),(240,1070),(262,1090)],[(235,1060),(256,1100),(250,1170)]]: fold(p,2.6,'#8a5a4a',0.9)
clipdef('cs2',skr);clipdef('ct2',tn);clipdef('cc2',cape)
pen('cs2',20,540,640,1000,48,330,0.4,21,90,300,'#34342a',0.9,2.0)
pen('cs2',150,540,640,1150,70,330,0.3,31,50,200,'#3a3a30',0.8,1.6,3)
pen('cs2',230,500,615,800,40,350,0.15,32,30,90,'#3a3a30',0.8,1.5,3)
pen('ct2',200,500,610,640,24,350,0.1,33,15,45,'#3a3a30',0.9,1.8,2)
pen('cs2',10,540,950,1250,22,300,0.5,22,60,180,'#3a3a30',1.0,2.0)
pen('ct2',230,500,340,590,36,360,0.2,23,60,200)
pen('cc2',90,260,540,720,14,200,0.3,24,50,140)
shade_lines('cs2',20,540,660,1200,28,300,0.4,25,'#a9a67a')
scallops([(190,600),(262,610),(320,596),(360,608),(400,598),(440,590),(498,602)],12,12,INK,2.6,3)
scallops([(262,616),(320,602),(400,604),(470,608)],8,9,INK,1.8,5)
zigzag([(76,612),(128,566)],12,14,INK,2.2)
zigzag([(190,600),(165,650),(140,700),(128,725)],10,13,INK,2.2)
zigzag([(18,1040),(90,990),(140,900),(185,800)],12,15,INK,2.2)
zigzag([(0,1200),(40,1235),(90,1255),(160,1275)],12,15,INK,2.2)
zigzag([(250,700),(215,780),(170,850),(120,900)],10,14,INK,2.0)
zigzag([(160,960),(205,1000),(235,1060)],9,12,INK,2.0)
for (x,y) in [(255,318),(435,322)]:
    poly([(x-30,y+10),(x-12,y-8),(x+12,y-10),(x+28,y+4),(x+20,y+24),(x-8,y+26)],'#f1f0e4','#3a3a30',2.2)
    stroke([(x-20,y+4),(x-10,y+20)],INK,1.8);stroke([(x,y-4),(x+4,y+20)],INK,1.8);stroke([(x+14,y),(x+16,y+18)],INK,1.8)
A('</g>')

# =========================================================== FIGURE 3 cylinder (offset 1600)
A('<g id="cyl" transform="translate(1600,0)">')
cx,rx=225,221
CY='#8c1c3c'
def band(cxx,cyy,rrx,rry,t0,t1,N,H,col,sw,bg,rail=None,dense=False):
    def mf(u,v):
        t=t0+(t1-t0)*u/N
        return (cxx+rrx*math.cos(t),cyy+rry*math.sin(t)+v)
    greca_map(mf,N,1.0,H,col,sw,True,bg,rail,dense)
body='M%s,111 L%s,1157 A%s,48 0 0 0 %s,1157 L%s,111 Z'%(cx-rx,cx-rx,rx,cx+rx,cx+rx)
A('<path d="%s" fill="url(#cyl)" stroke="#d6d2c9" stroke-width="2"/>'%body)
A('<clipPath id="cylc"><path d="%s"/></clipPath>'%body)
A('<g clip-path="url(#cylc)">')
shade([(5,170),(30,170),(36,1160),(5,1160)],'#bfbab0',0.5,'b6')
shade([(440,170),(416,170),(412,1160),(440,1160)],'#c3beb4',0.45,'b6')
shade([(60,175),(390,175),(390,250),(60,250)],'#d0cbc0',0.3,'b12')
for i in range(70):
    yy=190+i*14
    A('<path d="M5,%s H445" stroke="#cbc6ba" stroke-width="0.6" opacity="0.10"/>'%yy)
A('</g>')
A('<ellipse cx="%s" cy="111" rx="%s" ry="39" fill="url(#inner)" stroke="#cfcac0" stroke-width="2"/>'%(cx,rx))
A('<ellipse cx="%s" cy="113" rx="%s" ry="33" fill="none" stroke="#e8e4dc" stroke-width="4"/>'%(cx,rx-10))
A('<path d="M%s,111 A%s,39 0 0 0 %s,111" fill="none" stroke="#c9c5bc" stroke-width="2.5"/>'%(cx-rx,rx,cx+rx))
band(cx,111,rx-12,26,math.pi+0.1,2*math.pi-0.1,36,10,CY,1.6,'#f4dde0',2.6,True)
band(cx,120,rx-1,37,0.03,math.pi-0.03,43,11,CY,2.0,'#f4dde0',3.0,True)
band(cx,1133,rx-1,37,0.03,math.pi-0.03,43,11,CY,2.0,'#f4dde0',3.0,True)
A('</g>')

# =========================================================== skirt-cylinder + arm of fig4 (global)
A('<g id="cyl2">')
gx,gy,grx=2435,420,232
body2='M%s,%s L%s,665 A%s,40 0 0 0 %s,665 L%s,%s Z'%(gx-grx,gy,gx-grx,grx,gx+grx,gx+grx,gy)
A('<path d="%s" fill="url(#cyl2)" stroke="#d6d2c9" stroke-width="2"/>'%body2)
A('<ellipse cx="%s" cy="%s" rx="%s" ry="40" fill="url(#inner)" stroke="#cfcac0" stroke-width="2"/>'%(gx,gy,grx))
A('<path d="M%s,%s A%s,40 0 0 0 %s,%s" fill="none" stroke="#cfcbc2" stroke-width="2.5"/>'%(gx-grx,gy,grx,gx+grx,gy))
band(gx,631,grx-2,40,0.03,math.pi-0.03,36,15,'#85183a',1.7,'#f3dadd',3.0,True)
A('</g>')

# =========================================================== FIGURE 4 (offset 2400)
A('<g id="fig4" transform="translate(2400,0)">')
HB='#8a5d3d';HD='#4e3220';HL='#c39466'
hair_curls([(428,160),(462,181),(520,198),(590,210),(640,222),(695,232)],48,'#9a6c48','#4f3322','#d9b182',wig=12,wl=56)
# neck
poly([(385,236),(382,302),(410,312),(432,300),(432,236)],'url(#wood)','#8a6040',2)
# head
poly([(372,118),(358,135),(347,158),(343,175),(338,190),(343,198),(341,208),(346,222),(356,232),(385,242),(412,236),(414,170),(408,128)],'url(#woodh)','#8a6040',2.2)
face_feats('translate(705,-23) scale(-1,1)','#8a6040','#d9a070')
# hair cap over back of head
hair_curls([(398,118),(425,138),(450,168)],30,'#9a6c48','#4f3322','#d9b182',wig=2,wl=40)
# headband
stroke([(380,106),(420,128),(462,166)],'#6a1020',15)
stroke([(380,106),(420,128),(462,166)],'#b82a3a',11)

# arms
limb([(310,322),(220,334),(130,343),(40,348),(-60,352),(-110,356)],36,'url(#wood)','#8a6040')
limb([(520,324),(620,328),(700,333),(800,336)],36,'url(#wood)','#8a6040')
stroke([(150,350),(220,332),(300,322)],'#f6dfbf',5,0.55)
stroke([(540,318),(640,322),(760,328)],'#f6dfbf',5,0.55)
for x,y in [(532,325),(680,331),(136,343),(96,345),(230,333)]:
    stroke([(x,y-18),(x+1,y+18)],'#8a5a38',2.4,0.8,False)
# dress back layer / skirt
skt=[(298,660),(345,668),(420,650),(500,648),(560,670),(560,800),(578,950),(590,1090),(592,1196),(570,1204),(520,1194),(480,1204),(430,1218),(390,1214),(345,1212),(300,1206),(255,1214),(210,1198),(172,1176),(190,1050),(215,900),(250,800),(280,700)]
poly(skt,'url(#cloth2)','#b9ad94',2)
# bodice
bod=[(318,310),(335,300),(380,312),(440,308),(480,296),(498,310),(515,390),(530,450),(545,520),(562,600),(575,660),(540,675),(500,650),(460,655),(420,650),(380,658),(340,655),(300,660),(225,675),(240,626),(262,560),(280,470),(298,390)]
poly(bod,'url(#cloth2)','#b9ad94',2.2)
# armholes inner
poly([(300,330),(312,320),(312,450),(298,470)],'#d9cfae','#a89c7e',2,0.9)
poly([(500,310),(520,330),(530,440),(520,500),(505,430)],'#d9cfae','#a89c7e',2,0.9)
# neckline
poly([(340,308),(372,330),(405,348),(430,345),(445,320),(470,305),(430,318),(400,330),(370,312)],'#ddd3b4','#a89c7e',1.8)
stroke([(350,312),(370,340),(405,362),(440,345),(462,308)],'#a89c7e',2.4)
# pedestal feet
poly([(372,1228),(362,1280),(368,1312),(418,1312),(418,1270),(408,1228)],'#efe3cf','#d8c8aa',1.5,0.85)

# shading: warm shadows
shade([(290,450),(350,480),(330,600),(280,560)],'#cdbf9a',0.5)
shade([(480,430),(520,500),(560,610),(500,560)],'#d3c7a6',0.5)
shade([(300,650),(420,670),(520,660),(540,700),(300,700)],'#d6c9a6',0.5)
shade([(200,1100),(240,900),(250,1200),(220,1230)],'#d4c8a6',0.55)
shade([(540,900),(580,1100),(585,1200),(560,1180)],'#d4c8a6',0.5)
# folds (soft grey-tan)
FC='#9b8f74'
for p in [[(345,380),(342,430),(350,480)],[(398,400),(396,470),(400,520)],[(450,390),(455,450),(450,520)],[(300,520),(330,580)],[(470,360),(478,430)],
 [(330,690),(322,800),(306,900),(290,1000),(268,1100),(250,1190)],[(390,690),(386,800),(380,900),(372,1000),(360,1100),(340,1200)],
 [(450,690),(450,800),(455,900),(462,1000),(470,1100),(465,1210)],[(510,690),(515,800),(528,900),(540,1000),(555,1100),(560,1210)],
 [(270,760),(262,860),(246,960)],[(560,780),(570,860)],[(420,1160),(425,1210)]]:
    stroke(p,FC,3.2,0.55)
for p in [[(345,380),(350,440),(352,470)],[(398,420),(402,500)],[(452,400),(456,460)]]: stroke(p,'#b8ab90',9,0.35)
# neck drape V lines
for p in [[(350,330),(380,420),(402,480)],[(430,345),(420,420),(402,470)]]: stroke(p,FC,2.4,0.5)
# peplos hem w/ greca : polyline along zigzag hem of overfold
hem=[(262,640),(270,646),(300,630),(345,615),(385,610),(420,602),(455,600),(478,610),(500,635),(520,628),(548,650),(565,680)]
# upper edge outline already by bodice; draw upper overfold lower edge with greca bands in segments
segs=[ [(244,632),(268,652),(305,640)], [(300,630),(340,612),(385,605)], [(405,600),(440,596),(455,604)], [(445,626),(480,622),(500,634)], [(492,640),(530,648),(548,668)] ]
clipdef('cs4',skt)
for k in range(15):
    x0=285+k*20;xe=175+k*29+ (k%2)*6
    stroke([(x0,690),(x0+(xe-x0)*.3+3,860),(x0+(xe-x0)*.7-3,1030),(xe,1190+ (k%3)*5)],'#b5aa90',2.0+(k%3)*0.4,0.5)
for k in range(14):
    x0=292+k*19.5;xe=180+k*29
    stroke([(x0+8,700),(x0+(xe-x0)*.5+5,950),(xe+7,1180)],'#d3c8ac',9,0.4)

def hemband(segs,H=15,sw=2.6,unit=15,strip=22):
    for sgm in segs:
        st=[(x,y+H/2+3) for x,y in sgm]
        stroke(st,'#d9cfb8',strip+2,1)
        stroke(st,'#f6f1e4',strip,1)
    for sgm in segs:
        fnm,tot=line_map(sgm,1,1,1)
        N=max(3,int(tot/unit)); fnm,tot=line_map(sgm,N,tot/N,H)
        greca_map(fnm,N,tot/N,H*0.86,'#c0203f',sw,True,'#fbf1ee')
def up(S,d): return [[(x,y-d) for x,y in sg] for sg in S]
hemband(up([[(205,668),(225,662),(243,642),(255,628)],[(258,630),(275,638),(300,646)],[(305,622),(330,620),(358,610),(385,602),(405,600)],[(410,600),(432,598),(458,604)],[(447,610),(470,612),(492,610)],[(495,611),(508,630),(525,636),(550,640),(570,640)]],12),H=10,sw=1.9,unit=12,strip=15)
hemband([[(172,1158),(192,1160),(207,1170),(237,1186),(258,1194)],[(262,1177),(285,1180),(312,1171),(335,1172)],[(340,1178),(357,1184),(375,1188),(395,1184),(410,1178),(425,1180)],[(430,1190),(447,1188),(462,1182),(477,1176),(492,1179),(507,1174),(522,1173),(552,1172),(582,1188)]],H=18,sw=3.0,unit=18,strip=26)
# floor shadow
A('</g>')
A('</svg>')
open('/home/user/w/vec/image17.svg','w').write('\n'.join(O))
