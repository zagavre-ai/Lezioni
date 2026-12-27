import math, random
random.seed(11)
src=open('gen.py').read()
pre=src[:src.index('# ---------- DIS 2')]
extra='''<linearGradient id="dress2g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b9ad8c"/><stop offset=".06" stop-color="#d6ceb6"/><stop offset=".16" stop-color="#ece8da"/><stop offset=".35" stop-color="#faf8f3"/><stop offset=".7" stop-color="#f6f3ea"/><stop offset=".9" stop-color="#ddd5bf"/><stop offset="1" stop-color="#b4a888"/></linearGradient>
<linearGradient id="lobeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151515"/><stop offset=".28" stop-color="#7c7c7c"/><stop offset=".5" stop-color="#f4f4f4"/><stop offset=".72" stop-color="#8a8a8a"/><stop offset="1" stop-color="#111"/></linearGradient>
<linearGradient id="lobeG2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#222"/><stop offset=".35" stop-color="#9a9a9a"/><stop offset=".6" stop-color="#d8d8d8"/><stop offset="1" stop-color="#1a1a1a"/></linearGradient>
<linearGradient id="armG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3cdb3"/><stop offset=".45" stop-color="#e4b08f"/><stop offset="1" stop-color="#c98e6c"/></linearGradient>
<linearGradient id="cylSide" x1="0" y1="0" x2="1" y2="0"></linearGradient>
<linearGradient id="fest" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b99c7e"/><stop offset=".5" stop-color="#d3bd9f"/><stop offset="1" stop-color="#e7dac2"/></linearGradient>
'''
import re
pre=re.sub(r'<linearGradient id="dressA".*?</linearGradient>','<linearGradient id="dressA" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c4b896"/><stop offset=".12" stop-color="#dcd3bc"/><stop offset=".3" stop-color="#ece7d8"/><stop offset=".5" stop-color="#f6f3ea"/><stop offset=".75" stop-color="#e9e3d2"/><stop offset=".92" stop-color="#cfc3a5"/><stop offset="1" stop-color="#b6a889"/></linearGradient>',pre,flags=re.S)
pre=re.sub(r'<linearGradient id="d3".*?</linearGradient>','<linearGradient id="d3" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b0a07c"/><stop offset=".06" stop-color="#d3c6a8"/><stop offset=".2" stop-color="#ece5d3"/><stop offset=".5" stop-color="#f7f3e8"/><stop offset=".8" stop-color="#ebe4d1"/><stop offset=".95" stop-color="#cfc2a2"/><stop offset="1" stop-color="#b0a07c"/></linearGradient>',pre,flags=re.S)
pre=pre.replace('</defs>',extra+'</defs>')
exec(pre)

def cr(pts,closed=False,move=True):
    P=pts; n=len(P); d=(f'M{P[0][0]:.1f} {P[0][1]:.1f}' if move else '')
    for i in range(n-1):
        p0=P[i-1] if i>0 else P[i]; p1=P[i]; p2=P[i+1]; p3=P[i+2] if i+2<n else P[i+1]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d

# ---------------- arms ----------------
TOP=[(590,315),(660,308),(672,310),(690,312),(713,307),(767,302),(793,304),(802,307),(813,305),(863,300),(893,297)]
BOT=[(590,315),(597,322),(633,328),(652,333),(668,332),(673,327),(690,327),(723,332),(767,334),(793,333),(803,330),(817,332),(863,332),(893,329)]
def arm(ox,oy,dirn,ang,sc=1.0,clip=None):
    th=math.radians(ang)
    def T(p):
        u=(893-p[0])*sc; v=(p[1]-313)*sc
        a=dirn*u
        return (ox+a*math.cos(th)-v*math.sin(th), oy+a*math.sin(th)+v*math.cos(th))
    top=[T(p) for p in TOP]; bot=[T(p) for p in BOT]
    d=cr(top)+f' L{bot[-1][0]:.1f} {bot[-1][1]:.1f} '+cr(bot[::-1],move=False)+' Z'
    s=f'<g stroke-linejoin="round">'
    s+=f'<path d="{d}" fill="url(#armG)" stroke="#4a3a33" stroke-width="2.6"/>'
    # wrist ring
    r=[T(p) for p in [(672,310),(690,312),(690,327),(673,327)]]
    s+=f'<path d="{cr(r+[r[0]])}" fill="#d8a07e" stroke="#4a3a33" stroke-width="2"/>'
    # elbow ball
    e=[T(p) for p in [(800,306),(817,306),(819,320),(815,332),(800,332),(797,320)]]
    s+=f'<path d="{cr(e+[e[0]])}" fill="#d9a07f" stroke="#4a3a33" stroke-width="2.2"/>'
    h=[T(p) for p in [(700,315),(760,311),(795,312)]]
    s+=f'<path d="{cr(h)}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>'
    h=[T(p) for p in [(600,317),(640,317),(668,319)]]
    s+=f'<path d="{cr(h)}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/>'
    h=[T(p) for p in [(700,328),(760,331),(795,330)]]
    s+=f'<path d="{cr(h)}" fill="none" stroke="#b97a58" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>'
    s+='</g>'
    return s

# ---------------- hair lobes ----------------
def lobe(cx,cy,L,W,ang,g='lobeG'):
    h=[]
    for k in (-0.3,-0.1,0.1,0.3):
        h.append(f'<path d="M{-L*.42:.1f} {W*k*1.3:.1f} C{-L*.15:.1f} {W*k*1.5-3:.1f} {L*.15:.1f} {W*k*1.5+3:.1f} {L*.42:.1f} {W*k*1.3:.1f}" stroke="{"#fff" if k>0 else "#000"}" stroke-opacity=".45" stroke-width="1.1" fill="none"/>')
    return (f'<g transform="translate({cx} {cy}) rotate({ang})"><path d="M{-L/2} 0 C{-L/2} {-W*.55} {-L*.22} {-W*.62} 0 {-W*.5} C{L*.25} {-W*.55} {L/2} {-W*.5} {L/2} 0 C{L/2} {W*.5} {L*.25} {W*.6} 0 {W*.5} C{-L*.25} {W*.6} {-L/2} {W*.45} {-L/2} 0 Z" '
            f'fill="url(#{g})" stroke="#0e0e0e" stroke-width="2"/>'+''.join(h)+
            f'<path d="M{-L*.36:.1f} {W*.35:.1f} C{-L*.1:.1f} {W*.05:.1f} {L*.1:.1f} {-W*.05:.1f} {L*.36:.1f} {-W*.35:.1f}" stroke="#000" stroke-opacity=".6" stroke-width="2" fill="none"/></g>')
def ribbon(pts,w0,col='#1b1b1b'):
    # tapered wavy lock: two offset curves
    n=len(pts); L=[];R=[]
    for i,p in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n-1)]
        dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1
        w=w0*(1-i/(n-0.5))
        L.append((p[0]-dy/l*w,p[1]+dx/l*w)); R.append((p[0]+dy/l*w,p[1]-dx/l*w))
    return f'<path d="{cr(L)} L{R[-1][0]:.1f} {R[-1][1]:.1f} {cr(R[::-1],move=False)} Z" fill="{col}" stroke="{col}" stroke-width="1.5"/>'


def rope(pts,w0,w1,step=10):
    n=len(pts)
    # sample smooth centerline (catmull) densely
    dense=[]
    for i in range(n-1):
        p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,n-1)]
        for k in range(12):
            t=k/12
            x=0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t*t+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t**3)
            y=0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t*t+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t**3)
            dense.append((x,y))
    dense.append(pts[-1])
    m=len(dense); L=[];R=[];C=[]
    for i,p in enumerate(dense):
        a=dense[max(i-1,0)];b=dense[min(i+1,m-1)]
        dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1
        w=(w0+(w1-w0)*i/(m-1))/2
        L.append((p[0]-dy/l*w,p[1]+dx/l*w));R.append((p[0]+dy/l*w,p[1]-dx/l*w));C.append((p,(dx/l,dy/l),w))
    out=f'<path d="M{L[0][0]:.1f} {L[0][1]:.1f} '+' '.join(f'L{x:.1f} {y:.1f}' for x,y in L[1:])+' '+' '.join(f'L{x:.1f} {y:.1f}' for x,y in R[::-1])+' Z" fill="#6f6f6f" stroke="#101010" stroke-width="2.2" stroke-linejoin="round"/>'
    # light core
    core=[(p[0]-t[1]*w*.18,p[1]+t[0]*w*.18) for p,t,w in C]
    out+=f'<path d="M{core[0][0]:.1f} {core[0][1]:.1f} '+' '.join(f'L{x:.1f} {y:.1f}' for x,y in core[1:])+f'" fill="none" stroke="#e9e9e9" stroke-opacity=".75" stroke-width="{(w0+w1)/2*.34:.1f}" stroke-linecap="round" filter="url(#soft)"/>'
    # dark underside
    dk=[(p[0]+t[1]*w*.62,p[1]-t[0]*w*.62) for p,t,w in C]
    out+=f'<path d="M{dk[0][0]:.1f} {dk[0][1]:.1f} '+' '.join(f'L{x:.1f} {y:.1f}' for x,y in dk[1:])+f'" fill="none" stroke="#1a1a1a" stroke-opacity=".7" stroke-width="{(w0+w1)/2*.22:.1f}" filter="url(#soft)"/>'
    # twist strokes
    dist=0;last=None;acc=0
    for i,(p,t,w) in enumerate(C):
        if last is not None: acc+=math.hypot(p[0]-last[0],p[1]-last[1])
        last=p
        if acc<step: continue
        acc=0
        nx,ny=-t[1],t[0]
        sk=w*0.9
        a=(p[0]-nx*w-t[0]*sk,p[1]-ny*w-t[1]*sk); b=(p[0]+nx*w+t[0]*sk,p[1]+ny*w+t[1]*sk)
        mx,my=p[0]+t[0]*sk*.2,p[1]+t[1]*sk*.2
        out+=f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{mx:.1f} {my:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="#0d0d0d" stroke-width="2.2" stroke-opacity=".9"/>'
        a2=(a[0]+t[0]*5,a[1]+t[1]*5);b2=(b[0]+t[0]*5,b[1]+t[1]*5)
        out+=f'<path d="M{a2[0]:.1f} {a2[1]:.1f} Q{mx+t[0]*5:.1f} {my+t[1]*5:.1f} {b2[0]:.1f} {b2[1]:.1f}" fill="none" stroke="#fff" stroke-width="2.4" stroke-opacity=".65"/>'
    return out

# ---------------- eyes ----------------
def eye(x,y,w,rot=0,flip=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({flip} 1)">'
     f'<path d="M{-w/2} 1 C{-w*.25} {-w*.32} {w*.25} {-w*.36} {w/2} 0 C{w*.25} {w*.2} {-w*.25} {w*.22} {-w/2} 1 Z" fill="#fbf5ef" stroke="#2b1d17" stroke-width="1.2"/>'
     f'<circle cx="{w*.02}" cy="-1" r="{w*.2}" fill="#5b3a2a"/><circle cx="{w*.02}" cy="-1" r="{w*.09}" fill="#1b100c"/>'
     f'<path d="M{-w/2-1} 2 C{-w*.25} {-w*.42} {w*.25} {-w*.46} {w/2+2} -1" fill="none" stroke="#1d130f" stroke-width="2.8" stroke-linecap="round"/>'
     f'<path d="M{-w/2} -3 C{-w*.2} {-w*.7} {w*.25} {-w*.75} {w/2} -5" fill="none" stroke="#b98a70" stroke-width="3" opacity=".35"/></g>')

# ================= DIS 2 =================
A('<g id="dis2">')
SHADE='<g id="rectshade" filter="url(#soft2)"><rect x="172" y="216" width="68" height="66" fill="rgb(241,241,239)"/><rect x="339" y="216" width="68" height="66" fill="rgb(249,249,247)"/><rect x="394" y="216" width="68" height="66" fill="rgb(249,249,247)"/><rect x="450" y="216" width="68" height="66" fill="rgb(249,249,247)"/><rect x="506" y="216" width="68" height="66" fill="rgb(249,249,247)"/><rect x="728" y="216" width="68" height="66" fill="rgb(249,249,247)"/><rect x="784" y="216" width="68" height="66" fill="rgb(247,247,245)"/><rect x="839" y="216" width="68" height="66" fill="rgb(247,247,245)"/><rect x="172" y="270" width="68" height="66" fill="rgb(248,248,246)"/><rect x="506" y="270" width="68" height="66" fill="rgb(249,249,247)"/><rect x="561" y="270" width="68" height="66" fill="rgb(248,248,246)"/><rect x="617" y="270" width="68" height="66" fill="rgb(246,246,244)"/><rect x="672" y="270" width="68" height="66" fill="rgb(239,239,237)"/><rect x="728" y="270" width="68" height="66" fill="rgb(237,237,235)"/><rect x="784" y="270" width="68" height="66" fill="rgb(233,233,231)"/><rect x="839" y="270" width="68" height="66" fill="rgb(233,233,231)"/><rect x="172" y="325" width="68" height="66" fill="rgb(248,248,246)"/><rect x="672" y="325" width="68" height="66" fill="rgb(249,249,247)"/><rect x="728" y="325" width="68" height="66" fill="rgb(245,245,243)"/><rect x="784" y="325" width="68" height="66" fill="rgb(245,245,243)"/><rect x="839" y="325" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="379" width="68" height="66" fill="rgb(245,245,243)"/><rect x="228" y="379" width="68" height="66" fill="rgb(248,248,246)"/><rect x="728" y="379" width="68" height="66" fill="rgb(246,246,244)"/><rect x="784" y="379" width="68" height="66" fill="rgb(247,247,245)"/><rect x="839" y="379" width="68" height="66" fill="rgb(247,247,245)"/><rect x="172" y="433" width="68" height="66" fill="rgb(245,245,243)"/><rect x="339" y="433" width="68" height="66" fill="rgb(249,249,247)"/><rect x="784" y="433" width="68" height="66" fill="rgb(247,247,245)"/><rect x="839" y="433" width="68" height="66" fill="rgb(247,247,245)"/><rect x="172" y="487" width="68" height="66" fill="rgb(247,247,245)"/><rect x="784" y="487" width="68" height="66" fill="rgb(246,246,244)"/><rect x="839" y="487" width="68" height="66" fill="rgb(246,246,244)"/><rect x="172" y="542" width="68" height="66" fill="rgb(247,247,245)"/><rect x="228" y="542" width="68" height="66" fill="rgb(248,248,246)"/><rect x="617" y="542" width="68" height="66" fill="rgb(247,247,245)"/><rect x="672" y="542" width="68" height="66" fill="rgb(246,246,244)"/><rect x="728" y="542" width="68" height="66" fill="rgb(247,247,245)"/><rect x="784" y="542" width="68" height="66" fill="rgb(245,245,243)"/><rect x="839" y="542" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="596" width="68" height="66" fill="rgb(244,244,242)"/><rect x="228" y="596" width="68" height="66" fill="rgb(249,249,247)"/><rect x="394" y="596" width="68" height="66" fill="rgb(248,248,246)"/><rect x="450" y="596" width="68" height="66" fill="rgb(249,249,247)"/><rect x="617" y="596" width="68" height="66" fill="rgb(249,249,247)"/><rect x="672" y="596" width="68" height="66" fill="rgb(245,245,243)"/><rect x="728" y="596" width="68" height="66" fill="rgb(246,246,244)"/><rect x="784" y="596" width="68" height="66" fill="rgb(245,245,243)"/><rect x="839" y="596" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="650" width="68" height="66" fill="rgb(243,243,241)"/><rect x="283" y="650" width="68" height="66" fill="rgb(248,248,246)"/><rect x="339" y="650" width="68" height="66" fill="rgb(249,249,247)"/><rect x="394" y="650" width="68" height="66" fill="rgb(246,246,244)"/><rect x="506" y="650" width="68" height="66" fill="rgb(249,249,247)"/><rect x="561" y="650" width="68" height="66" fill="rgb(247,247,245)"/><rect x="617" y="650" width="68" height="66" fill="rgb(248,248,246)"/><rect x="672" y="650" width="68" height="66" fill="rgb(245,245,243)"/><rect x="728" y="650" width="68" height="66" fill="rgb(247,247,245)"/><rect x="784" y="650" width="68" height="66" fill="rgb(245,245,243)"/><rect x="839" y="650" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="705" width="68" height="66" fill="rgb(242,242,240)"/><rect x="228" y="705" width="68" height="66" fill="rgb(245,245,243)"/><rect x="283" y="705" width="68" height="66" fill="rgb(249,249,247)"/><rect x="339" y="705" width="68" height="66" fill="rgb(249,249,247)"/><rect x="394" y="705" width="68" height="66" fill="rgb(246,246,244)"/><rect x="561" y="705" width="68" height="66" fill="rgb(249,249,247)"/><rect x="672" y="705" width="68" height="66" fill="rgb(246,246,244)"/><rect x="728" y="705" width="68" height="66" fill="rgb(246,246,244)"/><rect x="784" y="705" width="68" height="66" fill="rgb(245,245,243)"/><rect x="839" y="705" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="759" width="68" height="66" fill="rgb(243,243,241)"/><rect x="228" y="759" width="68" height="66" fill="rgb(246,246,244)"/><rect x="283" y="759" width="68" height="66" fill="rgb(247,247,245)"/><rect x="339" y="759" width="68" height="66" fill="rgb(248,248,246)"/><rect x="394" y="759" width="68" height="66" fill="rgb(248,248,246)"/><rect x="561" y="759" width="68" height="66" fill="rgb(248,248,246)"/><rect x="617" y="759" width="68" height="66" fill="rgb(249,249,247)"/><rect x="672" y="759" width="68" height="66" fill="rgb(246,246,244)"/><rect x="728" y="759" width="68" height="66" fill="rgb(246,246,244)"/><rect x="784" y="759" width="68" height="66" fill="rgb(243,243,241)"/><rect x="839" y="759" width="68" height="66" fill="rgb(243,243,241)"/><rect x="172" y="813" width="68" height="66" fill="rgb(243,243,241)"/><rect x="228" y="813" width="68" height="66" fill="rgb(245,245,243)"/><rect x="283" y="813" width="68" height="66" fill="rgb(247,247,245)"/><rect x="339" y="813" width="68" height="66" fill="rgb(247,247,245)"/><rect x="394" y="813" width="68" height="66" fill="rgb(247,247,245)"/><rect x="450" y="813" width="68" height="66" fill="rgb(246,246,244)"/><rect x="506" y="813" width="68" height="66" fill="rgb(249,249,247)"/><rect x="672" y="813" width="68" height="66" fill="rgb(249,249,247)"/><rect x="728" y="813" width="68" height="66" fill="rgb(249,249,247)"/><rect x="784" y="813" width="68" height="66" fill="rgb(247,247,245)"/><rect x="839" y="813" width="68" height="66" fill="rgb(247,247,245)"/><rect x="172" y="867" width="68" height="66" fill="rgb(243,243,241)"/><rect x="228" y="867" width="68" height="66" fill="rgb(245,245,243)"/><rect x="339" y="867" width="68" height="66" fill="rgb(247,247,245)"/><rect x="394" y="867" width="68" height="66" fill="rgb(249,249,247)"/><rect x="617" y="867" width="68" height="66" fill="rgb(249,249,247)"/><rect x="672" y="867" width="68" height="66" fill="rgb(245,245,243)"/><rect x="172" y="922" width="68" height="66" fill="rgb(231,231,229)"/><rect x="228" y="922" width="68" height="66" fill="rgb(240,240,238)"/><rect x="283" y="922" width="68" height="66" fill="rgb(243,243,241)"/><rect x="339" y="922" width="68" height="66" fill="rgb(246,246,244)"/><rect x="394" y="922" width="68" height="66" fill="rgb(245,245,243)"/><rect x="450" y="922" width="68" height="66" fill="rgb(247,247,245)"/></g>'
A('<rect x="168.5" y="210.3" width="1126" height="779" fill="url(#rect2)" stroke="#6d6d6a" stroke-width="1.5"/>')
A('<clipPath id="clr"><rect x="169" y="212" width="1125" height="778"/></clipPath><g clip-path="url(#clr)">'+SHADE+'</g>')
A('<rect x="175.5" y="219.5" width="1112" height="765" fill="none" stroke="#4a4a4a" stroke-width="1.6" stroke-dasharray="9 6.7" stroke-dashoffset="3.7"/>')
A(arm(893,313,-1,0))
A(arm(1222,311,1,-2.2,0.95))
L2=[(896,320),(888,350),(889,380),(891,440),(894,500),(895,530),(892,590),(889,650),(886,710),(884,770),(882,830),(882,920),(877,980),(871,1040)]
R2=[(1213,320),(1224,350),(1221,410),(1212,470),(1213,530),(1214,620),(1216,740),(1218,800),(1221,920),(1224,980),(1230,1040)]
H2=[(1232,1058),(1218,1078),(1202,1093),(1186,1077),(1170,1088),(1154,1096),(1138,1067),(1122,1088),(1106,1076),(1090,1088),(1074,1098),(1058,1100),(1042,1100),(1026,1098),(1010,1081),(994,1089),(978,1095),(962,1087),(946,1100),(930,1093),(914,1086),(898,1071),(880,1060)]
top2=[(894,296),(940,286),(1004,272)]
dress=cr([(1004,272),(1060,275),(1122,272),(1180,284),(1226,294)])+' '+cr(R2[::1],move=False)[0:0]
d2=cr([(894,296),(940,286),(1004,272),(1060,275),(1122,272),(1180,284),(1226,294)])
d2+=' '+cr([(1226,294)]+R2+H2+[(871,1048)]+L2[::-1]+[(894,296)],move=False)+' Z'
A(f'<clipPath id="cl2"><path d="{d2}"/></clipPath>')
A(f'<path d="{d2}" fill="url(#dress2g)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
A('<g clip-path="url(#cl2)">')
A('<rect x="860" y="270" width="400" height="850" fill="url(#weave)" opacity=".5"/>')
A('<path d="M890 296 C915 300 918 340 916 420 C914 560 914 700 920 860 C926 960 928 1040 926 1100 L860 1100 L880 820 L890 296 Z" fill="#c2b490" opacity=".5"/>')
A('<path d="M1226 296 C1206 310 1204 360 1202 430 C1202 600 1204 800 1210 1000 L1240 1100 L1250 296 Z" fill="#bdae8a" opacity=".5"/>')
folds=[[(921,340),(919,460),(919,580),(914,700),(913,740),(921,780),(917,860),(914,940),(913,1020)],
[(1145,340),(1139,380),(1133,420),(1128,460),(1134,500),(1127,540),(1137,590),(1133,660),(1130,700)],
[(1163,300),(1164,380),(1156,420),(1147,460)],[(1199,340),(1196,380),(1193,420),(1190,460)],
[(1197,740),(1200,820),(1201,900),(1202,980),(1210,1020)],[(1166,780),(1165,860),(1165,940),(1165,1020)],
[(1124,780),(1121,820),(1118,860)],[(1109,620),(1089,740),(1084,780)],[(1042,660),(1039,700),(1038,740),(1037,780),(1036,820)],
[(989,820),(992,860),(995,900),(996,940)],[(1033,900),(1030,980),(1030,1020)],[(1069,860),(1073,900),(1071,940),(1069,980)],[(1112,980),(1110,1020)],
[(938,300),(940,340),(943,380)],[(986,340),(987,380)]]
for f in folds:
    A(f'<path d="{cr(f)}" fill="none" stroke="#a8966f" stroke-width="26" stroke-opacity=".3" stroke-linecap="round" filter="url(#soft)"/>')
    A(f'<path d="{cr(f)}" fill="none" stroke="#3b3228" stroke-width="2.2" stroke-opacity=".85"/>')
for d in ['M1010 360 C1020 520 1012 660 1022 800','M1100 440 C1108 560 1100 700 1110 840','M1150 560 C1156 700 1150 820 1160 960']:
    A(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="26" stroke-opacity=".6" stroke-linecap="round" filter="url(#soft)"/>')
def slit(x,y0,y1,w=9,lean=0):
    xm=x+lean
    return f'<path d="M{x} {y0} C{x+w} {y0+(y1-y0)*.3} {xm+w} {y0+(y1-y0)*.7} {xm} {y1} C{xm-w*0.4} {y0+(y1-y0)*.7} {x-w*0.5} {y0+(y1-y0)*.3} {x} {y0} Z" fill="#6f6246" opacity=".85"/>'
for s_ in [(1050,380,540,6,-4),(1070,420,500,5,-10),(1118,640,760,8,-4),(1008,745,860,8,0),(1046,640,740,5,4),(1196,330,380,5,0),(1098,830,880,5,0),(1030,880,960,4,0),(922,570,640,6,-1),(1186,640,720,5,0),(966,870,930,5,0)]:
    A(slit(*s_))
A('<path d="M1004 276 C1030 330 1060 350 1084 358" fill="none" stroke="#6b5f45" stroke-width="3"/>')
A('<path d="M1106 274 C1100 320 1084 346 1068 360 L1100 390 C1096 420 1090 460 1088 500" fill="none" stroke="#6b5f45" stroke-width="2.5"/>')
A('<rect x="860" y="1000" width="400" height="110" fill="url(#hem)"/>')
A('</g>')
A(f'<path d="M1002 274 L1040 276 L1080 276 L1106 274 C1096 308 1080 336 1066 358 C1044 338 1016 304 1002 274 Z" fill="url(#skin)" stroke="{INK}" stroke-width="2"/>')
A(f'<path d="M1039 212 C1040 236 1040 256 1034 274 L1054 290 L1082 274 C1080 256 1080 236 1079 212 Z" fill="url(#neck)" stroke="{INK}" stroke-width="2"/>')
# hair dis2
A('<g id="hair2">')
A('<path d="M1010 150 C1008 112 1050 94 1086 104 C1120 112 1146 132 1150 170 L1110 205 L1060 190 Z" fill="#585553" stroke="#161616" stroke-width="2"/>')
for (x,y,L,W,a) in [(1116,132,56,36,-40),(1148,134,56,36,-38),(1180,144,54,36,-34),(1210,152,50,32,-30),(1238,158,44,28,-24),(1110,184,64,42,-45),(1142,184,64,42,-45),(1174,176,60,40,-40),(1206,176,56,38,-36),(1236,172,48,32,-30),(1262,166,38,24,-22)]:
    A(lobe(x,y,L,W,a))
A(ribbon([(1286,160),(1298,168),(1310,160),(1322,152),(1334,158),(1346,150),(1362,138)],7))
A('</g>')
def face2():
    cx,cy=1048,172
    s=f'<g transform="translate({cx} {cy})">'
    s+=f'<path d="M-32 -26 C-34 6 -22 32 -8 42 C0 46 6 44 10 40 C26 30 34 8 32 -20 C26 -46 -28 -48 -32 -26 Z" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>'
    s+='<path d="M22 -14 C26 6 22 26 12 40" fill="none" stroke="#c28b6c" stroke-width="6" opacity=".3"/>'
    # hair frame: parted
    s+='<path d="M6 -54 C-14 -50 -30 -40 -34 -20 C-36 -4 -38 6 -34 14 C-30 -6 -24 -26 -10 -34 C-2 -38 4 -42 6 -54 Z" fill="#555250" stroke="#1c1b1a" stroke-width="1.4"/>'
    s+='<path d="M6 -54 C16 -44 26 -40 34 -28 C34 -18 32 -10 32 -2 C28 -22 22 -32 10 -38 Z" fill="#6c6a68" stroke="#1c1b1a" stroke-width="1.4"/>'
    s+='<path d="M-30 -30 C-24 -38 -14 -42 -4 -44 M-26 -20 C-20 -30 -10 -36 0 -40 M14 -46 C22 -40 28 -34 32 -26" stroke="#d0d0d0" stroke-width="1.6" fill="none" opacity=".7"/>'
    s+='<path d="M-36 -2 C-48 -2 -50 16 -42 24 C-34 28 -30 16 -32 4 Z" fill="#3b3836" stroke="#1c1b1a" stroke-width="1.4"/>'
    s+='</g>'
    s+=eye(cx-20,cy-14,20,10)+eye(cx+17,cy-6,20,8,-1)
    s+=f'<path d="M{cx-35} {cy-25} C{cx-28} {cy-31} {cx-16} {cy-31} {cx-7} {cy-24} M{cx+7} {cy-17} C{cx+14} {cy-23} {cx+26} {cy-23} {cx+33} {cy-15}" stroke="#3a281f" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M{cx-1} {cy-8} C{cx-4} {cy} {cx-8} {cy+8} {cx-13} {cy+13} C{cx-9} {cy+16} {cx-4} {cy+15} {cx} {cy+13}" fill="none" stroke="#a87858" stroke-width="2"/>'
    s+=f'<path d="M{cx-26} {cy+24} C{cx-20} {cy+20} {cx-14} {cy+23} {cx-10} {cy+25} C{cx-6} {cy+20} {cx} {cy+24} {cx+2} {cy+25} C{cx-6} {cy+32} {cx-18} {cy+35} {cx-26} {cy+24} Z" fill="#bd5a58" stroke="#7a3032" stroke-width="1"/>'
    s+=f'<path d="M{cx-26} {cy+24} C{cx-18} {cy+29} {cx-8} {cy+29} {cx+2} {cy+25}" stroke="#6e2a2c" stroke-width="1.4" fill="none"/>'
    s+=f'<path d="M{cx-8} {cy+36} C{cx-2} {cy+40} {cx+6} {cy+38} {cx+10} {cy+34}" stroke="#c28b6c" stroke-width="2" fill="none" opacity=".5"/>'
    return s
A(face2())
A('<path d="M1030 128 C1036 110 1062 102 1084 110 C1100 116 1106 130 1104 148 C1098 138 1088 132 1076 130 C1058 126 1044 128 1030 140 Z" fill="url(#red)" stroke="#6a1c24" stroke-width="2"/>')
A('<path d="M1040 120 C1056 112 1078 114 1094 126" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"/>')
A('</g>')

# ================= DIS 3 =================
A('<g id="dis3">')
cx,cyT,rx,ry=2240,299,343,45
cb=930; rb=72
body=f'M{cx-rx} {cyT} L{cx-rx} {cb} A{rx} {rb} 0 0 0 {cx+rx} {cb} L{cx+rx} {cyT} Z'
A(f'<path d="{body}" fill="url(#cylSide)" stroke="{INK}" stroke-width="2.4"/>')
A(f'<path d="{body}" fill="url(#weave)" opacity=".8"/>')
A(f'<path d="M{cx-rx} {cyT} L{cx-rx} {cb} A{rx} {rb} 0 0 0 {cx-rx+60} {cb+40} L{cx-rx+40} {cyT+40} Z" fill="#cfc5ad" opacity=".25" filter="url(#soft)"/>')
A(f'<ellipse cx="{cx}" cy="{cyT}" rx="{rx}" ry="{ry}" fill="#efe8d8" stroke="{INK}" stroke-width="2.4"/>')
A(f'<ellipse cx="{cx}" cy="{cyT+0.5}" rx="{rx-8}" ry="{ry-8.5}" fill="#e4ddcc" stroke="#7d7360" stroke-width="1.8"/>')
A(f'<path d="M{cx-rx+16} {cyT+4} A{rx-16} {ry-12} 0 0 1 {cx+rx-16} {cyT+4}" fill="none" stroke="#a89d86" stroke-width="5" opacity=".5" filter="url(#soft)"/>')
A(f'<ellipse cx="{cx}" cy="{cyT}" rx="{rx}" ry="{ry}" fill="url(#weave)" opacity=".6"/>')
A(arm(2698,320,-1,0))
A(arm(3006,313,1,-5.3))
# dress outline
Ld=[(2520,330),(2517,345),(2511,360),(2506,375),(2500,390),(2496,405),(2507,420),(2521,435),(2527,450),(2530,480),(2525,560),(2520,590),(2523,620),(2531,650),(2549,710),(2567,770),(2571,830),(2568,890),(2562,950),(2552,990),(2547,1040),(2540,1085),(2515,1108)]
Rd=[(3191,330),(3195,345),(3200,360),(3203,375),(3206,390),(3205,405),(3197,420),(3190,435),(3190,500),(3190,700),(3190,900),(3196,980),(3199,1040),(3197,1090)]
Hd=[(3190,1120),(3150,1127),(3110,1129),(3070,1122),(3050,1131),(3010,1115),(2990,1125),(2950,1129),(2910,1115),(2870,1118),(2830,1127),(2810,1112),(2770,1123),(2730,1127),(2710,1130),(2670,1115),(2630,1124),(2590,1121),(2550,1128),(2530,1124),(2505,1128),(2490,1118)]
d3=cr([(2520,308)]+Ld)+' '+cr([(2515,1108)]+Hd[::-1][:0]+[(2490,1118)]+Hd[::-1][1:]+[(3190,1120)]+[(3197,1090)]+Rd[::-1]+[(3191,308)],move=False)+' Z'
A(f'<clipPath id="cl3"><path d="{d3}"/></clipPath>')
A(f'<path d="{d3}" fill="url(#d3)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
A('<g clip-path="url(#cl3)">')
A('<rect x="2480" y="290" width="760" height="850" fill="url(#weave)" opacity=".55"/>')
pins=[2537,2578,2630,2680,2732,2788,2907,2961,3014,3065,3117,3168]
bots=[2556,2596,2640,2702,2744,2790,2912,2958,3008,3074,3128,3168]
mids=[2545,2590,2652,2688,2730,2800,2905,2966,3022,3062,3126,3176]
tones=[.7,.15,.5,.05,.6,.2,.1,.55,.25,.65,.1,.45,.5]
fx=[]
for i,(p,m,b) in enumerate(zip(pins,mids,bots)):
    fx.append([(p,304),(p+(m-p)*.4+random.randint(-3,3),500),(m,760),(m+(b-m)*.5,950),(b,1118)])
# bands between adjacent folds
edges=[[(2512,330),(2527,450),(2525,590),(2570,820),(2552,990),(2515,1118)]]+fx+[[(3191,330),(3190,500),(3190,800),(3197,1050),(3195,1120)]]
for k in range(len(edges)-1):
    a=edges[k]; b=edges[k+1]
    path=cr(a)+f' L{b[-1][0]} {b[-1][1]} '+cr(b[::-1],move=False)+' Z'
    t=tones[k%len(tones)] if k<len(tones) else .3
    A(f'<path d="{path}" fill="#a8966f" opacity="{min(t*0.6,.5):.2f}"/>')
    A(f'<path d="{path}" fill="url(#hi)" opacity="{0.55-t*0.4:.2f}"/>')
for f in fx:
    A(f'<path d="{cr(f)}" fill="none" stroke="#a8966f" stroke-width="{random.choice([14,20,26])}" stroke-opacity=".28" stroke-linecap="round" filter="url(#soft)"/>')
T3=[[(2685,330),(2686,370),(2690,410),(2693,450),(2698,490),(2701,530)],[(2746,330),(2752,410),(2756,450),(2759,490)],
[(2877,370),(2863,410),(2849,450),(2829,490),(2829,530)],[(2921,490),(2922,530),(2921,570),(2921,610),(2921,890)],
[(3011,370),(3008,410),(3004,450),(3000,490),(2996,530),(2992,570),(2985,650),(2983,690),(2981,730),(2979,770),(2973,850),(2971,890),(2968,930),(2965,970),(2962,1010),(2959,1050)],
[(3066,330),(3063,370),(3060,410)],[(3176,530),(3165,570),(3156,610),(3160,810),(3153,890),(3147,970),(3142,1050)],
[(2792,850),(2793,890),(2792,930),(2792,970),(2790,1050)],[(2716,970),(2714,1090)],[(2863,970),(2862,1050)],[(2581,330),(2583,370),(2589,410)],
[(2578,810),(2589,850),(2596,890)],[(2788,330),(2786,370),(2786,410)],[(2638,330),(2640,400)],[(3124,330),(3124,370)],[(2956,330),(2950,400)]]
for f in T3:
    A(f'<path d="{cr(f)}" fill="none" stroke="#3a3126" stroke-width="2.4" stroke-opacity=".85" stroke-linejoin="round"/>')
# darker side drape bands (sleeve and flank)
A('<path d="M2512 322 C2552 340 2562 400 2548 446 C2536 500 2530 570 2540 640 C2556 700 2566 780 2562 860 L2546 1000 L2490 1120 L2470 322 Z" fill="#b3a27a" opacity=".62"/>')
A('<path d="M2512 322 C2540 360 2540 420 2527 450 C2538 520 2545 600 2560 700" fill="none" stroke="#6e6048" stroke-width="3" opacity=".6"/>')
A('<path d="M3191 330 C3176 350 3170 420 3170 500 C3168 650 3174 800 3182 960 L3222 1120 L3222 330 Z" fill="#b3a27a" opacity=".6"/>')
A('<path d="M3170 360 C3166 480 3170 640 3176 800" fill="none" stroke="#6e6048" stroke-width="2" opacity=".6"/>')
for x in [2610,2715,2810,2930,3040,3100,3150]:
    A(f'<path d="M{x} 340 C{x+6} 540 {x-6} 760 {x+4} 960" fill="none" stroke="#fff" stroke-width="30" stroke-opacity=".5" stroke-linecap="round" filter="url(#soft)"/>')
# center drape from V
A('<path d="M2852 342 C2848 520 2856 760 2852 1118" fill="none" stroke="#6b5f45" stroke-width="2" opacity=".55"/>')
for s_ in [(2612,555,640,6,-2),(2578,640,720,6,0),(2780,640,760,8,0),(2832,540,620,5,-6),(2900,620,690,5,0),(2968,640,720,5,0),(3074,780,840,6,0),(3150,720,780,5,4),(2870,400,500,5,8),(2705,420,520,5,10),(3140,820,860,5,0),(3170,830,870,5,0),(2650,700,790,7,0),(2760,900,980,6,0),(2995,880,960,6,0),(2685,350,430,5,4)]:
    A(slit(*s_))
A('<rect x="2480" y="1020" width="760" height="120" fill="url(#hem)"/>')
A('</g>')
# feet
A(f'<path d="M2770 1112 C2768 1132 2764 1150 2770 1160 C2790 1162 2808 1158 2814 1150 L2820 1114 Z" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>')
A(f'<path d="M2880 1114 C2890 1132 2898 1150 2894 1160 C2872 1164 2856 1160 2850 1150 L2848 1116 Z" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>')
# V neck & neck
A(f'<path d="M2798 274 L2850 270 L2905 274 C2890 300 2870 322 2852 342 C2830 322 2812 298 2798 274 Z" fill="url(#skin)" stroke="{INK}" stroke-width="2"/>')
A(f'<path d="M2827 224 C2828 246 2826 262 2822 274 L2847 297 L2872 274 C2868 260 2868 244 2869 224 Z" fill="url(#neck)" stroke="{INK}" stroke-width="2"/>')
# festoons with V pleats
for a,b in zip(pins[:-1],pins[1:]):
    if a==2788 and b==2907: 
        A(f'<path d="M2788 303 C2792 312 2796 318 2800 320 L2798 274 Z" fill="#d4c2a2" stroke="{INK}" stroke-width="1.6"/>'); continue
    m=(a+b)/2
    A(f'<path d="M{a} 298 C{a+6} 306 {m-8} 314 {m} 313 C{m+8} 314 {b-6} 306 {b} 298 C{m+6} 303 {m-6} 303 {a} 298 Z" fill="url(#fest)" stroke="{INK}" stroke-width="1.8"/>')
for i,x in enumerate(pins):
    A(f'<path d="M{x} 304 C{x-4} 330 {x-8} 360 {x-10} 392" fill="none" stroke="#3f362a" stroke-width="2"/>')
    A(f'<path d="M{x} 304 C{x+6} 326 {x+10} 350 {x+13} 376" fill="none" stroke="#3f362a" stroke-width="1.6" opacity=".8"/>')
    A(f'<path d="M{x-4} 268 L{x+4} 268 L{x+2} 298 L{x-2} 298 Z" fill="#8b8d8c" stroke="#44474a" stroke-width="1.4"/>')
# hair 3
A('<g id="hair3">')
for (x,y,L,W,a) in [(2812,166,60,40,25),(2780,170,60,38,-15),(2746,184,58,38,20),(2714,198,54,36,-12),(2684,210,46,30,16),(2656,220,38,24,-8),(2806,214,68,42,-25),(2770,220,66,42,18),(2734,226,60,38,-14),(2700,230,54,34,14),(2668,232,46,30,-10),(2640,230,36,22,8)]:
    A(lobe(x,y,L,W,a))
A(ribbon([(2622,226),(2608,236),(2594,224),(2580,220),(2566,228),(2552,220),(2538,214),(2520,226)],8))
A('</g>')
A(f'<path d="M2822 175 C2814 130 2840 104 2870 112 C2890 120 2894 150 2880 160 L2850 196 L2812 204 Z" fill="#2b2926"/>')
A(f'<path d="M2846 140 C2860 144 2870 150 2874 162 L2878 172 L2889 190 C2886 194 2882 196 2880 197 C2882 201 2884 203 2884 206 C2882 208 2880 209 2880 211 C2883 214 2883 219 2881 223 C2872 228 2858 228 2843 226 C2840 200 2840 170 2846 140 Z" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>')
A('<path d="M2822 175 C2814 130 2840 104 2870 112 C2890 120 2896 144 2880 150 C2870 140 2860 136 2848 142 C2838 150 2834 170 2840 186 L2824 190 Z" fill="#2b2926"/>')
A('<path d="M2856 118 C2872 116 2888 128 2884 142 M2836 128 C2846 118 2858 116 2866 118" fill="none" stroke="#9a9a9a" stroke-width="2.2"/>')
A('<path d="M2880 152 C2886 148 2892 158 2888 168 C2884 164 2880 160 2876 160 Z" fill="#26231f"/>')
# profile eye
A('<path d="M2858 171 C2863 165 2872 165 2878 170 C2872 175 2864 175 2858 171 Z" fill="#fbf5ef" stroke="#2b1d17" stroke-width="1"/><circle cx="2871" cy="170" r="3.3" fill="#4d3022"/><circle cx="2871" cy="170" r="1.5" fill="#150c08"/>')
A('<path d="M2855 171 C2862 163 2873 163 2880 169" fill="none" stroke="#1d130f" stroke-width="2.6" stroke-linecap="round"/>')
A('<path d="M2854 159 C2862 153 2872 154 2880 160" stroke="#2f2019" stroke-width="2.2" fill="none"/>')
A('<path d="M2858 160 L2855 156 M2866 158 L2865 153" stroke="#1d130f" stroke-width="1" fill="none"/>')
A('<path d="M2880 202 C2884 201 2887 203 2887 206 C2885 208 2882 208 2879 207 Z" fill="#c4605e" stroke="#7a3032" stroke-width=".8"/>')
A('<path d="M2879 207 C2883 208 2886 210 2884 213 C2882 214 2879 213 2878 211 Z" fill="#b24f4e" stroke="#7a3032" stroke-width=".8"/>')
A('<path d="M2877 207 C2881 207 2884 206 2887 206" stroke="#6e2a2c" stroke-width="1.2" fill="none"/>')
A('<path d="M2880 193 C2884 195 2886 195 2887 193" stroke="#a87858" stroke-width="1.6" fill="none"/>')
A('<path d="M2826 150 C2834 124 2856 112 2880 122 L2886 138 C2870 126 2848 130 2832 160 Z" fill="url(#red)" stroke="#6a1c24" stroke-width="2"/>')
A('<path d="M2838 134 C2850 124 2866 122 2878 128" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>')
A('<path d="M2846 190 C2850 204 2860 216 2872 222" fill="none" stroke="#d6a584" stroke-width="3" opacity=".6"/>')
A('</g>')
A('<text x="149" y="1174" font-family="Figtree, sans-serif" font-size="38" fill="#2d2d2d">Dis. 2</text>')
A('<text x="3214" y="1204" font-family="Figtree, sans-serif" font-size="38" fill="#2d2d2d">Dis. 3</text>')
A('</svg>')
open('/home/user/w/vec/image15.svg','w').write('\n'.join(o))
